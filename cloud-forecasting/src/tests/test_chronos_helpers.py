"""What this file is for: tests of Reina's forecast-timing helpers and the Chronos-2 trial's safety checks,
without downloading the model. Owner: Reina (new file in David's test folder). New (10 Nov): first version."""
import sys
import unittest
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from src import common
from src.models.chronos import build_contexts, pick_horizon
from src.trials.chronos2_trial import check_days, trapezoid_kwh


class TimingTest(unittest.TestCase):
    def test_horizon_steps(self):
        self.assertEqual([common.horizon_steps(x) for x in (5, 10, 15)], [2, 3, 4])
        self.assertEqual(common.horizon_steps(10, step_min=10), 2)
        with self.assertRaises(ValueError):
            common.horizon_steps(7)

    def test_target_days_named_not_assumed_consecutive(self):
        t = common.target_intervals("chat", 1, days=("tune",))
        self.assertEqual(len(t), 288)
        self.assertEqual(t[0], pd.Timestamp("2024-05-14", tz="UTC"))

    def test_context_ends_right_before_decision(self):
        items = build_contexts("chat", 1, 10, days=("tune",))
        y = common.load_demand("chat")
        decision, target, ctx = items[0]
        self.assertEqual(target - decision, pd.Timedelta(minutes=10))
        self.assertEqual(len(ctx), int((decision - pd.Timestamp("2024-05-12", tz="UTC")) / pd.Timedelta(minutes=5)))
        self.assertEqual(float(ctx[-1]), float(y[decision - pd.Timedelta(minutes=5)]))

    def test_output_shape_is_checked(self):
        q = np.zeros((1, 3, 2)); q[0, 2] = [7.0, 9.0]
        self.assertEqual(list(pick_horizon(q, 3, 2)), [7.0, 9.0])
        with self.assertRaises(ValueError):
            pick_horizon(np.zeros((3, 2)), 3, 2)


class TrialGuardTest(unittest.TestCase):
    def test_only_fold1_tune_day_allowed_for_chat(self):
        check_days("chat", 1, ("tune",))                   # 14 May: no fold's test day
        for fold in (2, 3, 4):
            with self.assertRaises(SystemExit):
                check_days("chat", fold, ("tune",))         # 15-17 May are test days of earlier folds
        with self.assertRaises(SystemExit):
            check_days("chat", 1, ("test",))

    def test_trapezoid(self):
        self.assertAlmostEqual(trapezoid_kwh([(0, 100.0), (36, 100.0)]), 0.001)


if __name__ == "__main__":
    unittest.main()
