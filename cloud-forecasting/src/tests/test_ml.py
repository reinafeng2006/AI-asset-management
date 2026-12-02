"""What this file is for: synthetic checks of David's ML forecasters (src/models/ml.py): output schema,
no look-ahead (CHK-02 poison-future test), fit once on training days only, fixed seeds and the q99 goal.
New (review round 2, 12 Nov). Uses a made-up demand series on the chat fold calendar; no Azure data,
no model run on real data. Skipped where LightGBM or torch is not installed. New (12 Nov, relay leg 2): NN fit
and predict restore the process-wide deterministic setting (R29); CUBLAS_WORKSPACE_CONFIG is set (R30).
New (12 Nov, relay leg 6): a `*_q99` version copies point_tokens from its twin's saved file and fits only the
99% model; a missing twin file stops it (D52, R40). New (13 Nov, relay leg 10): `nn`/`nn_q99` and Chronos-2
refuse a non-cuda device unless CF_ALLOW_CPU_FOR_GPU_VERSIONS=1 (the runner's CPU debug path); the NN tests
below set it, because this check runs on CPU-only machines (D52, R56). New (30 Nov, sprint D5): a BurstGPT series
trains on its first 28 days only, the same rows for every fold, and refuses a fold whose tune day is a training day."""
import importlib.util
import os
import sys
import tempfile
import unittest
from unittest.mock import patch
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from src.models import ml  # noqa: E402

HAS_LGBM = importlib.util.find_spec("lightgbm") is not None
HAS_TORCH = importlib.util.find_spec("torch") is not None


def synthetic():
    """12-19 May, 5-minute steps: daily cycle + slow trend + fixed-seed noise (tokens)."""
    idx = pd.date_range("2024-05-12", "2024-05-19", freq="5min", tz="UTC", inclusive="left")
    minute = (idx.hour * 60 + idx.minute).to_numpy()
    rng = np.random.default_rng(1)
    y = 1e6 + 4e5 * np.sin(2 * np.pi * minute / 1440) + 2e3 * np.arange(len(idx)) / 288 + rng.normal(0, 2e4, len(idx))
    return pd.Series(y, index=idx, name="demand_tokens")


def twin_file(tmp, model, y, device=None):
    """Save the exact twin's forecasts (tune + test) as the runner would; returns the path."""
    kw = {"device": device} if device else {}
    path = Path(tmp) / f"{model}_chat_fold1_lead10.csv"
    ml.forecast("chat", 1, 10, "exact", model=model, y=y, **kw).to_csv(path, index=False)
    ml.clear()
    return path


class FeatureTests(unittest.TestCase):
    def test_inputs_use_only_data_before_decision_time(self):
        # CHK-02 at the input level: poison every value at or after each target's decision time.
        y = synthetic()
        targets = pd.date_range("2024-05-15", periods=288, freq="5min", tz="UTC")
        clean, last = ml.features(y, targets, 10)
        for poison in (np.nan, 1e12):
            for i in range(0, 288, 37):
                decision = targets[i] - pd.Timedelta(minutes=10)
                bad = y.copy()
                bad[bad.index >= decision] = poison
                X, l = ml.features(bad, targets[i:i + 1], 10)
                np.testing.assert_array_equal(X[0], clean[i])
                self.assertEqual(l[0], last[i])

    def test_last_input_is_the_interval_before_the_decision(self):
        y = synthetic()
        target = pd.DatetimeIndex([pd.Timestamp("2024-05-15T12:00:00Z")])
        _, last = ml.features(y, target, 10)
        self.assertEqual(last[0], y[pd.Timestamp("2024-05-15T11:45:00Z")])   # [t-5, t) with t = 11:50

    def test_training_rows_ignore_everything_after_training_days(self):
        y = synthetic()
        X, t = ml.training_rows("chat", 1, 10, y)
        bad = y.copy()
        bad[bad.index >= pd.Timestamp("2024-05-14", tz="UTC")] = 1e12
        X2, t2 = ml.training_rows("chat", 1, 10, bad)
        np.testing.assert_array_equal(X, X2)
        np.testing.assert_array_equal(t, t2)
        self.assertEqual(len(t), 288)          # fold 1: only the second training day has a day-earlier value


