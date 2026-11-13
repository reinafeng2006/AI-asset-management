"""What this file is for: checks of Steven's statistical forecasters (src/models/stat.py). New (12 Nov, R43
part 1): `naive_yday` returns the interfaces §4 columns, equals the value one day earlier, never uses data at or
after the decision time (poison-future test), and runs the tune and test days separately or together with the
same result. Uses a made-up series on the chat fold calendar; no Azure data.
New (12 Nov, relay leg 6, R67): the poison-future test poisons from each of several sampled rows' own decision
time onward and checks that row; a NaN value one day before a target raises ValueError."""
import sys
import unittest
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from src.models import stat  # noqa: E402
from src.common import fold_days, target_intervals  # noqa: E402

COLUMNS = ["decision_time_utc", "target_start_utc", "horizon_steps", "point_tokens", "q99_tokens"]


def synthetic():
    idx = pd.date_range("2024-05-12", "2024-05-19", freq="5min", tz="UTC", inclusive="left")
    return pd.Series(np.arange(len(idx), dtype=float) * 7.0 + 1e5, index=idx, name="demand_tokens")


class NaiveYday(unittest.TestCase):
    def setUp(self):
        self.y = synthetic()

    def test_columns_and_values(self):
        out = stat.VERSIONS["naive_yday"]("chat", 1, 10, y=self.y)
        self.assertEqual(list(out.columns), COLUMNS)
        self.assertEqual(len(out), 2 * 288)
        self.assertTrue((out["horizon_steps"] == 3).all())
        self.assertTrue(out["q99_tokens"].isna().all())
        t = pd.to_datetime(out["target_start_utc"], utc=True)
        np.testing.assert_array_equal(out["point_tokens"].to_numpy(), self.y.reindex(t - pd.Timedelta(days=1)).to_numpy())
        d = pd.to_datetime(out["decision_time_utc"], utc=True)
        self.assertTrue(((t - d) == pd.Timedelta(minutes=10)).all())

    def test_no_look_ahead(self):
        """For each sampled row, values at or after that row's decision time are replaced with garbage;
        that row's forecast must not change."""
        base = stat.VERSIONS["naive_yday"]("chat", 1, 10, y=self.y)
        n = len(base)
        sample = sorted({0, 1, 2, 143, 287, 288, 289, 431, n - 2, n - 1})
        for i in sample:
            with self.subTest(row=i):
                decision = pd.Timestamp(base["decision_time_utc"].iloc[i])
                poisoned = self.y.copy()
                poisoned[poisoned.index >= decision] = -1e12
                out = stat.VERSIONS["naive_yday"]("chat", 1, 10, y=poisoned)
                self.assertEqual(out["target_start_utc"].iloc[i], base["target_start_utc"].iloc[i])
                self.assertEqual(out["point_tokens"].iloc[i], base["point_tokens"].iloc[i])
        # the check has teeth: poisoning from the start of yesterday's interval onward changes the row
        i = sample[-1]
        target = pd.Timestamp(base["target_start_utc"].iloc[i])
        poisoned = self.y.copy()
        poisoned[poisoned.index >= target - pd.Timedelta(days=1)] = -1e12
        out = stat.VERSIONS["naive_yday"]("chat", 1, 10, y=poisoned)
        self.assertNotEqual(out["point_tokens"].iloc[i], base["point_tokens"].iloc[i])

    def test_days_split_matches_joint(self):
        joint = stat.VERSIONS["naive_yday"]("chat", 2, 10, y=self.y)
        parts = pd.concat([stat.VERSIONS["naive_yday"]("chat", 2, 10, days=(d,), y=self.y) for d in ("tune", "test")],
                          ignore_index=True)
        pd.testing.assert_frame_equal(joint, parts)

    def test_runner_kwargs_ignored_and_no_fit(self):
        out = stat.VERSIONS["naive_yday"]("chat", 1, 10, days=("test",), y=self.y, device="cpu")
        self.assertEqual(len(out), 288)
        self.assertNotIn("naive_yday", stat.FIT)

    def test_missing_yesterday_fails(self):
        f = fold_days("chat", 1)
        gap = self.y.drop(self.y.index[(self.y.index >= f["train_end"]) & (self.y.index < f["tune_day"])])
        with self.assertRaises(ValueError):
            stat.VERSIONS["naive_yday"]("chat", 1, 10, days=("tune",), y=gap)

    def test_nan_yesterday_fails(self):
        target = target_intervals("chat", 1, ("tune",))[5]
        holed = self.y.copy()
        holed[target - pd.Timedelta(days=1)] = np.nan
        with self.assertRaisesRegex(ValueError, "not a finite number"):
            stat.VERSIONS["naive_yday"]("chat", 1, 10, days=("tune",), y=holed)

    def test_days_only_tune_or_test(self):
        for bad in (("train",), ("tune", "train"), "test"):
            with self.subTest(days=bad), self.assertRaisesRegex(ValueError, "days must be"):
                stat.VERSIONS["naive_yday"]("chat", 1, 10, days=bad, y=self.y)

    def test_ets_arima_not_registered_yet(self):
        self.assertNotIn("ets", stat.VERSIONS)
        self.assertNotIn("arima", stat.VERSIONS)


if __name__ == "__main__":
    unittest.main()
