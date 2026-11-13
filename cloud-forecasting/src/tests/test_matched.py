"""What this file is for: tests of src/matched.py (D72 matched comparison) on made-up numbers only (no real data,
no results). Owner: Reina. New (13 Nov, relay leg 12; R109): first version: interpolation, not bracketed, exact
hit, ties, non-monotone flag, several versions and days, and energy-basis selection (D66)."""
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


def head(version, target, net, basis="gross", scale=1, **kw):
    k = {**KEY, **kw}
    return dict(series=k["series"], fold=k["fold"], lead_min=k["lead_min"], capacity_scale=k["capacity_scale"],
                shortage_target=target, demand_measure=k["demand_measure"], version=version, energy_basis=basis,
                ai_efficiency_scale=scale, net_saved_kwh=net, energy_method="estimated")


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
        self.runs = pd.DataFrame([
            run("naive_yday", 0.005, 0.0, 10.0, 5.0), run("naive_yday", 0.02, 0.0, 9.0, 4.5),
            run("ets", 0.005, 0.004, 8.0, 4.0), run("ets", 0.02, 0.016, 4.0, 2.0),
            run("ets", 0.005, 0.0, 9.0, 4.5, fold=2, test_day="2000-01-03"),
            run("ets", 0.02, 0.006, 5.0, 2.5, fold=2, test_day="2000-01-03"),
        ])
        self.head = pd.DataFrame([
            head("ets", 0.005, 1.0), head("ets", 0.02, 2.0),
            head("ets", 0.005, 0.5, basis="net"), head("ets", 0.02, 1.5, basis="net"),
            head("ets", 0.005, 1.1, scale=2), head("ets", 0.02, 2.1, scale=2),
            head("ets", 0.005, 0.0, fold=2), head("ets", 0.02, 0.0, fold=2),
        ])

    def test_versions_days_and_bases(self):
        out = M.compute(self.runs, self.head)
        # 3 curves × 3 bases × 2 levels
        self.assertEqual(len(out), 18)
        main = out[out["main_basis"] & (out["s_star"] == 0.01)].set_index(["version", "fold"])
        self.assertAlmostEqual(main.loc[("ets", 1), "net_saved_kwh"], 1.5)
        self.assertAlmostEqual(main.loc[("ets", 1), "spare_server_hours"], 6.0)
        self.assertEqual(main.loc[("ets", 2), "status"], M.NOT_COMPARABLE)
        self.assertEqual(main.loc[("naive_yday", 1), "status"], M.NOT_COMPARABLE)   # stays at 0%
        self.assertTrue(pd.isna(main.loc[("naive_yday", 1), "net_saved_kwh"]))
        sec = out[out["main_basis"] & (out["s_star"] == 0.005)].set_index(["version", "fold"])
        self.assertEqual(sec.loc[("ets", 2), "status"], "interpolated")
        self.assertEqual(sec.loc[("naive_yday", 1), "s_star_role"], "secondary")

    def test_basis_selection(self):
        out = M.compute(self.runs, self.head)
        ets = out[(out["version"] == "ets") & (out["fold"] == 1) & (out["s_star"] == 0.01)]
        by = {(r.energy_basis, r.ai_efficiency_scale): r for r in ets.itertuples()}
        self.assertEqual(set(by), {("gross", 1), ("gross", 2), ("net", 1)})
        self.assertTrue(by[("gross", 1)].main_basis)
        self.assertFalse(by[("net", 1)].main_basis or by[("gross", 2)].main_basis)
        self.assertAlmostEqual(by[("net", 1)].net_saved_kwh, 1.0)
        self.assertAlmostEqual(by[("gross", 2)].net_saved_kwh, 1.6)
        self.assertEqual(by[("gross", 1)].spare_server_hours, by[("net", 1)].spare_server_hours)
        self.assertEqual(out.iloc[0]["energy_basis"], "gross")      # main basis listed first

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
