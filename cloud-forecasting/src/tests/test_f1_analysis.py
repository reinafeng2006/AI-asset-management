"""What this file is for: tests of src/f1_analysis.py (protocol v0.6 section 6, F1) on made-up numbers only (no real
data, no results). Owner: Reina. New (30 Nov 2026): carbon by local hour and day type, the hourly-sum stop rule,
reading at achieved reliability (exact, interpolated, not reached), step costs, "not separable", the robustness
rule, the dirtiest-hours share, the 2.7 kW range, and the BurstGPT trace clock. Updated 30 Nov after the R2
verification (reopened): Azure 99.9/100% blanked, like-day flag, input checks (blank carbon, 24 hours, duplicates),
missing runs, exact top-25% hours, BurstGPT 75% denominator, agreement with src/matched.py, PJM offset, Memorial
Day, and the fewer-than-2-like-days stop. Added 30 Nov after the second R2 verification (reopened): end-to-end main
runs on made-up files in temp dirs (target/lead/demand filter, chat and BurstGPT like days, coding needs
--like-days, derived fewer-than-2 stop, dirtiest-share labels), tied hours at the 25% cut-off with exact values,
shares outside 0-1 flagged, only "ok" steps get a share, one figure bar per version, "no achieved share", the 75%
denominator and the "in total" condition, Azure 99.9/100% robustness, the non-monotone flag against src/matched.py,
and hourly rows on the run's test day."""
import sys
import unittest
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from src import f1_analysis as F

KEY = dict(series="chat", version="lgbm", lead_min=10, capacity_scale=0.1, demand_measure="weighted")
TARGETS = [0.10, 0.05, 0.01, 0.001, 0.0005]


def profiles(weekday=100.0, nonweekday=100.0, dirty_hours=()):
    """Flat profiles; hours in dirty_hours (local) get 400 on weekdays."""
    rows = []
    for dt, base in (("weekday", weekday), ("nonweekday", nonweekday)):
        for h in range(24):
            rows.append(dict(grid="ERCOT", day_type=dt, local_hour=h,
                             kg_per_mwh=400.0 if (dt == "weekday" and h in dirty_hours) else base))
    return pd.DataFrame(rows)


def make(day="2024-05-15", fold=1, shares=(0.08, 0.04, 0.008, 0.0009, 0.0), idle=(10, 12, 15, 20, 26),
         hourly_extra=None):
    """One curve: 5 runs (targets above) with achieved shares and idle kWh; each run's idle spread evenly over 24
    UTC hours of `day` (or with hourly_extra[run_index] added to hour 0 and removed from hour 1)."""
    runs, hourly = [], []
    for i, (t, s, k) in enumerate(zip(TARGETS, shares, idle)):
        rid = f"r_{day}_{fold}_{t}"
        runs.append({**KEY, "run_id": rid, "fold": fold, "test_day": day, "shortage_target": t,
                     "short_minute_pct": s, "spare_server_hours": k / 1.86, "idle_kwh": k})
        per = [k / 24] * 24
        if hourly_extra:
            per[0] += hourly_extra[i]; per[1] -= hourly_extra[i]
        for h in range(24):
            hourly.append(dict(run_id=rid, hour_start=f"{day}T{h:02d}:00:00Z", clock="utc",
                               servers_on_hours=50.0, spare_server_hours=per[h] / 1.86, short_minutes=0,
                               idle_kwh=per[h]))
    return pd.DataFrame(runs), pd.DataFrame(hourly)


class Carbon(unittest.TestCase):
    def test_flat_profile_gives_kwh_times_intensity(self):
        r, h = make()
        out = F.run_carbon(r, h, profiles(100.0), ["ERCOT"])
        self.assertAlmostEqual(out["kg_co2_ERCOT"].iloc[0], 10 / 1000 * 100)
        self.assertAlmostEqual(out["mean_servers_on"].iloc[0], 50.0)

    def test_utc_hour_is_shifted_to_local(self):
        # 2024-05-15 is a Wednesday; ERCOT is UTC-5, so UTC 05:00 is local 00:00.
        h = pd.DataFrame([dict(run_id="x", hour_start="2024-05-15T05:00:00Z", clock="utc", idle_kwh=1.0)])
        ci = F.hour_intensity(h, profiles(dirty_hours=(0,)), "ERCOT")
        self.assertEqual(ci.iloc[0], 400.0)

    def test_saturday_local_time_is_nonweekday(self):
        h = pd.DataFrame([dict(run_id="x", hour_start="2024-05-18T15:00:00Z", clock="utc", idle_kwh=1.0)])
        self.assertEqual(F.hour_intensity(h, profiles(100.0, 50.0), "ERCOT").iloc[0], 50.0)

    def test_hourly_sums_must_match_daily(self):
        r, h = make()
        h.loc[0, "idle_kwh"] += 0.5
        with self.assertRaises(ValueError):
            F.run_carbon(r, h, profiles(), ["ERCOT"])

    def test_missing_hourly_rows_stop(self):
        r, h = make()
        with self.assertRaises(ValueError):
            F.run_carbon(r, h[h["run_id"] != r["run_id"].iloc[0]], profiles(), ["ERCOT"])

    def test_trace_clock_uses_day_types(self):
        h = pd.DataFrame([dict(run_id="x", hour_start="d003-07", clock="trace", idle_kwh=1.0)])
        ci = F.hour_intensity(h, profiles(100.0, 50.0), "ERCOT", day_types={3: "nonweekday"})
        self.assertEqual(ci.iloc[0], 50.0)
        with self.assertRaises(ValueError):
            F.hour_intensity(h, profiles(), "ERCOT", day_types={})


