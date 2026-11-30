"""What this file is for: tests of src/f1_analysis.py (protocol v0.6 section 6, F1) on made-up numbers only (no real
data, no results). Owner: Reina. New (30 Nov 2026): carbon by local hour and day type, the hourly-sum stop rule,
reading at achieved reliability (exact, interpolated, not reached), step costs, "not separable", the robustness
rule, the dirtiest-hours share, the 2.7 kW range, and the BurstGPT trace clock."""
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


class Levels(unittest.TestCase):
    def setUp(self):
        r, h = make()
        self.runs = F.run_carbon(r, h, profiles(), ["ERCOT"])
        self.lv = F.levels(self.runs, ["ERCOT"]).set_index("reliability")

    def test_interpolated_between_brackets(self):
        # s* = 0.10 lies above every achieved share (max 0.08): not reached; s* = 0.05 between 0.04 and 0.08.
        self.assertEqual(self.lv.loc[0.90, "status"], F.NOT_REACHED)
        self.assertEqual(self.lv.loc[0.95, "status"], "interpolated")
        self.assertAlmostEqual(self.lv.loc[0.95, "idle_kwh"], 12 + (0.05 - 0.04) / (0.08 - 0.04) * (10 - 12))

    def test_exact_hit_at_100(self):
        self.assertEqual(self.lv.loc[1.0, "status"], "exact")
        self.assertAlmostEqual(self.lv.loc[1.0, "idle_kwh"], 26)


class Steps(unittest.TestCase):
    def test_step_costs_and_not_reached(self):
        r, h = make()
        runs = F.run_carbon(r, h, profiles(), ["ERCOT"])
        st = F.steps(F.levels(runs, ["ERCOT"]), runs, ["ERCOT"]).set_index("to")
        self.assertEqual(st.loc[0.95, "status"], F.NOT_REACHED)          # 90% not reached
        self.assertEqual(st.loc[0.99, "status"], "ok")
        self.assertGreater(st.loc[1.0, "d_idle_kwh"], 0)
        self.assertAlmostEqual(st.loc[1.0, "d_idle_kwh_per_point"], st.loc[1.0, "d_idle_kwh"] / 0.1)

    def test_not_separable(self):
        # Runs tuned at 1% and 0.1% reach 0.001 and 0.0009: closer than half the target gap (0.0045).
        r, h = make(shares=(0.12, 0.04, 0.001, 0.0009, 0.0))
        runs = F.run_carbon(r, h, profiles(), ["ERCOT"])
        st = F.steps(F.levels(runs, ["ERCOT"]), runs, ["ERCOT"]).set_index("to")
        self.assertEqual(st.loc[0.999, "status"], F.NOT_SEPARABLE)
        self.assertTrue(pd.isna(st.loc[0.999, "d_idle_kwh"]))


class Robustness(unittest.TestCase):
    def build(self, idle2):
        r1, h1 = make(day="2024-05-15", fold=1, shares=(0.12, 0.06, 0.012, 0.0011, 0.0), idle=(10, 12, 15, 20, 26))
        r2, h2 = make(day="2024-05-16", fold=2, shares=(0.12, 0.06, 0.012, 0.0011, 0.0), idle=idle2)
        runs = F.run_carbon(pd.concat([r1, r2]), pd.concat([h1, h2]), profiles(), ["ERCOT"])
        st = F.steps(F.levels(runs, ["ERCOT"]), runs, ["ERCOT"])
        return F.robustness(st, "azure", ["2024-05-15", "2024-05-16"]).set_index("step")

    def test_holds_when_true_in_total_and_every_day(self):
        rb = self.build((10, 12, 15, 20, 26))
        self.assertEqual(rb.loc["0.99->0.999", "verdict"], "costs more per point (holds)")

    def test_inconclusive_when_one_day_disagrees(self):
        # Day 2: the 99->99.9 step is nearly free, so per point it costs less than 95->99 that day.
        rb = self.build((10, 12, 15, 15.01, 15.02))
        self.assertTrue(rb.loc["0.99->0.999", "verdict"].startswith("inconclusive"))


class DirtiestAndRange(unittest.TestCase):
    def test_extra_carbon_in_dirty_hours(self):
        # Extra kWh at the 100% run sits in UTC hour 0 = local 19:00 on the previous day (Tue, weekday) for ERCOT.
        r, h = make(hourly_extra=[0, 0, 0, 0, 3.0])
        dirty = [(0 - 5) % 24]
        ds = F.dirtiest_share(r, h, profiles(dirty_hours=dirty), "ERCOT").set_index("to")
        self.assertGreater(ds.loc[1.0, "dirtiest_share"], 0.5)

    def test_range_scales_kwh_and_kg(self):
        df = pd.DataFrame({"idle_kwh": [1.86], "kg_co2_ERCOT": [0.186], "status": ["ok"]})
        out = F.with_range(df)
        self.assertAlmostEqual(out["idle_kwh"].iloc[0], 2.7)
        self.assertAlmostEqual(out["kg_co2_ERCOT"].iloc[0], 0.27)


if __name__ == "__main__":
    unittest.main()
