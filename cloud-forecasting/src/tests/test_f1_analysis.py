"""What this file is for: tests of src/f1_analysis.py (protocol v0.6 section 6, F1) on made-up numbers only (no real
data, no results). Owner: Reina. New (30 Nov 2026): carbon by local hour and day type, the hourly-sum stop rule,
reading at achieved reliability (exact, interpolated, not reached), step costs, "not separable", the robustness
rule, the dirtiest-hours share, the 2.7 kW range, and the BurstGPT trace clock. Updated 30 Nov after the R2
verification (reopened): Azure 99.9/100% blanked, like-day flag, input checks (blank carbon, 24 hours, duplicates),
missing runs, exact top-25% hours, BurstGPT 75% denominator, agreement with src/matched.py, PJM offset, Memorial
Day, and the fewer-than-2-like-days stop."""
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


if __name__ == "__main__":
    unittest.main()