def grid_profile(grid, values_by_hour, day_type_values=None):
    rows = []
    for dt in ("weekday", "nonweekday"):
        for h in range(24):
            v = values_by_hour[h] if day_type_values is None else day_type_values[dt]
            rows.append(dict(grid=grid, day_type=dt, local_hour=h, kg_per_mwh=float(v)))
    return pd.DataFrame(rows)


class InputChecks(unittest.TestCase):
    def test_blank_carbon_value_stops(self):
        r, h = make()
        p = profiles(); p.loc[3, "kg_per_mwh"] = float("nan")
        with self.assertRaises(ValueError):
            F.run_carbon(r, h, p, ["ERCOT"])

    def test_duplicate_profile_row_stops(self):
        r, h = make()
        p = pd.concat([profiles(), profiles().iloc[[0]]])
        with self.assertRaises(ValueError):
            F.run_carbon(r, h, p, ["ERCOT"])

    def test_run_needs_24_hours(self):
        r, h = make()
        rid = r["run_id"].iloc[0]
        r["idle_kwh"] = r["idle_kwh"].astype(float)
        h = h.drop(h[(h["run_id"] == rid)].index[-1])
        r.loc[0, "idle_kwh"] = h[h["run_id"] == rid]["idle_kwh"].sum()
        with self.assertRaises(ValueError):
            F.run_carbon(r, h, profiles(), ["ERCOT"])

    def test_blank_daily_kwh_stops(self):
        r, h = make()
        r.loc[0, "idle_kwh"] = float("nan")
        with self.assertRaises(ValueError):
            F.run_carbon(r, h, profiles(), ["ERCOT"])

    def test_pjm_offset_and_memorial_day(self):
        # PJM is UTC-4: 2024-05-15T04:00Z is local 00:00. 2024-05-27 (Memorial Day) is a non-weekday.
        p = pd.concat([grid_profile("PJM", [400 if x == 0 else 100 for x in range(24)])])
        h = pd.DataFrame([dict(run_id="x", hour_start="2024-05-15T04:00:00Z", clock="utc", idle_kwh=1.0)])
        self.assertEqual(F.hour_intensity(h, p, "PJM").iloc[0], 400.0)
        p2 = grid_profile("PJM", None, {"weekday": 100, "nonweekday": 50})
        h2 = pd.DataFrame([dict(run_id="x", hour_start="2024-05-27T16:00:00Z", clock="utc", idle_kwh=1.0)])
        self.assertEqual(F.hour_intensity(h2, p2, "PJM").iloc[0], 50.0)

    def test_single_day_type_for_burstgpt(self):
        h = pd.DataFrame([dict(run_id="x", hour_start="d010-05", clock="trace", idle_kwh=1.0)])
        self.assertEqual(F.hour_intensity(h, profiles(100.0, 50.0), "ERCOT", day_types="weekday").iloc[0], 100.0)


