"""What this file is for: tests of src/headroom.py on made-up numbers only (no real data, no results).
Owner: Reina (new file in David's test folder; his files are unchanged). New (10 Nov): first version.
New (12 Nov, relay leg 6): tests of net_saved_kwh (D56, R53), measured_kwh_share (R17) and one idle baseline
per repeat (R16). New (13 Nov, relay leg 10): runs carry shortage_target, and a test that each version row is
paired with the copy-yesterday row at the same target (R94). New (18 Nov, relay leg 15): expected values charge
training kWh / 28 per test day (D87; R124), so they fail under D52's old "in full" rule."""
import math
import sys
import unittest
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from src import headroom as H

# D87: lgbm's charged extra energy = median train 0.022 / 28 + forecast 0.005 - naive 0.001 (old rule: 0.026)
EXTRA = 0.022 / 28 + 0.005 - 0.001
FLOOR = 36.0 * 100.0 / 3.6e6   # 36 W idle floor for each 100 s GPU row
KEY = dict(series="chat", fold=1, lead_min=10, capacity_scale=1.0, shortage_target=0.01, demand_measure="weighted")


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
        # D87: extra = (median train 0.022 / 28 + forecast 0.005) - naive 0.001; saved = 10 - 8 = 2
        self.assertAlmostEqual(r.extra_model_kwh, EXTRA, places=12)
        self.assertAlmostEqual(r.saved_kwh, 2.0)
        self.assertAlmostEqual(r.headroom, 2.0 / EXTRA)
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
        # one train GPU row (charged / 28, D87) + one forecast GPU row per repeat
        self.assertAlmostEqual(gross - net, FLOOR / 28 + FLOOR, places=12)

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
        self.assertAlmostEqual(r.extra_model_kwh, EXTRA, places=12)

    def idle_rows(self, reps=(1, 2, 3), **extra):
        return pd.DataFrame([{**e("lgbm", "idle_baseline", rep, 36.0 / 3.6e6 * 60, "measured", "gpu", 60.0),
                              **extra} for rep in reps])

    def test_net_saving_per_scale_and_basis(self):
        # D56 (R53): net_saved_kwh = saved - extra, for every efficiency scale and both energy bases.
        energy = pd.concat([self.energy, self.idle_rows()], ignore_index=True)
        out = pd.concat([H.compute(self.runs, energy), H.compute(self.runs, energy, net=True, scales=(1,))],
                        ignore_index=True)
        lg = out[out.version == "lgbm"]
        self.assertEqual(len(lg), 4)
        for _, r in lg.iterrows():
            self.assertAlmostEqual(r.net_saved_kwh, r.saved_kwh - r.extra_model_kwh)
        self.assertAlmostEqual(self.row(out, "lgbm", 1).net_saved_kwh, 2.0 - EXTRA, places=12)
        self.assertAlmostEqual(self.row(out, "lgbm", 10).net_saved_kwh, 2.0 - EXTRA / 10, places=12)
        self.assertEqual(self.row(out, "control_hod").net_saved_kwh, 1.0)   # extra 0: net = saved

    def test_net_saving_empty_when_energy_pending(self):
        runs = pd.concat([self.runs, pd.DataFrame([run("ets", 9.5)])], ignore_index=True)
        r = self.row(H.compute(runs, self.energy), "ets")
        self.assertTrue(r.net_saved_kwh is None or math.isnan(r.net_saved_kwh))

    def test_measured_kwh_share(self):
        # R17: lgbm rows over 3 repeats: measured gpu train 0.06 + forecast 0.012; estimated 0.006 + 0.003.
        # Train rows are weighted by 1/28 as in the charged energy (D87).
        out = H.compute(self.runs, self.energy)
        self.assertAlmostEqual(self.row(out, "lgbm").measured_kwh_share,
                               (0.06 / 28 + 0.012) / (0.066 / 28 + 0.015), places=12)
        self.assertAlmostEqual(self.row(out, "control_hod").measured_kwh_share, 0.0)
        self.assertEqual(list(out.columns), H.OUT_COLUMNS)

    def test_net_needs_exactly_one_idle_baseline_per_repeat(self):
        # R16: a second baseline for the same repeat (e.g. another session) is ambiguous; a missing one fails.
        two = pd.concat([self.energy, self.idle_rows(), self.idle_rows(reps=(1,))], ignore_index=True)
        with self.assertRaisesRegex(ValueError, "2 idle_baseline rows match .*repeat=1"):
            H.compute(self.runs, two, net=True)
        missing = pd.concat([self.energy, self.idle_rows(reps=(1, 2))], ignore_index=True)
        with self.assertRaisesRegex(ValueError, "0 idle_baseline rows match .*repeat=3"):
            H.compute(self.runs, missing, net=True)

    def test_idle_baseline_matched_by_lead_time(self):
        # R16: with lead_min in the log (runner.py), another lead's baseline for the same repeat is not used.
        energy = pd.concat([self.energy.assign(lead_min=10), self.idle_rows(lead_min=10),
                            self.idle_rows(lead_min=5).assign(kwh=1.0)], ignore_index=True)
        net = self.row(H.compute(self.runs, energy, net=True), "lgbm").extra_model_kwh
        self.assertAlmostEqual(net, EXTRA - FLOOR / 28 - FLOOR, places=12)

    def test_runs_paired_only_at_same_shortage_target(self):
        # R94 (D67): with runs at 0.005, 0.01 and 0.02, each version row pairs with copy-yesterday at its own
        # target, and the main figures at 0.01 are those of the single-target setUp.
        main = H.compute(self.runs, self.energy)
        idle = {0.005: (12.0, 7.0), 0.02: (9.0, 8.5)}   # (naive_yday, lgbm) idle kWh at the other targets
        extra = []
        for t, (b, v) in idle.items():
            extra += [{**run("naive_yday", b), "shortage_target": t}, {**run("lgbm", v), "shortage_target": t}]
        # put the other targets first, so a match that ignored the target would pick a wrong copy-yesterday row
        runs = pd.concat([pd.DataFrame(extra), self.runs], ignore_index=True)
        out = H.compute(runs, self.energy)
        lg = out[(out.version == "lgbm") & (out.ai_efficiency_scale == 1)]
        self.assertEqual(sorted(lg.shortage_target), [0.005, 0.01, 0.02])
        saved = dict(zip(lg.shortage_target, lg.saved_kwh))
        self.assertAlmostEqual(saved[0.005], 5.0)
        self.assertAlmostEqual(saved[0.02], 0.5)
        at_main = out[out.shortage_target == 0.01].reset_index(drop=True)
        pd.testing.assert_frame_equal(at_main, main)
        self.assertEqual(list(out.columns), H.OUT_COLUMNS)

    def test_training_spread_over_28_days(self):
        # D87 (R124): each test day is charged training kWh / 28 + that day's forecasting kWh, for every
        # trained version (nn, lgbm, ets, ...); untrained versions (Chronos-2) have no train rows and no share.
        self.assertEqual(H.RETRAIN_INTERVAL_DAYS, 28)
        runs = pd.DataFrame([run("naive_yday", 10.0), run("nn", 8.0), run("ets", 8.0), run("chronos2", 8.0)])
        rows = [e("naive_yday", "forecast", 1, 0.0)]
        for v in ("nn", "ets"):
            rows += [e(v, "train", 1, 2.8, "measured", "gpu"), e(v, "forecast", 1, 0.5, "measured", "gpu")]
        rows.append(e("chronos2", "forecast", 1, 0.5, "measured", "gpu"))
        out = H.compute(runs, pd.DataFrame(rows), scales=(1, 2))
        for v in ("nn", "ets"):
            self.assertAlmostEqual(self.row(out, v).extra_model_kwh, 2.8 / 28 + 0.5)       # old rule: 3.3
            self.assertAlmostEqual(self.row(out, v).net_saved_kwh, 2.0 - 0.6)
            self.assertAlmostEqual(self.row(out, v, 2).extra_model_kwh, 0.6 / 2)           # scale after / 28
        self.assertAlmostEqual(self.row(out, "chronos2").extra_model_kwh, 0.5)
        e_v, method, share = H.model_energy(pd.DataFrame(rows), "nn", "chat", 1)
        self.assertAlmostEqual(e_v, 0.6)
        self.assertEqual((method, share), ("measured", 1.0))


if __name__ == "__main__":
    unittest.main()
