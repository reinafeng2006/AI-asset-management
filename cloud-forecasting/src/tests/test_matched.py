"""What this file is for: tests of src/matched.py (D72 matched comparison) on made-up numbers only (no real data,
no results). Owner: Reina. New (13 Nov, relay leg 12; R109): first version: interpolation, not bracketed, exact
hit, ties, non-monotone flag, several versions and days, and energy-basis selection (D66).
New (14 Nov, relay leg 13; D74/D75; R114, R116): net saving at s* uses one fixed copy-yesterday baseline (its 1%
target) and the version's extra model energy from headroom.py; a point with no achieved share is not counted.
New (18 Nov, relay leg 15; D87; R124): the scale test charges training kWh / 28 per test day, so it fails under
D52's old "in full" rule."""
import sys
import unittest
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from src import matched as M

KEY = dict(series="chat", fold=1, test_day="2000-01-02", lead_min=10, capacity_scale=1.0,
           demand_measure="weighted", params_status="estimate")


def pts(rows):
    """rows: (shortage_target, achieved share, spare, idle, net)."""
    return pd.DataFrame([dict(shortage_target=t, short_minute_pct=s, spare_server_hours=sp, idle_kwh=i,
                              net_saved_kwh=n) for t, s, sp, i, n in rows])


def run(version, target, share, spare, idle, **kw):
    return {**KEY, **kw, "version": version, "shortage_target": target, "short_minute_pct": share,
            "spare_server_hours": spare, "idle_kwh": idle}


def head(version, target, extra, basis="gross", scale=1, net=None, method="estimated", **kw):
    """A headroom.compute row; net_saved_kwh there is the per-target view and must not be used by matched.py."""
    k = {**KEY, **kw}
    return dict(series=k["series"], fold=k["fold"], lead_min=k["lead_min"], capacity_scale=k["capacity_scale"],
                shortage_target=target, demand_measure=k["demand_measure"], version=version, energy_basis=basis,
                ai_efficiency_scale=scale, extra_model_kwh=extra, net_saved_kwh=net, energy_method=method)