class Levels(unittest.TestCase):
    def setUp(self):
        r, h = make()
        self.runs = F.run_carbon(r, h, profiles(), ["ERCOT"])

    def test_interpolated_and_low_side(self):
        lv = F.levels(self.runs, ["ERCOT"], "burstgpt").set_index("reliability")
        # s* = 0.10 is above every achieved share (max 0.08): every run was more reliable.
        self.assertEqual(lv.loc[0.90, "status"], F.NOT_OBSERVED_LOW)
        self.assertEqual(lv.loc[0.95, "status"], "interpolated")
        self.assertAlmostEqual(lv.loc[0.95, "idle_kwh"], 12 + (0.05 - 0.04) / (0.08 - 0.04) * (10 - 12))

    def test_exact_hit_at_100_for_burstgpt(self):
        lv = F.levels(self.runs, ["ERCOT"], "burstgpt").set_index("reliability")
        self.assertEqual(lv.loc[1.0, "status"], "exact")
        self.assertAlmostEqual(lv.loc[1.0, "idle_kwh"], 26)

    def test_azure_high_levels_blanked_and_like_flag(self):
        lv = F.levels(self.runs, ["ERCOT"], "azure", like_days=["2024-05-16"]).set_index("reliability")
        self.assertEqual(lv.loc[0.999, "status"], F.TOO_FEW)
        self.assertTrue(pd.isna(lv.loc[1.0, "idle_kwh"]))
        self.assertFalse(lv["in_main_result"].any())          # 2024-05-15 is not a like day here
        lv2 = F.levels(self.runs, ["ERCOT"], "azure", like_days=["2024-05-15"]).set_index("reliability")
        self.assertTrue(lv2.loc[0.95, "in_main_result"])
        self.assertFalse(lv2.loc[0.999, "in_main_result"])

    def test_agrees_with_matched_interpolate(self):
        from src import matched as M
        import random
        random.seed(1)
        for _ in range(200):
            shares = [random.choice([0.0, 0.0005, 0.001, 0.01, 0.03, 0.06, 0.1, None]) for _ in range(5)]
            pts = pd.DataFrame(dict(shortage_target=TARGETS, short_minute_pct=shares,
                                    spare_server_hours=[random.random() for _ in range(5)],
                                    idle_kwh=[random.random() for _ in range(5)], net_saved_kwh=0.0))
            for s_star in (0.1, 0.05, 0.01, 0.001, 0.0):
                a = F.read_at(pts, s_star, ["idle_kwh"])
                b = M.interpolate(pts, s_star)
                if b["status"] == M.NOT_COMPARABLE:
                    self.assertIn(a["status"], (F.NOT_REACHED, F.NOT_OBSERVED_LOW))
                else:
                    self.assertAlmostEqual(a["idle_kwh"], b["idle_kwh"])

    def test_duplicate_run_at_target_stops(self):
        dup = pd.concat([self.runs, self.runs.iloc[[0]].assign(run_id="dup")])
        with self.assertRaises(ValueError):
            F.levels(dup, ["ERCOT"])


class Steps(unittest.TestCase):
    def test_step_costs_and_statuses(self):
        r, h = make()
        runs = F.run_carbon(r, h, profiles(), ["ERCOT"])
        st = F.steps(F.levels(runs, ["ERCOT"], "burstgpt"), runs, ["ERCOT"]).set_index("to")
        self.assertEqual(st.loc[0.95, "status"], F.NOT_OBSERVED_LOW)
        self.assertEqual(st.loc[0.99, "status"], "ok")
        self.assertGreater(st.loc[1.0, "d_idle_kwh"], 0)
        self.assertAlmostEqual(st.loc[1.0, "d_idle_kwh_per_point"], st.loc[1.0, "d_idle_kwh"] / 0.1)
        sa = F.steps(F.levels(runs, ["ERCOT"], "azure"), runs, ["ERCOT"]).set_index("to")
        self.assertEqual(sa.loc[0.999, "status"], F.TOO_FEW)

    def test_not_separable(self):
        r, h = make(shares=(0.12, 0.04, 0.001, 0.0009, 0.0))
        runs = F.run_carbon(r, h, profiles(), ["ERCOT"])
        st = F.steps(F.levels(runs, ["ERCOT"], "burstgpt"), runs, ["ERCOT"]).set_index("to")
        self.assertEqual(st.loc[0.999, "status"], F.NOT_SEPARABLE)
        self.assertTrue(pd.isna(st.loc[0.999, "d_idle_kwh"]))

    def test_missing_run_at_target(self):
        r, h = make(shares=(0.12, 0.06, 0.012, 0.0011, 0.0))
        runs = F.run_carbon(r, h, profiles(), ["ERCOT"])
        runs = runs[~runs["shortage_target"].eq(0.001)]
        st = F.steps(F.levels(runs, ["ERCOT"], "burstgpt"), runs, ["ERCOT"]).set_index("to")
        self.assertEqual(st.loc[0.999, "status"], F.RUN_MISSING)


class Robustness(unittest.TestCase):
    def build(self, idles, dataset="burstgpt"):
        rs, hs, days = [], [], []
        for i, idle in enumerate(idles):
            day = f"2024-05-{13 + i:02d}"
            r, h = make(day=day, fold=i + 1, shares=(0.12, 0.06, 0.012, 0.0011, 0.0), idle=idle)
            rs.append(r); hs.append(h); days.append(day)
        runs = F.run_carbon(pd.concat(rs), pd.concat(hs), profiles(), ["ERCOT"])
        st = F.steps(F.levels(runs, ["ERCOT"], dataset), runs, ["ERCOT"])
        return F.robustness(st, dataset, days).set_index("step")

    def test_azure_holds_when_true_in_total_and_every_day(self):
        rb = self.build([(10, 12, 15, 20, 26)] * 2, "azure")
        self.assertEqual(rb.loc["0.95->0.99", "verdict"], "costs more per point (holds)")

    def test_azure_inconclusive_when_one_day_disagrees(self):
        rb = self.build([(10, 12, 15, 20, 26), (10, 14.9, 15, 20, 26)], "azure")
        self.assertTrue(rb.loc["0.95->0.99", "verdict"].startswith("inconclusive"))

    def test_burstgpt_75_percent_rule(self):
        good, bad = (10, 12, 15, 20, 26), (10, 12, 15, 15.01, 15.02)
        self.assertEqual(self.build([good, good, good, bad]).loc["0.99->0.999", "verdict"],
                         "costs more per point (holds)")                 # 3 of 4 days = 75%
        self.assertTrue(self.build([good, good, bad, bad]).loc["0.99->0.999", "verdict"].startswith("inconclusive"))