class FrozenWindowTests(unittest.TestCase):
    """Sprint D5 (D92, v0.6 §5.2.4): BurstGPT trains on days 0-27 and is frozen for the cycle."""

    @staticmethod
    def long_series():
        idx = pd.date_range("2001-01-03", periods=60 * 288, freq="5min", tz="UTC")
        minute = (idx.hour * 60 + idx.minute).to_numpy()
        rng = np.random.default_rng(2)
        return pd.Series(1e5 + 4e4 * np.sin(2 * np.pi * minute / 1440) + rng.normal(0, 3e3, len(idx)), index=idx)

    @staticmethod
    def days(train_end_day):
        d0 = pd.Timestamp("2001-01-03", tz="UTC")
        return {"train_start": d0, "train_end": d0 + pd.Timedelta(days=train_end_day),
                "tune_day": d0 + pd.Timedelta(days=train_end_day + 1),
                "test_day": d0 + pd.Timedelta(days=train_end_day + 2)}

    def rows(self, series, train_end_day, y):
        with patch.object(ml, "fold_days", lambda s, f: self.days(train_end_day)):
            return ml.training_rows(series, 1, 10, y)

    def test_same_rows_for_every_fold_and_nothing_after_day_27(self):
        y = self.long_series()
        X1, t1 = self.rows("burstgpt", 27, y)                  # tune day 28: first fold of the cycle
        X2, t2 = self.rows("burstgpt", 50, y)                  # a later fold: same frozen rows
        np.testing.assert_array_equal(X1, X2)
        np.testing.assert_array_equal(t1, t2)
        bad = y.copy()
        bad[bad.index >= pd.Timestamp("2001-01-31", tz="UTC")] = 1e12   # day 28 onward poisoned
        X3, t3 = self.rows("burstgpt_conv", 50, bad)
        np.testing.assert_array_equal(X1, X3)
        np.testing.assert_array_equal(t1, t3)
        self.assertEqual(len(t1), 27 * 288)                   # day 0 has no day-earlier value

    def test_refuses_tune_day_inside_the_frozen_window(self):
        with self.assertRaisesRegex(ValueError, "frozen 28-day"):
            self.rows("burstgpt", 20, self.long_series())

    def test_azure_series_unchanged(self):
        y = self.long_series()
        X, t = self.rows("chat", 40, y)                       # Azure keeps its own train_end
        self.assertEqual(len(t), 40 * 288)


