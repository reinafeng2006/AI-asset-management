"""What this file is for: made-up-data checks of src/shift.py (demand-shift exploration, D111): the hour sets
(cleanest destination, dirtiest or busiest charged, no overlap, ties by lower hour), the wait rule on the 24-hour loop,
that moving keeps total demand and only takes from charged hours, that share 0 changes nothing, that unreachable
sources are not moved, and the forecast adjustment. New (11 Dec 2026). No real data."""
import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from src import shift  # noqa: E402


def day(n_per_hour=12):
    hours = np.repeat(np.arange(24), n_per_hour)
    minutes = np.tile(np.arange(1, 6, dtype=float), (len(hours), 1)) * (1 + hours[:, None])
    return minutes, hours


class HourSets(unittest.TestCase):
    def test_p2_and_destination(self):
        ci = np.arange(24, dtype=float)                       # hour 23 dirtiest, hour 0 cleanest
        charged, dest = shift.hour_sets(ci, np.zeros(24), "P2")
        self.assertEqual(dest, [0, 1, 2, 3, 4, 5])
        self.assertEqual(charged, [18, 19, 20, 21, 22, 23])

    def test_p1_true_busiest(self):
        ci = np.arange(24, dtype=float)
        busy = np.zeros(24); busy[[0, 1, 10, 11, 12, 13]] = 100        # hours 0, 1 busy and clean
        charged, dest = shift.hour_sets(ci, busy, "P1")
        self.assertEqual(charged, [0, 1, 10, 11, 12, 13])
        self.assertEqual(dest, [2, 3, 4, 5])                          # clean minus charged

    def test_p3_busy_times_dirty(self):
        ci = np.arange(24, dtype=float) + 1
        busy = np.ones(24); busy[10] = 100                            # one very busy mid-intensity hour
        charged, dest = shift.hour_sets(ci, busy, "P3")
        self.assertIn(10, charged)
        self.assertEqual(charged, [10, 19, 20, 21, 22, 23])
        self.assertEqual(dest, [0, 1, 2, 3, 4, 5])

    def test_ties_lower_hour(self):
        charged, dest = shift.hour_sets(np.ones(24), np.zeros(24), "P2")
        self.assertEqual(dest, [0, 1, 2, 3, 4, 5])
        self.assertEqual(charged, [6, 7, 8, 9, 10, 11])


class Plan(unittest.TestCase):
    def test_forward_only_with_wrap(self):
        plan = shift.plan_moves([22], [2, 3, 20], max_wait=12)
        self.assertEqual(plan[22], [2, 3])                    # 20 is 22 hours ahead, over the limit
        self.assertEqual(shift.plan_moves([22], [2, 3, 20], 24)[22], [2, 3, 20])

    def test_unreachable(self):
        self.assertEqual(shift.plan_moves([10], [0, 1], 6)[10], [])


class Move(unittest.TestCase):
    def test_conserves_and_targets(self):
        m, h = day()
        plan = {20: [2, 3], 21: [2]}
        new, moved, added, removed, flows = shift.shift_minutes(m, h, plan, 0.2)
        self.assertAlmostEqual(new.sum(), m.sum())
        changed = np.unique(h[np.abs(new - m).sum(axis=1) > 0])
        self.assertEqual(sorted(changed), [2, 3, 20, 21])
        self.assertAlmostEqual(moved[20], 0.2 * m[h == 20].sum())
        self.assertAlmostEqual(sum(flows.values()), moved[20] + moved[21])
        self.assertAlmostEqual(added.sum(), removed.sum())
        np.testing.assert_allclose(new[h == 20], 0.8 * m[h == 20])

    def test_share_zero_identity(self):
        m, h = day()
        new, moved, added, removed, flows = shift.shift_minutes(m, h, {20: [2]}, 0.0)
        np.testing.assert_array_equal(new, m)
        self.assertFalse(added.any() or removed.any() or flows)

    def test_unreachable_not_moved(self):
        m, h = day()
        new, moved, *_ = shift.shift_minutes(m, h, {10: []}, 0.2)
        np.testing.assert_array_equal(new, m)
        self.assertEqual(moved[10], 0.0)

    def test_forecast(self):
        m, h = day()
        f = m.sum(axis=1)
        plan = {20: [2], 21: []}
        new, moved, added, removed, flows = shift.shift_minutes(m, h, plan, 0.1)
        nf = shift.shift_forecast(f, h, plan, 0.1, added)
        np.testing.assert_allclose(nf[h == 20], 0.9 * f[h == 20])
        np.testing.assert_allclose(nf[h == 21], f[h == 21])           # unreachable: forecast unchanged
        np.testing.assert_allclose(nf[h == 2], f[h == 2] + added[h == 2])
        np.testing.assert_allclose(nf.sum(), f.sum())                 # perfect forecast stays perfect in total

    def test_scenarios(self):
        sc = shift.scenarios()
        self.assertEqual(len(sc), 1 + 3 * 2 * 2 * 2)
        self.assertEqual(len({shift.scenario_id(s) for s in sc}), len(sc))


class Summary(unittest.TestCase):
    """Verifier issue A (11 Dec): a day where the scenario is not ok must leave the baseline means and the
    percentage denominators as well as the change."""

    def test_not_ok_day_excluded_everywhere(self):
        import pandas as pd
        from src import shift_analysis
        g = pd.DataFrame({"status": ["ok", "not observed / ok"],
                          "idle_kwh_base": [10.0, 1000.0], "d_idle_kwh": [-1.0, None],
                          "kg_co2_base": [4.0, 400.0], "d_kg_co2": [-2.0, None]})
        r = shift_analysis.summarise(g)
        self.assertEqual(r["days"], 1)
        self.assertEqual(r["days_total"], 2)
        self.assertEqual(r["mean_idle_kwh_base"], 10.0)
        self.assertAlmostEqual(r["pct_d_idle_kwh"], -10.0)
        self.assertAlmostEqual(r["pct_d_kg_co2"], -50.0)
        self.assertFalse(r["same_sign_all_days"])

    def test_all_ok_same_sign(self):
        import pandas as pd
        from src import shift_analysis
        g = pd.DataFrame({"status": ["ok", "ok"], "idle_kwh_base": [10.0, 30.0], "d_idle_kwh": [-1.0, -3.0],
                          "kg_co2_base": [4.0, 6.0], "d_kg_co2": [-1.0, -1.5]})
        r = shift_analysis.summarise(g)
        self.assertAlmostEqual(r["pct_d_idle_kwh"], -10.0)
        self.assertAlmostEqual(r["mean_d_kg_co2"], -1.25)
        self.assertTrue(r["same_sign_all_days"])


if __name__ == "__main__":
    unittest.main()