class DirtiestAndRange(unittest.TestCase):
    def ds(self, extra_hour_utc):
        # Distinct intensities: ERCOT local hour h has 100 + h; the 6 dirtiest local hours are 18-23.
        p = grid_profile("ERCOT", [100 + x for x in range(24)])
        r, h = make()
        rid = r["run_id"].iloc[-1]
        h.loc[(h["run_id"] == rid) & (h["hour_start"] == f"2024-05-15T{extra_hour_utc:02d}:00:00Z"), "idle_kwh"] += 3.0
        r.loc[r["run_id"] == rid, "idle_kwh"] += 3.0
        return F.dirtiest_share(r, h, p, "ERCOT").set_index("to").loc[1.0, "dirtiest_share"]

    def test_extra_in_dirty_hour_counts(self):
        # UTC 23:00 = local 18:00 (dirty) vs UTC 15:00 = local 10:00 (clean).
        self.assertGreater(self.ds(23), self.ds(15))

    def test_misaligned_hours_stop(self):
        r, h = make()
        p = grid_profile("ERCOT", [100 + x for x in range(24)])
        rid = r["run_id"].iloc[-1]
        h.loc[h[h["run_id"] == rid].index[0], "hour_start"] = "2024-05-16T00:00:00Z"
        with self.assertRaises(ValueError):
            F.dirtiest_share(r, h, p, "ERCOT")

    def test_range_scales_kwh_and_kg(self):
        df = pd.DataFrame({"idle_kwh": [1.86], "kg_co2_ERCOT": [0.186], "status": ["ok"]})
        out = F.with_range(df)
        self.assertAlmostEqual(out["idle_kwh"].iloc[0], 2.7)
        self.assertAlmostEqual(out["kg_co2_ERCOT"].iloc[0], 0.27)


class Main(unittest.TestCase):
    def test_stop_when_fewer_than_two_like_days(self):
        with self.assertRaises(SystemExit):
            F.main(["--runs", "/nonexistent", "--like-days", "2024-05-15"])


# ---------------------------------------------------------------- repair round 2 (second R2 verification)
def make_trace(day, fold, shares=(0.12, 0.06, 0.012, 0.0011, 0.0), idle=(10, 12, 15, 20, 26)):
    """One BurstGPT curve on trace day `day` (test_day "dNNN", clock trace), idle spread evenly over 24 hours."""
    runs, hourly = [], []
    for t, s, k in zip(TARGETS, shares, idle):
        rid = f"b_{day}_{t}"
        runs.append({**KEY, "run_id": rid, "fold": fold, "test_day": f"d{day:03d}", "shortage_target": t,
                     "short_minute_pct": s, "spare_server_hours": k / 1.86, "idle_kwh": k})
        for h in range(24):
            hourly.append(dict(run_id=rid, hour_start=f"d{day:03d}-{h:02d}", clock="trace", servers_on_hours=50.0,
                               spare_server_hours=k / 24 / 1.86, short_minutes=0, idle_kwh=k / 24))
    return pd.DataFrame(runs), pd.DataFrame(hourly)


def one_run(rid, day, target, share, idle, fold=1, **over):
    """One extra Azure run (flat over 24 UTC hours of `day`) with keys overridden by `over`."""
    r = pd.DataFrame([{**KEY, "run_id": rid, "fold": fold, "test_day": day, "shortage_target": target,
                       "short_minute_pct": share, "spare_server_hours": idle / 1.86, "idle_kwh": idle, **over}])
    h = pd.DataFrame([dict(run_id=rid, hour_start=f"{day}T{x:02d}:00:00Z", clock="utc", servers_on_hours=50.0,
                           spare_server_hours=idle / 24 / 1.86, short_minutes=0, idle_kwh=idle / 24)
                      for x in range(24)])
    return r, h


def run_main(tmp, runs, hourly, prof, extra=()):
    """Writes the made-up inputs to tmp, runs main (no figures) and returns (stdout, outputs by name)."""
    import contextlib, io
    tmp = Path(tmp)
    runs.to_csv(tmp / "runs.csv", index=False)
    hourly.to_csv(tmp / "hourly.csv", index=False)
    prof.to_csv(tmp / "profiles.csv", index=False)
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        F.main(["--runs", str(tmp / "runs.csv"), "--hourly", str(tmp / "hourly.csv"), "--profiles",
                str(tmp / "profiles.csv"), "--grids", "ERCOT", "--out", str(tmp / "out"), "--no-figures", *extra])
    outs = {p.name.split("_")[0] if not p.name.startswith("dirtiest") else "dirtiest": pd.read_csv(p)
            for p in (tmp / "out").glob("*.csv") if "2.7kW" not in p.name}
    return buf.getvalue(), outs