class InterpolateTest(unittest.TestCase):
    def test_linear_interpolation(self):
        r = M.interpolate(pts([(0.005, 0.002, 10.0, 5.0, 1.0), (0.02, 0.012, 6.0, 3.0, 2.0)]), 0.01)
        self.assertEqual(r["status"], "interpolated")
        self.assertAlmostEqual(r["spare_server_hours"], 6.8)
        self.assertAlmostEqual(r["idle_kwh"], 3.4)
        self.assertAlmostEqual(r["net_saved_kwh"], 1.8)
        self.assertEqual((r["lower_shortage_target"], r["upper_shortage_target"]), (0.005, 0.02))
        self.assertEqual(r["non_monotone"], "")

    def test_order_of_rows_does_not_matter(self):
        rows = [(0.03, 0.03, 1.0, 0.5, 3.0), (0.005, 0.0, 10.0, 5.0, 1.0), (0.01, 0.004, 8.0, 4.0, 1.5),
                (0.02, 0.016, 4.0, 2.0, 2.5)]
        a = M.interpolate(pts(rows), 0.01)
        b = M.interpolate(pts(rows[::-1]), 0.01)
        self.assertEqual(a, b)
        self.assertEqual((a["lower_short_minute_pct"], a["upper_short_minute_pct"]), (0.004, 0.016))
        self.assertAlmostEqual(a["spare_server_hours"], 6.0)

    def test_not_bracketed_is_never_extrapolated(self):
        for rows in ([(0.005, 0.0, 10.0, 5.0, 1.0), (0.05, 0.006, 6.0, 3.0, 2.0)],      # all below s*
                     [(0.005, 0.02, 10.0, 5.0, 1.0), (0.05, 0.04, 6.0, 3.0, 2.0)]):     # all above s*
            r = M.interpolate(pts(rows), 0.01)
            self.assertEqual(r["status"], M.NOT_COMPARABLE)
            self.assertIsNone(r["spare_server_hours"])
            self.assertIsNone(r["idle_kwh"])
            self.assertIsNone(r["net_saved_kwh"])

    def test_exact_hit(self):
        r = M.interpolate(pts([(0.005, 0.0, 10.0, 5.0, 1.0), (0.01, 0.01, 7.0, 3.5, 1.7),
                               (0.02, 0.02, 6.0, 3.0, 2.0)]), 0.01)
        self.assertEqual(r["status"], "exact")
        self.assertEqual((r["spare_server_hours"], r["idle_kwh"], r["net_saved_kwh"]), (7.0, 3.5, 1.7))
        # an exact hit at the end of the curve is still comparable (bracketed by itself)
        r = M.interpolate(pts([(0.005, 0.0, 10.0, 5.0, 1.0), (0.01, 0.01, 7.0, 3.5, 1.7)]), 0.01)
        self.assertEqual(r["status"], "exact")

    def test_ties_are_deterministic(self):
        # three targets all achieved 0%: lower bracket is the one tuned nearest to s* (highest target)
        r = M.interpolate(pts([(0.005, 0.0, 12.0, 6.0, 0.5), (0.01, 0.0, 10.0, 5.0, 1.0),
                               (0.015, 0.0, 9.0, 4.5, 1.2), (0.03, 0.02, 5.0, 2.5, 2.0)]), 0.01)
        self.assertEqual(r["lower_shortage_target"], 0.015)
        self.assertAlmostEqual(r["spare_server_hours"], 7.0)
        # two points exactly at s*: averaged and marked
        r = M.interpolate(pts([(0.01, 0.01, 8.0, 4.0, 1.0), (0.015, 0.01, 6.0, 3.0, 2.0)]), 0.01)
        self.assertEqual(r["status"], "exact (tie_at_s_star, mean)")
        self.assertAlmostEqual(r["spare_server_hours"], 7.0)

    def test_nan_share_not_counted(self):
        # R116: a point with no achieved share is neither a bracket candidate nor counted in n_points
        r = M.interpolate(pts([(0.005, 0.002, 10.0, 5.0, 1.0), (0.01, float("nan"), 1.0, 1.0, 1.0),
                               (0.02, 0.012, 6.0, 3.0, 2.0)]), 0.01)
        self.assertEqual(r["n_points"], 2)
        self.assertEqual(r["status"], "interpolated")
        self.assertAlmostEqual(r["spare_server_hours"], 6.8)

    def test_non_monotone_flag(self):
        # spare server-hours rise with achieved shortage inside the bracket; idle kWh do not
        r = M.interpolate(pts([(0.005, 0.002, 6.0, 5.0, 1.0), (0.02, 0.012, 8.0, 3.0, 2.0)]), 0.01)
        self.assertEqual(r["non_monotone"], "spare_server_hours")
        # a rise outside the bracket is not flagged
        r = M.interpolate(pts([(0.005, 0.0, 6.0, 3.0, 1.0), (0.01, 0.002, 10.0, 5.0, 1.0),
                               (0.02, 0.012, 8.0, 4.0, 2.0)]), 0.01)
        self.assertEqual(r["non_monotone"], "")


