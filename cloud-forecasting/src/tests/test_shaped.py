"""What this file is for: synthetic checks of src/shaped.py (F1 margins that follow the day, D96): the percent-of-
forecast search (smallest c on the 0.001 grid, matches a brute-force search, refuses non-positive forecasts), how each
margin form is applied, the tune day as the only tuning input, the written rows (one daily row and 24 hourly rows per
run, sums equal), the hour-of-day form for BurstGPT, and the refusals (append-only, dirty tree, unrecorded approval,
other versions, a changed forecast, the rollback when the hourly append fails, hod tuning equal to the simulator's control_hod). New (2 Dec 2026). Uses the runner tests' fake module and made-up demand in a temporary git
repository; no Azure data, no model run."""
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from src import shaped, simulator  # noqa: E402
import test_hourly as th  # noqa: E402

CAP = 10.0                     # tokens per second per server in the unit tests below


class SearchTests(unittest.TestCase):
    def setUp(self):
        rng = np.random.default_rng(7)
        self.f = rng.uniform(2000, 9000, 40)                                  # varying, positive forecasts
        self.m = (self.f[:, None] / 5) * rng.uniform(0.6, 1.5, (40, 5))       # minutes around the forecast

    def short(self, c):
        return simulator.interval_metrics(self.f, self.m, c * self.f, CAP)["short_minutes"]

    def test_smallest_c_on_the_grid(self):
        for target in (0.1, 0.05, 0.01, 0.001):
            allowed = int(np.floor(target * self.m.size))
            c = shaped.search_pct(self.f, self.m, CAP, target)
            self.assertLessEqual(self.short(c), allowed)
            self.assertGreater(self.short(round(c - shaped.PCT_STEP, 6)), allowed)
            self.assertAlmostEqual(c / shaped.PCT_STEP, round(c / shaped.PCT_STEP), places=6)

    def test_matches_brute_force(self):
        allowed = int(np.floor(0.05 * self.m.size))
        brute = next(n * shaped.PCT_STEP for n in range(-1000, 5000) if self.short(n * shaped.PCT_STEP) <= allowed)
        self.assertAlmostEqual(shaped.search_pct(self.f, self.m, CAP, 0.05), brute, places=6)

    def test_stricter_target_never_needs_a_smaller_c(self):
        cs = [shaped.search_pct(self.f, self.m, CAP, t) for t in (0.1, 0.05, 0.01, 0.001, 0.0005)]
        self.assertEqual(cs, sorted(cs))

    def test_buffer_is_a_share_of_the_forecast(self):
        margin = shaped.applied_margin({"mode": "pct", "c": 0.25}, self.f, np.zeros(40, int))
        np.testing.assert_allclose(margin, 0.25 * self.f)

    def test_hod_margin_by_hour(self):
        shape = np.arange(24) * 10.0
        hours = np.array([0, 5, 23, 5])
        np.testing.assert_allclose(shaped.applied_margin({"mode": "hod", "c": -3.0, "shape": shape.tolist()},
                                                         np.ones(4), hours), shape[hours] - 3.0)

    def test_non_positive_forecast_stops(self):
        f = self.f.copy()
        f[3] = 0.0
        with self.assertRaisesRegex(SystemExit, "positive forecast"):
            shaped.search_pct(f, self.m, CAP, 0.01)

    def test_mode_by_series(self):
        self.assertEqual(shaped.mode_of("chat"), "pct")
        self.assertEqual(shaped.mode_of("coding"), "pct")
        self.assertEqual(shaped.mode_of("burstgpt"), "hod")