class MainEndToEnd(unittest.TestCase):
    def azure_inputs(self):
        parts = [make(day="2024-05-15", fold=1), make(day="2024-05-16", fold=2), make(day="2024-05-17", fold=3)]
        extra = [one_run("x_d77", "2024-05-15", 0.02, 0.06, 50.0),                          # D77 target
                 one_run("x_lead5", "2024-05-15", 0.01, 0.008, 40.0, lead_min=5),
                 one_run("x_input", "2024-05-15", 0.01, 0.008, 40.0, demand_measure="input")]
        parts += extra
        return pd.concat([p[0] for p in parts]), pd.concat([p[1] for p in parts])

    def test_chronos2_only_when_asked(self):
        """D97 (verifier, 2 Dec): older chronos2 rows without hourly rows are ignored by default; with
        --versions ...,chronos2 they are analysed as their own version."""
        import tempfile
        runs, hourly = self.azure_inputs()
        r, h = one_run("c2", "2024-05-15", 0.01, 0.008, 40.0, version="chronos2")
        with tempfile.TemporaryDirectory() as tmp:            # default: the hourly-less chronos2 row is not used
            _, o = run_main(tmp, pd.concat([runs, r]), hourly, profiles())
            self.assertNotIn("chronos2", set(o["levels"]["version"]))
        with tempfile.TemporaryDirectory() as tmp:            # asked for, without hourly rows: stops
            with self.assertRaisesRegex(ValueError, "without hourly rows"):
                run_main(tmp, pd.concat([runs, r]), hourly, profiles(), ["--versions", "lgbm,naive_yday,chronos2"])
        with tempfile.TemporaryDirectory() as tmp:            # asked for, with hourly rows: its own version
            _, o = run_main(tmp, pd.concat([runs, r]), pd.concat([hourly, h]), profiles(),
                            ["--versions", "lgbm,naive_yday,chronos2"])
            self.assertIn("chronos2", set(o["levels"]["version"]))
        with self.assertRaisesRegex(SystemExit, "--versions must come from"):
            F.main(["--runs", "/nonexistent/runs.csv", "--versions", "chronos2_q99"])

    def test_chat_filter_like_days_and_dirtiest_labels(self):
        import tempfile
        runs, hourly = self.azure_inputs()
        with tempfile.TemporaryDirectory() as tmp:
            out, o = run_main(tmp, runs, hourly, profiles())
        self.assertIn("excluded 3 of 18 runs.csv rows", out)
        self.assertIn("1 with a shortage_target that is not a level target, 1 with lead_min not 10, "
                      "1 with demand_measure not weighted", out)
        lv = o["levels"]
        self.assertEqual(set(lv["lead_min"]), {10})
        self.assertEqual(set(lv["demand_measure"]), {"weighted"})
        one = lv[(lv["fold"] == 1) & (lv["reliability"] == 0.95)]
        self.assertEqual(len(one), 1)
        # 0.95 between shares 0.04 (12 kWh) and 0.08 (10 kWh); the D77 point (0.06, 50 kWh) would give 31.
        self.assertAlmostEqual(one["idle_kwh"].iloc[0], 11.5)
        # Like days from chat folds 1-2; fold 3 is not a like day.
        self.assertEqual(dict(lv.groupby("fold")["like_day"].all()), {1: True, 2: True, 3: False})
        self.assertFalse(lv[lv["fold"] == 3]["in_main_result"].any())
        ds = o["dirtiest"]
        for col in ("like_day", "in_main_result", "status", "share_flag"):
            self.assertIn(col, ds.columns)
        self.assertEqual(len(ds), 3 * 4)                     # every row kept: 3 curves x 4 steps
        f3 = ds[ds["fold"] == 3]
        self.assertFalse(f3["like_day"].any()); self.assertFalse(f3["in_main_result"].any())
        main = ds[(ds["fold"] == 1) & (ds["to"] == 0.99)].iloc[0]
        self.assertTrue(main["in_main_result"]); self.assertEqual(main["status"], "ok")
        self.assertAlmostEqual(main["dirtiest_share"], 0.25)  # flat intensity: 6 of 24 tied hours
        hi = ds[(ds["fold"] == 1) & (ds["to"] == 0.999)].iloc[0]
        self.assertEqual(hi["status"], F.TOO_FEW); self.assertTrue(pd.isna(hi["dirtiest_share"]))
        self.assertFalse(hi["in_main_result"])
        rb = o["robustness"]
        self.assertEqual(set(rb["like_days"]), {2})
        self.assertEqual(set(rb["statement_status"]), {F.STATEMENT_STATUS})

    def test_derived_fewer_than_two_like_days_stops(self):
        import tempfile
        parts = [make(day="2024-05-15", fold=1), make(day="2024-05-17", fold=3)]
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(SystemExit) as cm:
                run_main(tmp, pd.concat([p[0] for p in parts]), pd.concat([p[1] for p in parts]), profiles())
        self.assertIn("Fewer than 2 like test days (1)", str(cm.exception))

    def test_coding_needs_like_days(self):
        import tempfile
        parts = [make(day="2024-05-14", fold=2), make(day="2024-05-15", fold=3)]
        runs = pd.concat([p[0] for p in parts]).assign(series="coding")
        hourly = pd.concat([p[1] for p in parts])
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(SystemExit):
                run_main(tmp, runs, hourly, profiles(), ["--series", "coding"])
            _, o = run_main(tmp, runs, hourly, profiles(), ["--series", "coding", "--like-days", "2024-05-14,2024-05-15"])
        self.assertTrue(o["levels"]["like_day"].all())

    def test_burstgpt_all_test_days_are_like_days(self):
        import tempfile
        parts = [make_trace(30 + i, fold=i + 1) for i in range(4)]
        runs, hourly = pd.concat([p[0] for p in parts]), pd.concat([p[1] for p in parts])
        with tempfile.TemporaryDirectory() as tmp:
            _, o = run_main(tmp, runs, hourly, profiles(),
                            ["--dataset", "burstgpt", "--single-day-type", "weekday"])
        self.assertTrue(o["levels"]["like_day"].all())
        self.assertEqual(set(o["robustness"]["like_days"]), {4})
        ds = o["dirtiest"]
        top = ds[ds["to"] == 1.0]
        self.assertEqual(len(top), 4)
        self.assertTrue(top["in_main_result"].all())
        self.assertTrue(((top["dirtiest_share"] - 0.25).abs() < 1e-12).all())