class ComputeTest(unittest.TestCase):
    def setUp(self):
        # copy-yesterday's idle kWh differs by target; B = its 1% value, 4.8 (fold 1) and 4.6 (fold 2)
        self.runs = pd.DataFrame([
            run("naive_yday", 0.005, 0.0, 10.0, 5.0), run("naive_yday", 0.01, 0.0, 9.5, 4.8),
            run("naive_yday", 0.02, 0.0, 9.0, 4.5),
            run("ets", 0.005, 0.004, 8.0, 4.0), run("ets", 0.02, 0.016, 4.0, 2.0),
            run("naive_yday", 0.01, 0.0, 9.0, 4.6, fold=2, test_day="2000-01-03"),
            run("ets", 0.005, 0.0, 9.0, 4.5, fold=2, test_day="2000-01-03"),
            run("ets", 0.02, 0.006, 5.0, 2.5, fold=2, test_day="2000-01-03"),
        ])
        # extra model energy (e_v - e_b)/k: 0.6 gross, 0.3 net, 0.3 at scale 2. Gross per-target net saving as
        # headroom.py computes it (copy-yesterday at the same target): 5.0-4.0-0.6 = 0.4 and 4.5-2.0-0.6 = 1.9
        self.head = pd.DataFrame([
            head("ets", 0.005, 0.6, net=0.4), head("ets", 0.02, 0.6, net=1.9),
            head("ets", 0.005, 0.3, basis="net"), head("ets", 0.02, 0.3, basis="net"),
            head("ets", 0.005, 0.3, scale=2), head("ets", 0.02, 0.3, scale=2),
            head("ets", 0.01, 0.6, fold=2, test_day="2000-01-03"),
        ])

    def main_rows(self, out, s_star=0.01):
        return out[out["main_basis"] & (out["s_star"] == s_star)].set_index(["version", "fold"])

    def test_versions_days_and_bases(self):
        out = M.compute(self.runs, self.head)
        # 4 curves (naive_yday and ets on two days) × 3 bases × 2 levels
        self.assertEqual(len(out), 24)
        main = self.main_rows(out)
        # ets fold 1 at 1%: idle 3.0 between targets 0.5% and 2%; B = 4.8 (copy-yesterday at 1%), X = 0.6
        self.assertAlmostEqual(main.loc[("ets", 1), "idle_kwh"], 3.0)
        self.assertAlmostEqual(main.loc[("ets", 1), "net_saved_kwh"], 4.8 - 3.0 - 0.6)
        self.assertAlmostEqual(main.loc[("ets", 1), "spare_server_hours"], 6.0)
        self.assertEqual(main.loc[("ets", 2), "status"], M.NOT_COMPARABLE)
        self.assertTrue(pd.isna(main.loc[("ets", 2), "net_saved_kwh"]))
        self.assertEqual(main.loc[("naive_yday", 1), "status"], M.NOT_COMPARABLE)   # stays at 0%
        self.assertTrue(pd.isna(main.loc[("naive_yday", 1), "net_saved_kwh"]))
        sec = self.main_rows(out, 0.005)
        self.assertEqual(sec.loc[("ets", 2), "status"], "interpolated")
        self.assertEqual(sec.loc[("naive_yday", 1), "s_star_role"], "secondary")

    def test_fixed_baseline_not_per_target(self):
        # R114: ets is bracketed by targets 0.5% and 2%, whose copy-yesterday idle kWh are 5.0 and 4.5. The old
        # per-target baseline interpolates headroom.py's 0.4 and 1.9 to 1.15; D74/D75 give 4.8 - 3.0 - 0.6 = 1.2.
        main = self.main_rows(M.compute(self.runs, self.head))
        self.assertAlmostEqual(main.loc[("ets", 1), "net_saved_kwh"], 1.2)

    def test_same_baseline_for_versions_with_different_brackets(self):
        runs = pd.concat([self.runs, pd.DataFrame([
            run("lgbm", 0.03, 0.006, 7.0, 3.6), run("lgbm", 0.05, 0.014, 5.0, 2.8)])], ignore_index=True)
        hd = pd.concat([self.head, pd.DataFrame([head("lgbm", 0.03, 1.0), head("lgbm", 0.05, 1.0)])],
                       ignore_index=True)
        main = self.main_rows(M.compute(runs, hd))
        self.assertEqual((main.loc[("lgbm", 1), "lower_shortage_target"],
                          main.loc[("lgbm", 1), "upper_shortage_target"]), (0.03, 0.05))
        self.assertAlmostEqual(main.loc[("lgbm", 1), "idle_kwh"], 3.2)
        # both versions: net + idle + X = B = 4.8
        for v, x in (("ets", 0.6), ("lgbm", 1.0)):
            r = main.loc[(v, 1)]
            self.assertAlmostEqual(r["net_saved_kwh"] + r["idle_kwh"] + x, 4.8)

    def test_missing_baseline_row_gives_empty_net(self):
        runs = self.runs[~((self.runs["version"] == "naive_yday") & (self.runs["shortage_target"] == 0.01))]
        out = M.compute(runs, self.head)
        main = self.main_rows(out)
        self.assertEqual(main.loc[("ets", 1), "status"], "interpolated")
        self.assertAlmostEqual(main.loc[("ets", 1), "idle_kwh"], 3.0)
        self.assertTrue(out["net_saved_kwh"].isna().all())

    def test_pending_or_missing_extra_gives_empty_net(self):
        hd = self.head.copy()
        hd.loc[(hd["fold"] == 1) & (hd["energy_basis"] == "gross") & (hd["ai_efficiency_scale"] == 1),
               ["extra_model_kwh", "energy_method"]] = [None, "pending"]
        main = self.main_rows(M.compute(self.runs, hd))
        self.assertTrue(pd.isna(main.loc[("ets", 1), "net_saved_kwh"]))
        self.assertEqual(main.loc[("ets", 1), "energy_method"], "pending")

    def test_extra_differing_across_targets_raises(self):
        hd = self.head.copy()
        hd.loc[0, "extra_model_kwh"] = 0.7
        with self.assertRaises(ValueError):
            M.compute(self.runs, hd)

    def test_basis_selection(self):
        out = M.compute(self.runs, self.head)
        ets = out[(out["version"] == "ets") & (out["fold"] == 1) & (out["s_star"] == 0.01)]
        by = {(r.energy_basis, r.ai_efficiency_scale): r for r in ets.itertuples()}
        self.assertEqual(set(by), {("gross", 1), ("gross", 2), ("net", 1)})
        self.assertTrue(by[("gross", 1)].main_basis)
        self.assertFalse(by[("net", 1)].main_basis or by[("gross", 2)].main_basis)
        self.assertAlmostEqual(by[("net", 1)].net_saved_kwh, 4.8 - 3.0 - 0.3)
        self.assertEqual(by[("gross", 1)].spare_server_hours, by[("net", 1)].spare_server_hours)
        self.assertEqual(out.iloc[0]["energy_basis"], "gross")      # main basis listed first

    def test_extra_at_scale_two_and_ten(self):
        # X = (e_v - e_b)/k as headroom.py computes it from made-up energy logs; e_v charges train / 28 (D87)
        from src import headroom as H
        energy = pd.DataFrame([dict(version=v, series="chat", fold=1, lead_min=10, phase=ph, repeat=0,
                                    seconds=1.0, kwh=kwh, method="estimated", component="cpu")
                               for v, ph, kwh in (("ets", "train", 2.8), ("ets", "forecast", 1.0),
                                                  ("naive_yday", "forecast", 0.2))])
        runs = self.runs[self.runs["fold"] == 1]
        hd = H.compute(runs, energy, scales=(1, 2, 10))
        out = M.compute(runs, hd)
        r = out[(out["version"] == "ets") & (out["s_star"] == 0.01)].set_index("ai_efficiency_scale")
        for k in (1, 2, 10):
            # e_v = 2.8 / 28 + 1.0 = 1.1 (old "in full" rule: 3.8); e_b = 0.2
            self.assertAlmostEqual(r.loc[k, "net_saved_kwh"], 4.8 - 3.0 - (1.1 - 0.2) / k)

    def test_copy_yesterday_own_net_uses_zero_extra(self):
        runs = pd.DataFrame([run("naive_yday", 0.005, 0.004, 10.0, 5.0), run("naive_yday", 0.01, 0.008, 9.6, 4.8),
                             run("naive_yday", 0.02, 0.012, 9.0, 4.4)])
        hd = pd.DataFrame([head("ets", 0.01, 0.6)])         # unrelated version; copy-yesterday has no rows
        main = self.main_rows(M.compute(runs, hd))
        r = main.loc[("naive_yday", 1)]
        self.assertEqual(r["status"], "interpolated")
        self.assertAlmostEqual(r["idle_kwh"], 4.6)
        self.assertAlmostEqual(r["net_saved_kwh"], 4.8 - 4.6 - 0.0)

    def test_cli_writes_csv(self):
        import tempfile, os
        with tempfile.TemporaryDirectory() as d:
            self.runs.to_csv(os.path.join(d, "runs.csv"), index=False)
            os.mkdir(os.path.join(d, "energy"))
            M.main(["--runs", os.path.join(d, "runs.csv"), "--energy", os.path.join(d, "energy"),
                    "--out", os.path.join(d, "m.csv"), "--main-only"])
            out = pd.read_csv(os.path.join(d, "m.csv"))
            self.assertEqual(list(out.columns), M.OUT_COLUMNS)
            self.assertTrue(out["main_basis"].all())


if __name__ == "__main__":
    unittest.main()