@unittest.skipUnless(HAS_LGBM, "lightgbm not installed")
class LightGBMTests(unittest.TestCase):
    def setUp(self):
        ml.clear()

    def test_schema_horizon_and_days(self):
        out = ml.forecast("chat", 1, 10, "exact", model="lgbm", y=synthetic())
        self.assertEqual(list(out.columns), ["decision_time_utc", "target_start_utc", "horizon_steps",
                                             "point_tokens", "q99_tokens"])
        self.assertEqual(len(out), 576)
        self.assertEqual(out["target_start_utc"].iloc[0], "2024-05-14T00:00:00Z")
        self.assertEqual(out["decision_time_utc"].iloc[0], "2024-05-13T23:50:00Z")
        self.assertTrue((out["horizon_steps"] == 3).all())
        self.assertTrue(out["q99_tokens"].isna().all())
        self.assertTrue(np.isfinite(out["point_tokens"]).all())

    def test_forecast_unchanged_when_future_is_poisoned(self):
        # CHK-02 end to end for one target per poison value: identical forecast.
        y = synthetic()
        clean = ml.forecast("chat", 1, 10, "exact", days=("test",), model="lgbm", y=y)
        for poison in (np.nan, 1e12):
            i = 150
            decision = pd.Timestamp(clean["decision_time_utc"].iloc[i])
            bad = y.copy()
            bad[bad.index >= decision] = poison
            ml.clear()
            fitted = ml.fit("chat", 1, 10, "exact", "lgbm", y=bad)
            X, last = ml.features(bad, pd.DatetimeIndex([pd.Timestamp(clean["target_start_utc"].iloc[i])]), 10)
            got = fitted.predict(X)[0] + last[0]
            self.assertEqual(got, clean["point_tokens"].iloc[i])

    def test_fit_once_tune_then_test_equals_both(self):
        y = synthetic()
        both = ml.forecast("chat", 1, 10, "exact", model="lgbm", y=y)
        ml.clear()
        tune = ml.forecast("chat", 1, 10, "exact", days=("tune",), model="lgbm", y=y)
        n = len(ml._FITTED)
        test = ml.forecast("chat", 1, 10, "exact", days=("test",), model="lgbm", y=y)
        self.assertEqual(len(ml._FITTED), n)          # the second pass did not fit again
        pd.testing.assert_frame_equal(both, pd.concat([tune, test], ignore_index=True))

    def test_seeded_refit_is_identical(self):
        y = synthetic()
        with tempfile.TemporaryDirectory() as tmp:
            tw = twin_file(tmp, "lgbm", y)
            a = ml.forecast("chat", 1, 10, "q99", model="lgbm", y=y, twin_file=tw)
            ml.clear()
            b = ml.forecast("chat", 1, 10, "q99", model="lgbm", y=y, twin_file=tw)
        pd.testing.assert_frame_equal(a, b)

    def test_q99_fills_point_and_sits_above_it(self):
        y = synthetic()
        with tempfile.TemporaryDirectory() as tmp:
            out = ml.forecast("chat", 1, 10, "q99", model="lgbm", y=y, twin_file=twin_file(tmp, "lgbm", y))
        self.assertTrue(np.isfinite(out["point_tokens"]).all() and np.isfinite(out["q99_tokens"]).all())
        self.assertGreater((out["q99_tokens"] > out["point_tokens"]).mean(), 0.9)

    def test_q99_reads_twin_file_and_does_not_fit_twin(self):
        # D52 / R40: point_tokens are the twin's saved values; only the 99% model is fitted.
        y = synthetic()
        with tempfile.TemporaryDirectory() as tmp:
            tw = twin_file(tmp, "lgbm", y)
            saved = pd.read_csv(tw)
            saved["point_tokens"] = np.arange(len(saved), dtype=float)          # marker values
            saved.to_csv(tw, index=False)
            with patch.object(ml, "_fit_lgbm", wraps=ml._fit_lgbm) as fit_spy:
                out = ml.forecast("chat", 1, 10, "q99", days=("test",), model="lgbm", y=y, twin_file=tw)
                ml.FIT["lgbm_q99"]("chat", 1, 10, y=y)
        self.assertEqual([c.args[2] for c in fit_spy.call_args_list], ["q99"])  # one fit, the 99% goal only
        self.assertEqual(list(ml._FITTED), [("lgbm", "q99", "chat", 1, 10)])
        np.testing.assert_array_equal(out["point_tokens"], np.arange(288, 576, dtype=float))

    def test_q99_default_twin_path_and_missing_twin_fails(self):
        y = synthetic()
        from src import simulator
        with tempfile.TemporaryDirectory() as tmp:
            with patch.object(simulator, "ROOT", Path(tmp)):
                with self.assertRaisesRegex(FileNotFoundError, "run lgbm first"):
                    ml.VERSIONS["lgbm_q99"]("chat", 1, 10, days=("tune",), y=y)
                self.assertEqual(ml._FITTED, {})                                # nothing fitted before failing
                (Path(tmp) / "results/forecasts").mkdir(parents=True)
                twin_file(Path(tmp) / "results/forecasts", "lgbm", y)
                out = ml.VERSIONS["lgbm_q99"]("chat", 1, 10, days=("tune",), y=y)
        self.assertEqual(len(out), 288)

    def test_versions_registry(self):
        self.assertEqual(set(ml.VERSIONS), {"lgbm", "lgbm_q99", "nn", "nn_q99"})
        out = ml.VERSIONS["lgbm"]("chat", 1, 10, days=("tune",), y=synthetic())
        self.assertEqual(len(out), 288)


