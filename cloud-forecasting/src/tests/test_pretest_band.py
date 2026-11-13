"""What this file is for: synthetic checks of the R44 pre-test reliability check (src/trials/pretest_band.py). Owner: David.
New (12 Nov, relay leg 7): copy-yesterday shift, the 15-May time guard, the tuned margin, the 14 May numbers
and shift signs, the units field, and the refusals (test day in window, existing output, dirty tree). No real data is read: ROOT points at a temporary folder.
New (13 Nov, relay leg 10): the test-day guard case now includes test days 9-12 May, where only the 12 May edge
clashes, so dropping that edge of the guard fails the test (R75).
"""
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import numpy as np
import pandas as pd
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from src import common
from src import simulator as sim
from src.models import stat
from src.trials import pretest_band as pb

CUTOFF = pd.Timestamp("2024-05-15", tz="UTC")


class PretestBandTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.patches = [patch.object(sim, "ROOT", self.root), patch.object(common, "ROOT", str(self.root)),
                        patch.object(sim, "code_commit", return_value="a" * 40)]
        for p in self.patches:
            p.start()
        (self.root / "data/processed").mkdir(parents=True)
        (self.root / "data/processed/manifest.json").write_text(
            json.dumps({"demand_measure": "input", "w": None}), encoding="utf-8")
        params = {"demand_measure": "input", "shortage_target": 0.01,
                  "capacity_tps_input": {"value": 1, "status": "placeholder"},
                  "idle_kw": {"value": 2, "status": "placeholder"}}
        (self.root / "params.yaml").write_text(yaml.safe_dump(params), encoding="utf-8")
        self.write_folds("2024-05-15")
        # 12-18 May, 1-min demand 40..199 tokens (capacity 1 token/s = 60 per server-minute).
        index = pd.date_range("2024-05-12", periods=7 * 1440, freq="min", tz="UTC")
        self.minute = pd.Series(np.random.default_rng(7).integers(40, 200, len(index)), index=index)
        self.write_demand(self.minute)

    def tearDown(self):
        for p in reversed(self.patches):
            p.stop()
        self.tmp.cleanup()

    def write_folds(self, first_test_day):
        start = pd.Timestamp(first_test_day)
        rows = [dict(series="chat", fold=k + 1, train_start="2024-05-12",
                     train_end=(start - pd.Timedelta(days=2 - k)).date().isoformat(),
                     tune_day=(start + pd.Timedelta(days=k - 1)).date().isoformat(),
                     test_day=(start + pd.Timedelta(days=k)).date().isoformat()) for k in range(4)]
        pd.DataFrame(rows).to_csv(self.root / "data/processed/folds.csv", index=False)

    def write_demand(self, minute, poison=None):
        five = minute.groupby(minute.index.floor("5min")).sum()
        for res, s in ((1, minute), (5, five)):
            values = s.astype("float64")
            if poison is not None:
                values[values.index >= CUTOFF] = poison
            df = pd.DataFrame({"interval_start_utc": s.index.strftime("%Y-%m-%dT%H:%M:%SZ"),
                               "requests": 1, "input_tokens": values, "output_tokens": 0,
                               "demand_tokens": values})
            df.to_csv(self.root / f"data/processed/chat_{res}min.csv", index=False)

    def out(self):
        return self.root / pb.OUT

    def run_quiet(self):
        with patch("builtins.print"):
            return pb.run()

    def five_min(self):
        return self.minute.groupby(self.minute.index.floor("5min")).sum().astype("float64")

    def test_a_forecast_is_previous_day_and_matches_stat(self):
        y = self.five_min()
        for day in (pb.TUNE_DAY, pb.MEASURE_DAY):
            src = pd.date_range(day - pd.Timedelta(days=1), day, freq="5min", inclusive="left")
            np.testing.assert_array_equal(pb.copy_yesterday(y, day), y.loc[src].to_numpy())
        # 14 May is chat fold 1's tune day when the first test day is 15 May.
        ref = stat.forecast_naive_yday("chat", 1, 10, days=("tune",), y=y)
        self.assertEqual(ref["target_start_utc"].iloc[0], "2024-05-14T00:00:00Z")
        np.testing.assert_array_equal(pb.copy_yesterday(y, pb.MEASURE_DAY), ref["point_tokens"].to_numpy())

    def test_b_rows_from_15_may_change_nothing_and_are_not_read(self):
        clean = self.run_quiet()
        loaded = []
        real = sim._demand

        def spy(*args):
            df = real(*args)
            loaded.append(df.index.max())
            return df

        for poison in (1e15, np.nan):
            self.out().unlink()
            self.write_demand(self.minute, poison)
            loaded.clear()
            with patch.object(sim, "_demand", spy):
                poisoned = self.run_quiet()
            for result in (clean, poisoned):
                result.pop("run_timestamp_utc", None)
            self.assertEqual(poisoned, clean)
            self.assertEqual(len(loaded), 2)
            self.assertTrue(all(t < CUTOFF for t in loaded))
            self.assertEqual(max(loaded), CUTOFF - pd.Timedelta(minutes=1))

    def test_c_margin_is_smallest_grid_value_within_budget(self):
        result = self.run_quiet()
        y = self.five_min()
        day = pb.TUNE_DAY
        m = self.minute[(self.minute.index >= day) & (self.minute.index < day + pd.Timedelta(days=1))]
        m = m.to_numpy().reshape(288, 5)
        f = y.loc[pd.date_range(day - pd.Timedelta(days=1), day, freq="5min", inclusive="left")].to_numpy()
        c = sim.search_margin(f, m, 1, 0.01)
        self.assertEqual(result["margin"], c)
        self.assertLessEqual(sim.interval_metrics(f, m, c, 1)["short_minutes"], 14)
        self.assertGreater(sim.interval_metrics(f, m, c - 3, 1)["short_minutes"], 14)   # step = 0.01 * 1 * 300
        self.assertLessEqual(result["tune_13may"]["short_minutes"], 14)
        self.assertEqual(result["allowed_short_minutes"], 14)
        self.assertEqual(result["measure_14may"]["minutes"], 1440)
        self.assertEqual(result["shift_vs_target"], result["measure_14may"]["short_minute_pct"] - 0.01)
        self.assertNotIn("band", json.dumps(result).replace("No band is proposed", ""))
        self.assertEqual(json.loads(self.out().read_text(encoding="utf-8"))["margin"], c)
        self.assertEqual(result["units"], "fractions of 1440 minutes (0.01 = 1%)")

    def test_c2_measure_day_numbers_and_shift_signs(self):
        # 14 May demand raised by 30%, so 14 May (forecast from 13 May) is clearly short more often than 13 May:
        # swapping the measured day to 13 May or flipping a shift's sign changes the result.
        bump = (self.minute.index >= pb.MEASURE_DAY) & (self.minute.index < CUTOFF)
        self.minute = self.minute.where(~bump, (self.minute * 13) // 10)
        self.write_demand(self.minute)
        result = self.run_quiet()
        y = self.five_min()
        one = pd.Timedelta(days=1)

        def day_inputs(day):
            m = self.minute[(self.minute.index >= day) & (self.minute.index < day + one)].to_numpy().reshape(288, 5)
            f = y.loc[pd.date_range(day - one, day, freq="5min", inclusive="left")].to_numpy()
            return f, m

        f13, m13 = day_inputs(pb.TUNE_DAY)
        f14, m14 = day_inputs(pb.MEASURE_DAY)            # copy-yesterday for 14 May = 13 May's demand
        np.testing.assert_array_equal(f14, y.loc[(y.index >= pb.TUNE_DAY) & (y.index < pb.MEASURE_DAY)].to_numpy())
        c = sim.search_margin(f13, m13, 1, 0.01)
        r13 = sim.interval_metrics(f13, m13, c, 1, 2)
        r14 = sim.interval_metrics(f14, m14, c, 1, 2)
        for key in ("short_minutes", "short_minute_pct", "spare_server_hours"):
            self.assertEqual(result["measure_14may"][key], r14[key], key)
            self.assertEqual(result["tune_13may"][key], r13[key], key)
            self.assertNotEqual(r14[key], r13[key], key)   # a swapped day would fail the line above
        pct13, pct14 = r13["short_minute_pct"], r14["short_minute_pct"]
        self.assertGreater(pct14, pct13)
        self.assertGreater(pct14, 0.01)
        self.assertEqual(result["shift_vs_tune_day"], pct14 - pct13)
        self.assertGreater(result["shift_vs_tune_day"], 0)
        self.assertEqual(result["shift_vs_target"], pct14 - 0.01)
        self.assertGreater(result["shift_vs_target"], 0)
        self.assertEqual(result["measure_14may"]["day"], "2024-05-14")

    def test_d_refuses_when_window_day_is_a_test_day(self):
        for first in ("2024-05-14", "2024-05-13", "2024-05-12", "2024-05-09"):   # R75: 9 May -> only 12 May clashes
            self.write_folds(first)
            with self.assertRaisesRegex(ValueError, "inside the pre-test window"):
                self.run_quiet()
            self.assertFalse(self.out().exists())

    def test_e_refuses_to_overwrite(self):
        self.out().parent.mkdir(parents=True)
        self.out().write_text("earlier\n", encoding="utf-8")
        with self.assertRaises(FileExistsError):
            self.run_quiet()
        self.assertEqual(self.out().read_text(encoding="utf-8"), "earlier\n")

    def test_f_dirty_tree_refuses_before_reading(self):
        # code_commit's own dirty-tree detection is tested in test_simulator.CleanTreeTests;
        # here: a refusal from it stops the check before params or demand are read.
        with patch.object(sim, "code_commit", side_effect=RuntimeError("Uncommitted changes")), \
                patch.object(sim, "_params") as params, patch.object(sim, "_demand") as demand:
            with self.assertRaisesRegex(RuntimeError, "Uncommitted"):
                self.run_quiet()
            params.assert_not_called()
            demand.assert_not_called()
        self.assertFalse(self.out().exists())

    def test_main_exits_with_error(self):
        self.write_folds("2024-05-14")
        with self.assertRaises(SystemExit) as ctx:
            pb.main()
        self.assertIn("refused", str(ctx.exception.code))


if __name__ == "__main__":
    unittest.main()