class Ties(unittest.TestCase):
    def share(self, extra_local_hour):
        # ERCOT local hours 0-3: 400, 4-7: 300 (four hours tied across the 6-hour cut-off), others 100.
        p = grid_profile("ERCOT", [400 if x < 4 else 300 if x < 8 else 100 for x in range(24)])
        r, h = make()
        rid = r["run_id"].iloc[-1]
        utc = (extra_local_hour + 5) % 24                       # ERCOT UTC-5; 2024-05-15 is a Wednesday
        h.loc[(h["run_id"] == rid) & (h["hour_start"] == f"2024-05-15T{utc:02d}:00:00Z"), "idle_kwh"] += 3.0
        r.loc[r["run_id"] == rid, "idle_kwh"] += 3.0
        return F.dirtiest_share(r, h, p, "ERCOT").set_index("to").loc[1.0, "dirtiest_share"]

    def test_tied_hours_split_proportionally(self):
        # Step 0.999 -> 1.0: +0.25 kWh in every hour, +3 kWh in one tied (300) hour. Weights: hours 0-3 = 1,
        # hours 4-7 = (6 - 4) / 4 = 0.5. total = (0.25 x 4400 + 900) / 1000 = 2.0;
        # dirty = (0.25 x (1600 + 0.5 x 1200) + 0.5 x 900) / 1000 = 1.0; share = 0.5 wherever the tied hour is.
        self.assertAlmostEqual(self.share(4), 0.5)
        self.assertAlmostEqual(self.share(7), 0.5)

    def test_weights(self):
        w = F._dirty_weights([5, 5, 5, 1, 1, 1, 1, 1], 0.25)
        self.assertEqual(list(w), [2 / 3] * 3 + [0.0] * 5)
        self.assertAlmostEqual(F._dirty_weights([float(x) for x in range(24)]).sum(), 6.0)


