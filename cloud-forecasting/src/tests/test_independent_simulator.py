"""What this file is for: verifier-authored three-interval arithmetic, no real trace.

At capacity=1 token/s, one server handles 300 tokens/interval and 60/minute.
Forecasts [300,600,0] provision [1,2,0] servers. Demands total [300,61,1].
Only the last interval's first minute is short. Whole spare servers [0,1,0]
give 1/12 server-hour and, at synthetic idle=2 kW, 1/6 kWh. WAPE=540/362.
With zero allowed short minutes and grid spacing=3 (grid anchored at 0;
U=5*61=305 only bounds the search), c=0 fails and c=3
passes; c=3 is the first feasible grid point. With one allowed short minute,
c=-300 fails (six short minutes), c=-297 passes (one short minute).
"""
import importlib.util
from pathlib import Path
import unittest

import numpy as np

spec = importlib.util.spec_from_file_location("independent_simulator", Path(__file__).resolve().parents[1] / "simulator.py")
sim = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sim)


class IndependentArithmetic(unittest.TestCase):
    forecasts = [300, 600, 0]
    minutes = [[60, 60, 60, 60, 60], [61, 0, 0, 0, 0], [1, 0, 0, 0, 0]]

    def test_three_intervals_by_hand(self):
        got = sim.interval_metrics(self.forecasts, self.minutes, 0, 1, 2)
        np.testing.assert_array_equal(got["servers_on"], [1, 2, 0])
        np.testing.assert_array_equal(got["spare_servers"], [0, 1, 0])
        self.assertEqual(got["short_minutes"], 1)
        self.assertAlmostEqual(got["short_minute_pct"], 1 / 15)
        self.assertAlmostEqual(got["spare_server_hours"], 1 / 12)
        self.assertAlmostEqual(got["idle_kwh"], 1 / 6)
        self.assertAlmostEqual(got["forecast_wape"], 540 / 362)

    def test_grid_first_feasible_point_by_hand(self):
        self.assertEqual(sim.search_margin(self.forecasts, self.minutes, 1, 0), 3)
        self.assertEqual(sim.search_margin(self.forecasts, self.minutes, 1, 0.1), -297)
        tuned = sim.interval_metrics(self.forecasts, self.minutes, 3, 1, 2)
        self.assertEqual(tuned["short_minutes"], 0)
        self.assertAlmostEqual(tuned["spare_server_hours"], 0.25)
        self.assertAlmostEqual(tuned["idle_kwh"], 0.5)


if __name__ == "__main__":
    unittest.main()