@unittest.skipUnless(HAS_TORCH, "torch not installed")
class NNTests(unittest.TestCase):
    def setUp(self):
        ml.clear()
        env = patch.dict(os.environ, {ml.ALLOW_CPU_ENV: "1"})      # R56: the debug path, as the runner sets it
        env.start()
        self.addCleanup(env.stop)

    def test_seeded_cpu_refit_is_identical_and_q99_above_point(self):
        y = synthetic()
        with tempfile.TemporaryDirectory() as tmp:
            tw = twin_file(tmp, "nn", y, device="cpu")
            a = ml.forecast("chat", 1, 10, "q99", days=("tune",), model="nn", device="cpu", y=y, twin_file=tw)
            self.assertEqual(list(ml._FITTED), [("nn", "q99", "chat", 1, 10)])   # R40: twin not refitted
            ml.clear()
            b = ml.forecast("chat", 1, 10, "q99", days=("tune",), model="nn", device="cpu", y=y, twin_file=tw)
        pd.testing.assert_frame_equal(a, b)
        self.assertTrue(np.isfinite(a[["point_tokens", "q99_tokens"]].to_numpy()).all())
        self.assertGreater((a["q99_tokens"] > a["point_tokens"]).mean(), 0.9)

    def test_scaling_constants_come_from_training_rows(self):
        y = synthetic()
        ml.fit("chat", 1, 10, "exact", "nn", device="cpu", y=y)
        net = ml._FITTED[("nn", "exact", "chat", 1, 10)]
        X, t = ml.training_rows("chat", 1, 10, y)
        np.testing.assert_allclose(net.mu, X.mean(axis=0))
        self.assertAlmostEqual(net.t_sd, float(t.std()))

    def test_deterministic_setting_is_restored_after_fit_and_predict(self):
        import torch
        self.assertEqual(os.environ.get("CUBLAS_WORKSPACE_CONFIG"), ":4096:8")       # R30 (setdefault)
        before = torch.are_deterministic_algorithms_enabled()
        try:
            torch.use_deterministic_algorithms(False)
            ml.forecast("chat", 1, 10, "exact", days=("tune",), model="nn", device="cpu", y=synthetic())
            self.assertFalse(torch.are_deterministic_algorithms_enabled())          # R29
        finally:
            torch.use_deterministic_algorithms(before)


@unittest.skipUnless(HAS_TORCH, "torch not installed")
class GpuDeviceGuardTests(unittest.TestCase):
    """R56 (D52): GPU versions never fall back to the CPU silently."""

    def setUp(self):
        ml.clear()
        env = patch.dict(os.environ)
        env.start()
        self.addCleanup(env.stop)
        os.environ.pop(ml.ALLOW_CPU_ENV, None)

    def test_nn_refuses_cpu_without_debug_switch(self):
        import torch
        devices = ["cpu"] + ([] if torch.cuda.is_available() else [None])   # None: the old silent fallback
        for device in devices:
            with self.assertRaisesRegex(RuntimeError, "must run on a CUDA GPU"):
                ml.fit("chat", 1, 10, "exact", "nn", device=device, y=synthetic())
        self.assertEqual(ml._FITTED, {})
        os.environ[ml.ALLOW_CPU_ENV] = "1"
        self.assertEqual(ml.gpu_device("cpu", "nn"), "cpu")

    def test_chronos_refuses_cpu_without_debug_switch(self):
        from src.models import chronos
        with self.assertRaisesRegex(RuntimeError, "must run on a CUDA GPU"):
            chronos.load("cpu")
        self.assertEqual(chronos._PIPE, {})

    def test_one_switch_name_for_runner_and_modules(self):
        from src import runner
        from src.models import chronos
        self.assertEqual({runner.ALLOW_CPU_ENV, ml.ALLOW_CPU_ENV, chronos.ALLOW_CPU_ENV},
                         {"CF_ALLOW_CPU_FOR_GPU_VERSIONS"})


if __name__ == "__main__":
    unittest.main()