class DirtiestRepair(unittest.TestCase):
    def test_share_outside_0_1_is_flagged(self):
        p = grid_profile("ERCOT", [400 if x == 0 else 100 for x in range(24)])
        r, h = make()
        rid = r["run_id"].iloc[-1]
        sel = h["run_id"] == rid
        h.loc[sel, "idle_kwh"] = 20 / 24                          # same as the 0.001 run ...
        h.loc[sel & (h["hour_start"] == "2024-05-15T05:00:00Z"), "idle_kwh"] += 1.0     # local 0 (dirty)
        h.loc[sel & (h["hour_start"] == "2024-05-15T15:00:00Z"), "idle_kwh"] -= 0.9     # local 10 (clean)
        ds = F.dirtiest_share(r, h, p, "ERCOT").set_index("to")
        # total = (400 - 90) / 1000 = 0.31. Dirty: local 0 (weight 1) plus 23 tied hours at 100, each 5/23, so
        # the clean -0.09 kg counts 5/23: dirty = 0.4 - 0.09 x 5 / 23; share about 1.23 > 1.
        self.assertAlmostEqual(ds.loc[1.0, "dirtiest_share"], (0.4 - 0.09 * 5 / 23) / 0.31)
        self.assertEqual(ds.loc[1.0, "share_flag"], F.SHARE_FLAG)
        self.assertEqual(ds.loc[0.99, "share_flag"], "")

    def test_only_ok_steps_get_a_share(self):
        r, h = make()
        key = tuple(r[F.CURVE_KEYS].iloc[0])
        ds = F.dirtiest_share(r, h, profiles(), "ERCOT", ok_steps={(key, 0.99, 0.999): "ok",
                                                                   (key, 0.999, 1.0): F.NOT_SEPARABLE},
                              like_days=["2024-05-15"]).set_index("to")
        self.assertAlmostEqual(ds.loc[0.999, "dirtiest_share"], 0.25)
        self.assertTrue(ds.loc[0.999, "in_main_result"])
        self.assertTrue(pd.isna(ds.loc[1.0, "dirtiest_share"]))
        self.assertEqual(ds.loc[1.0, "status"], F.NOT_SEPARABLE)
        self.assertFalse(ds.loc[1.0, "in_main_result"])
        self.assertEqual(ds.loc[0.95, "status"], "no step row")
        s2 = F.dirtiest_share(r, h, profiles(), "ERCOT", ok_steps={(key, 0.99, 0.999)}).set_index("to")
        self.assertTrue(pd.isna(s2.loc[1.0, "dirtiest_share"]))
        self.assertAlmostEqual(s2.loc[0.999, "dirtiest_share"], 0.25)

    def test_figure_table_one_bar_per_version_main_rows_only(self):
        rows = [dict(version=v, grid="ERCOT", to=0.99, dirtiest_share=x, in_main_result=m)
                for v, x, m in (("lgbm", 0.2, True), ("lgbm", 0.4, True), ("naive_yday", 0.6, True),
                                ("lgbm", 0.9, False))]
        t = F.dirtiest_table(pd.DataFrame(rows))
        self.assertEqual(sorted(t.columns), [("lgbm", "ERCOT"), ("naive_yday", "ERCOT")])
        self.assertAlmostEqual(t.loc[0.99, ("lgbm", "ERCOT")], 0.3)
        self.assertAlmostEqual(t.loc[0.99, ("naive_yday", "ERCOT")], 0.6)


class StepsRepair(unittest.TestCase):
    def test_missing_achieved_share_at_tuned_target(self):
        # Level 0.999 is still read (between 0.0 and 0.008), but the 0.001 run has no achieved share.
        r, h = make(shares=(0.12, 0.06, 0.008, None, 0.0))
        runs = F.run_carbon(r, h, profiles(), ["ERCOT"])
        st = F.steps(F.levels(runs, ["ERCOT"], "burstgpt"), runs, ["ERCOT"]).set_index("to")
        self.assertEqual(st.loc[0.999, "status"], F.NO_SHARE)
        self.assertEqual(st.loc[1.0, "status"], F.NO_SHARE)
        self.assertTrue(pd.isna(st.loc[1.0, "d_idle_kwh"]))


def synth_steps(prev, cur, cur_status=None, **key):
    """Made-up step rows: per test day, step 0.95->0.99 has value prev[i] and step 0.99->0.999 cur[i]."""
    rows = []
    for i, (p, c) in enumerate(zip(prev, cur)):
        k = {**KEY, "fold": i + 1, "test_day": f"d{i:03d}", **key}
        rows.append({**k, "from": 0.95, "to": 0.99, "status": "ok", "v": p})
        rows.append({**k, "from": 0.99, "to": 0.999, "status": (cur_status or {}).get(i, "ok"), "v": c})
    return pd.DataFrame(rows), [f"d{i:03d}" for i in range(len(prev))]


class RobustnessRepair(unittest.TestCase):
    def verdict(self, prev, cur, dataset="burstgpt", cur_status=None):
        st, days = synth_steps(prev, cur, cur_status)
        rb = F.robustness(st, dataset, days, "v").set_index("step")
        return rb.loc["0.99->0.999"]

    def test_denominator_counts_all_like_days(self):
        bad = {3: F.RUN_MISSING, 4: F.RUN_MISSING}
        r = self.verdict([1.0] * 5, [2.0] * 5, cur_status=bad)          # 3 good of 5 like days = 60%
        self.assertEqual(r["verdict"], "inconclusive")
        self.assertEqual((r["usable_days"], r["like_days"]), (3, 5))
        r4 = self.verdict([1.0] * 4, [2.0] * 4, cur_status={3: F.RUN_MISSING})   # 3 of 4 = 75%: holds
        self.assertEqual(r4["verdict"], "costs more per point (holds)")

    def test_in_total_is_required(self):
        # 3 of 4 days more (75%), but in total less (3.4 < 4.0): not "holds".
        self.assertEqual(self.verdict([1.0] * 4, [1.1, 1.1, 1.1, 0.1])["verdict"], "inconclusive")
        self.assertEqual(self.verdict([1.0] * 4, [1.1, 1.1, 1.1, 0.9])["verdict"], "costs more per point (holds)")

    def test_azure_high_levels_too_few_and_statement_pending(self):
        st, days = synth_steps([1.0, 1.0], [2.0, 2.0])
        rb = F.robustness(st, "azure", days, "v").set_index("step")
        self.assertEqual(rb.loc["0.99->0.999", "verdict"], F.TOO_FEW)
        self.assertEqual(rb.loc["0.999->1.0", "verdict"], F.TOO_FEW)
        self.assertEqual(rb.loc["0.95->0.99", "verdict"], "inconclusive (no usable day)")
        self.assertEqual(set(rb["statement_status"]), {"statement pending team decision #44"})


