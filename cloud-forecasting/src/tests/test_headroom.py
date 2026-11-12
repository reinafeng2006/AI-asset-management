"""What this file is for: tests of src/headroom.py on made-up numbers only (no real data, no results).
Owner: Reina (new file in David's test folder; his files are unchanged). New (10 Nov): first version."""
import math
import sys
import unittest
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from src import headroom as H

KEY = dict(series="chat", fold=1, lead_min=10, capacity_scale=1.0, demand_measure="weighted")


def run(version, idle_kwh, status="estimate"):
    return {**KEY, "version": version, "idle_kwh": idle_kwh, "params_status": status}


def e(version, phase, repeat, kwh, method="estimated", component="cpu", seconds=100.0):
    return dict(version=version, series="chat", fold=1, phase=phase, repeat=repeat, seconds=seconds,
                kwh=kwh, method=method, component=component)


class HeadroomTest(unittest.TestCase):
    def setUp(self):
        self.runs = pd.DataFrame([run("naive_yday", 10.0), run("lgbm", 8.0), run("control_hod", 9.0)])
        rows = []
        for rep in (1, 2, 3):
            rows.append(e("naive_yday", "forecast", rep, 0.001))
            rows += [e("lgbm", "train", rep, 0.010 * rep, "measured", "gpu"),     # median over repeats = 0.020
                     e("lgbm", "train", rep, 0.002),
                     e("lgbm", "forecast", rep, 0.004, "measured", "gpu"),
                     e("lgbm", "forecast", rep, 0.001),
                     e("lgbm", "tune", rep, 5.0, "measured", "gpu")]              # must be ignored
        self.energy = pd.DataFrame(rows)

    def row(self, out, version, scale=1):
        return out[(out.version == version) & (out.ai_efficiency_scale == scale)].iloc[0]

    def test_formula_gross(self):
        out = H.compute(self.runs, self.energy)
        r = self.row(out, "lgbm")
        # extra = (median train 0.022 + forecast 0.005) - naive 0.001 = 0.026; saved = 10 - 8 = 2
        self.assertAlmostEqual(r.extra_model_kwh, 0.026)
        self.assertAlmostEqual(r.saved_kwh, 2.0)
        self.assertAlmostEqual(r.headroom, 2.0 / 0.026)
        self.assertEqual(r.energy_method, "mixed")

    def test_efficiency_scale_divides_forecaster_energy_only(self):
        out = H.compute(self.runs, self.energy)
        self.assertAlmostEqual(self.row(out, "lgbm", 10).headroom, 10 * self.row(out, "lgbm", 1).headroom)
        self.assertAlmostEqual(self.row(out, "lgbm", 10).saved_kwh, 2.0)

    def test_control_uses_copy_yesterday_energy(self):
        r = self.row(H.compute(self.runs, self.energy), "control_hod")
        self.assertAlmostEqual(r.extra_model_kwh, 0.0)
        self.assertTrue(r.headroom is None or (isinstance(r.headroom, float) and math.isnan(r.headroom)))

    def test_missing_energy_is_pending(self):
        runs = pd.concat([self.runs, pd.DataFrame([run("ets", 9.5)])], ignore_index=True)
        r = self.row(H.compute(runs, self.energy), "ets")
        self.assertEqual(r.energy_method, "pending")

    def test_net_subtracts_idle_floor(self):
        energy = pd.concat([self.energy, pd.DataFrame(
            [e("lgbm", "idle_baseline", rep, 36.0 / 3.6e6 * 60, "measured", "gpu", 60.0) for rep in (1, 2, 3)])],
            ignore_index=True)   # 36 W idle floor
        gross = self.row(H.compute(self.runs, energy), "lgbm").extra_model_kwh
        net = self.row(H.compute(self.runs, energy, net=True), "lgbm").extra_model_kwh
        floor = 36.0 * 100.0 / 3.6e6   # 36 W for each 100 s GPU row
        self.assertAlmostEqual(gross - net, 2 * floor)  # one train + one forecast GPU row per repeat

    def test_reliability_is_carried_through(self):
        runs = self.runs.copy()
        runs["short_minute_pct"] = [0.010, 0.025, 0.009]
        r = self.row(H.compute(runs, self.energy), "lgbm")
        self.assertAlmostEqual(r.short_minute_pct, 0.025)
        self.assertAlmostEqual(r.baseline_short_minute_pct, 0.010)

    def test_baseline_must_match_settings(self):
        runs = self.runs.copy()
        runs.loc[runs.version == "lgbm", "capacity_scale"] = 2.0
        self.assertTrue((H.compute(runs, self.energy).version != "lgbm").all())

    def test_energy_is_matched_by_lead_time(self):
        # interfaces v0.5 (proposed): logs carry lead_min; another lead's rows must not be added in.
        energy = pd.concat([self.energy.assign(lead_min=10),
                            self.energy.assign(lead_min=5, kwh=self.energy["kwh"] * 100)], ignore_index=True)
        r = self.row(H.compute(self.runs, energy), "lgbm")
        self.assertAlmostEqual(r.extra_model_kwh, 0.026)


if __name__ == "__main__":
    unittest.main()