class ShapedRunTests(unittest.TestCase):
    """End to end in the hourly tests' temporary repository (chat fold 1: train 12-13, tune 14, test 15 May)."""
    setUp, tearDown = th.HourlyTests.setUp, th.HourlyTests.tearDown
    run_runner, commit_results = th.HourlyTests.run_runner, th.HourlyTests.commit_results
    snapshot = th.HourlyTests.snapshot

    def run_shaped(self, *extra, approval="D96"):
        with patch("builtins.print"):
            shaped.main(["--series", "chat", "--folds", "1", "--targets", "0.05,0.01,0.0005", "--scales", "1",
                         "--approval", approval, *extra])

    def test_writes_one_daily_and_24_hourly_rows_per_run(self):
        self.run_shaped()
        runs = pd.read_csv(self.root / shaped.RUNS_FILE)
        hours = pd.read_csv(self.root / shaped.HOURLY_FILE)
        self.assertEqual(list(runs.columns), shaped.COLUMNS)
        self.assertEqual(len(runs), 2 * 3)
        self.assertTrue(runs["run_id"].str.endswith("_pct").all())
        self.assertTrue((runs["approval"] == "D96").all() and (runs["margin_mode"] == "pct").all())
        self.assertEqual(hours.groupby("run_id").size().tolist(), [24] * 6)
        for _, r in runs.iterrows():
            h = hours[hours["run_id"] == r["run_id"]]
            self.assertEqual(int(h["short_minutes"].sum()), round(r["short_minute_pct"] * 1440))
            self.assertEqual(round(h["spare_server_hours"].sum() * 12), round(r["spare_server_hours"] * 12))
            self.assertAlmostEqual(h["idle_kwh"].sum(), r["idle_kwh"], delta=1e-9)

    def test_daily_row_equals_interval_metrics_with_the_recorded_margin(self):
        self.run_shaped()
        p = simulator._params()
        for _, r in pd.read_csv(self.root / shaped.RUNS_FILE).iterrows():
            import json
            margin = json.loads(r["margin"])
            days, five, minutes, fc, chosen = simulator._day_inputs("chat", 1, r["version"], 10, "test_day", p)
            m = simulator.interval_metrics(fc[chosen].to_numpy(), minutes, margin["c"] * fc[chosen].to_numpy(),
                                           p["capacity"] * r["capacity_scale"], p["idle_kw"])
            self.assertEqual(m["short_minutes"], round(r["short_minute_pct"] * 1440))
            self.assertAlmostEqual(m["idle_kwh"], r["idle_kwh"], delta=1e-9)

    def test_only_the_tune_day_sets_the_margin(self):
        seen = []
        real = simulator._day_inputs

        def spy(series, fold, version, lead, day_key, params):
            seen.append(day_key)
            return real(series, fold, version, lead, day_key, params)
        with patch.object(simulator, "_day_inputs", spy):
            shaped.tune("chat", 1, "lgbm", 1.0, 0.01, simulator._params())
        self.assertEqual(seen, ["tune_day"])

    def test_hour_of_day_form_uses_the_training_shape(self):
        with patch.object(shaped, "mode_of", lambda s: "hod"):
            self.run_shaped()
        runs = pd.read_csv(self.root / shaped.RUNS_FILE)
        self.assertTrue(runs["run_id"].str.endswith("_hod").all())
        p = simulator._params()
        days = simulator._fold("chat", 1)
        training = simulator._demand("chat", 5, days["train_start"], days["train_end"] + pd.Timedelta(days=1), p)
        expected = simulator.hour_of_day_shape(training["demand_tokens"])
        import json
        for m in runs["margin"]:
            rec = json.loads(m)
            self.assertEqual(rec["mode"], "hod")
            np.testing.assert_allclose(rec["shape"], expected)

    def test_hod_tuning_equals_tune_margin(self):
        """M3 (verifier, 2 Dec): the hour-of-day form tunes exactly as control_hod does in the simulator."""
        p = simulator._params()
        varying = list(np.arange(24) * 37.0 - 300.0)      # the fixture's own shape is flat, so hour shifts would hide
        with patch.object(shaped, "mode_of", lambda s: "hod"), \
                patch.object(simulator, "hour_of_day_shape", lambda demand: varying):
            for t in (0.05, 0.01):
                rec = shaped.tune("chat", 1, "naive_yday", 1.0, t, p)
                ref = simulator.tune_margin("chat", 1, "control_hod", 10, "hour_of_day", 1.0, t)
                np.testing.assert_allclose(np.asarray(rec["shape"]) + rec["c"], ref)

    def test_daily_rows_undone_when_hourly_append_fails(self):
        """M1 (verifier, 2 Dec): a failed hourly append leaves runs_shaped.csv as it was."""
        before = self.snapshot()
        real = simulator._append_run

        def failing(path, rows, columns):
            if path.name == Path(shaped.HOURLY_FILE).name:
                raise OSError("disk full")
            return real(path, rows, columns)
        with patch.object(simulator, "_append_run", failing), self.assertRaises(OSError):
            self.run_shaped()
        runs = self.root / shaped.RUNS_FILE
        self.assertEqual(runs.stat().st_size, 0)        # truncated back to its size before the run (none)
        after = {k: v for k, v in self.snapshot().items() if k != runs.name}
        self.assertEqual(after, before)

    def test_changed_forecast_refused(self):
        """M2 (verifier, 2 Dec): a saved forecast changed after the runner wrote it is refused, nothing written."""
        from src import runner
        f = runner.forecast_path(self.root, "lgbm", "chat", 1, 10)
        f.write_bytes(f.read_bytes() + b"\n")
        before = self.snapshot()
        with self.assertRaisesRegex(SystemExit, "refused, nothing written"):
            self.run_shaped()
        self.assertEqual(self.snapshot(), before)

    def test_append_only(self):
        self.run_shaped()
        before = self.snapshot()
        with self.assertRaisesRegex(SystemExit, "Already written"):
            self.run_shaped()
        self.assertEqual(self.snapshot(), before)

    def test_unrecorded_approval_refused(self):
        before = self.snapshot()
        with self.assertRaises(SystemExit):
            self.run_shaped(approval="D9999")
        self.assertEqual(self.snapshot(), before)

    def test_other_versions_refused(self):
        with self.assertRaisesRegex(SystemExit, "--versions"):
            self.run_shaped("--versions", "control_hod")

    def test_chronos2_allowed_but_not_default(self):
        """D97: chronos2 (median) is accepted as a third forecaster; the default stays lgbm and naive_yday."""
        self.assertIn("chronos2", shaped.VERSIONS)
        self.assertNotIn("chronos2_q99", shaped.VERSIONS)
        self.run_shaped()
        self.assertEqual(sorted(pd.read_csv(self.root / shaped.RUNS_FILE)["version"].unique()), ["lgbm", "naive_yday"])

    def test_dirty_tree_refused(self):
        (self.root / "stray.txt").write_text("x = 1\n")
        before = self.snapshot()
        with self.assertRaises(Exception):
            self.run_shaped()
        self.assertEqual(self.snapshot(), before)


if __name__ == "__main__":
    unittest.main()