class NonMonotone(unittest.TestCase):
    def pts(self, shares, idle):
        return pd.DataFrame(dict(shortage_target=TARGETS, short_minute_pct=shares, idle_kwh=idle,
                                 spare_server_hours=[x / 1.86 for x in idle], net_saved_kwh=0.0))

    def test_exact_tie_flag_matches_matched(self):
        from src import matched as M
        p = self.pts([0.05, 0.05, 0.01, 0.001, 0.0], [12, 10, 15, 20, 26])   # sorted: target 0.05 (10), 0.10 (12)
        a = F.read_at(p, 0.05, ["spare_server_hours", "idle_kwh"])
        self.assertEqual(a["status"], "exact (tie, mean)")
        self.assertEqual(a["non_monotone"], "spare_server_hours;idle_kwh")
        self.assertEqual(a["non_monotone"], M.interpolate(p, 0.05)["non_monotone"])

    def test_interpolated_flag_and_clean_curve(self):
        p = self.pts([0.08, 0.04, 0.008, 0.0009, 0.0], [10, 12, 9, 20, 26])
        self.assertEqual(F.read_at(p, 0.01, ["idle_kwh"])["non_monotone"], "idle_kwh")
        self.assertEqual(F.read_at(p, 0.05, ["idle_kwh"])["non_monotone"], "")

    def test_flags_agree_with_matched_on_random_curves(self):
        from src import matched as M
        import random
        random.seed(2)
        for _ in range(300):
            shares = [random.choice([0.0, 0.001, 0.01, 0.05, 0.1, None]) for _ in range(5)]
            idle = [random.random() for _ in range(5)]
            p = pd.DataFrame(dict(shortage_target=TARGETS, short_minute_pct=shares, idle_kwh=idle,
                                  spare_server_hours=[random.random() for _ in range(5)], net_saved_kwh=0.0))
            for s_star in (0.1, 0.05, 0.01, 0.001, 0.0):
                b = M.interpolate(p, s_star)
                if b["status"] != M.NOT_COMPARABLE:
                    self.assertEqual(F.read_at(p, s_star, ["spare_server_hours", "idle_kwh"])["non_monotone"],
                                     b["non_monotone"])


class TestDayCheck(unittest.TestCase):
    def test_azure_hour_on_another_utc_day_stops(self):
        r, h = make()
        h.loc[h.index[23], "hour_start"] = "2024-05-16T00:00:00Z"        # still 24 distinct hours
        with self.assertRaises(ValueError):
            F.run_carbon(r, h, profiles(), ["ERCOT"])

    def test_trace_hour_on_another_trace_day_stops(self):
        r, h = make_trace(30, 1)
        F.run_carbon(r, h, profiles(), ["ERCOT"], day_types="weekday")    # passes as built
        h2 = h.copy(); h2.loc[h2.index[0], "hour_start"] = "d031-00"
        with self.assertRaises(ValueError):
            F.run_carbon(r, h2, profiles(), ["ERCOT"], day_types="weekday")
        with self.assertRaises(ValueError):
            F.run_carbon(r.assign(test_day="2024-05-15"), h, profiles(), ["ERCOT"], day_types="weekday")

    def test_trace_iso_test_day_with_day0(self):
        # 2 Dec (David's AI): runs.csv holds the stand-in ISO date the simulator writes; with day 0 it maps to dNNN.
        r, h = make_trace(30, 1)
        iso = (pd.Timestamp("2001-01-03") + pd.Timedelta(days=30)).strftime("%Y-%m-%d")
        F.run_carbon(r.assign(test_day=iso), h, profiles(), ["ERCOT"], day_types="weekday", trace_day0="2001-01-03")
        with self.assertRaises(ValueError):                                # one day off
            F.run_carbon(r.assign(test_day=iso), h, profiles(), ["ERCOT"], day_types="weekday",
                         trace_day0="2001-01-04")
        with self.assertRaises(ValueError):                                # no day 0: still stops
            F.run_carbon(r.assign(test_day=iso), h, profiles(), ["ERCOT"], day_types="weekday")


if __name__ == "__main__":
    unittest.main()
