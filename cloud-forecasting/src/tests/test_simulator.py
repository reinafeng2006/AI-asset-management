"""What this file is for: hand-checkable synthetic checks of David's simulator.
New (12 Nov, relay leg 6): a weighted manifest built for another w is refused (R69).
New (13 Nov, relay leg 9): shortage_target reaches the margin search and runs.csv (D67, R85); the four per-block
rows in results/runs_blocks.csv sum to the daily totals and are append-only (D65 item 1, R80).
New (13 Nov, relay leg 10): a block write that fails before writing leaves neither a runs.csv row nor block rows
behind (R97); if the lock is held during that undo, the error says the row was not rolled back (R101).

No Azure/BurstGPT/ServeGen data or model runs are used by this test module.
"""
import csv
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import numpy as np
import pandas as pd
import yaml

# unittest discovery works from either repository root or cloud-forecasting/.
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from src import simulator as sim


class AccountingTests(unittest.TestCase):
    def test_three_intervals_by_hand(self):
        # Capacity=1 token/s -> 300/interval and 60/minute/server.
        # Servers=[1,2,0]; actual=[300,300,1] needs [1,1,1].
        # First interval has one 61-token minute; third has one positive minute.
        # Spare=[0,1,0] => 1/12 server-hour => 1/6 kWh at 2 kW.
        result = sim.interval_metrics([300, 301, -10],
                                      [[61, 59, 60, 60, 60], [60]*5, [1, 0, 0, 0, 0]],
                                      0, 1, 2)
        np.testing.assert_array_equal(result["servers_on"], [1, 2, 0])
        np.testing.assert_array_equal(result["spare_servers"], [0, 1, 0])
        self.assertEqual(result["short_minutes"], 2)
        self.assertEqual(result["short_minute_pct"], 2/15)
        self.assertEqual(result["spare_server_hours"], 1/12)
        self.assertEqual(result["idle_kwh"], 1/6)

    def test_fractional_spare_is_not_rounded_up(self):
        # Review R46 (D52, D-M10). Capacity 1 -> 300 tokens per server-interval.
        # Plan 450 -> 2 servers; actual 150 = 0.5 server. Whole spare = 2 - ceil(0.5) = 1
        # server -> 1/12 h; fractional = 2 - 0.5 = 1.5 servers -> 1.5/12 = 0.125 h.
        # Second interval: 0 servers, actual 300 -> 0 - 1 floored at 0.
        r = sim.interval_metrics([450, -10], [[30]*5, [60]*5], 0, 1)
        self.assertEqual(r["spare_server_hours"], 1/12)
        self.assertEqual(r["fractional_spare_server_hours"], 0.125)

    def test_equality_is_not_short_and_negative_plan_is_zero(self):
        r = sim.interval_metrics([300, -100], [[60]*5, [0]*5], 0, 1)
        self.assertEqual(r["short_minutes"], 0)
        np.testing.assert_array_equal(r["servers_on"], [1, 0])

    def test_all_zero_wape_is_missing(self):
        self.assertIsNone(sim.interval_metrics([0], [[0]*5], 0, 1)["forecast_wape"])
        self.assertEqual(sim.search_margin([0], [[0]*5], 1), 0)

    def test_smallest_grid_value_and_negative_margin(self):
        # U=300, step=3. forecast=600 needs >0 plan: -300 is allowed
        # and yields one server. forecast=0 needs margin>0: first grid is 3.
        self.assertEqual(sim.search_margin([600], [[60]*5], 1), -300)
        self.assertEqual(sim.search_margin([0], [[60]*5], 1), 3)
        # A 61-token peak needs 2 servers; margin=0 leaves one, 3 supplies two.
        self.assertEqual(sim.search_margin([300], [[61, 59, 60, 60, 60]], 1), 3)

    def test_shortage_budget_is_floor_not_round(self):
        # 100 minutes: one short minute is allowed. 95 minutes: none allowed.
        minutes = np.full((20, 5), 60)
        minutes[0, 0], minutes[0, 1] = 61, 59
        self.assertEqual(sim.search_margin(np.full(20, 300), minutes, 1), -297)
        self.assertEqual(sim.search_margin(np.full(19, 300), minutes[:19], 1), 3)

    def test_upper_bound_always_feasible(self):
        # Very negative forecast: U = 5*60 + 1000 = 1300. One server is needed,
        # so planned > 0, i.e. c > 1000; first grid value (step 3) is 1002.
        self.assertEqual(sim.search_margin([-1000], [[60]*5], 1), 1002)
        # Burst in one minute: the old U (max 5-min total = 300) gave 2 servers,
        # 120 tokens/minute < 300, and stopped as "infeasible". Five servers are
        # needed, so planned > 1200, i.e. c > 900; first grid value is 903.
        self.assertEqual(sim.search_margin([300], [[300, 0, 0, 0, 0]], 1), 903)

    def test_grid_is_anchored_at_zero(self):
        # Result is a multiple of the step whatever U is.
        c = sim.search_margin([300], [[61, 59, 60, 60, 60]], 1)
        self.assertEqual(c, 3)
        self.assertEqual(c % 3, 0)

    def test_shapes_and_nonfinite_are_rejected(self):
        for args in [([float("nan")], [[0]*5], 0, 1),
                     ([0], [[-1]*5], 0, 1), ([0], [[0]*4], 0, 1),
                     ([0], [[0]*5], 0, 0), ([0], [[0]*5], float("inf"), 1)]:
            with self.assertRaises(ValueError):
                sim.interval_metrics(*args)

    def test_hour_shape_uses_previous_training_day(self):
        index = pd.date_range("2024-05-12", periods=576, freq="5min", tz="UTC")
        demand = np.r_[np.full(288, 300), 300 + index[288:].hour.to_numpy()]
        shape = sim.hour_of_day_shape(pd.Series(demand, index=index))
        self.assertEqual(shape, list(range(24)))


class FileInterfaceTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.root_patch = patch.object(sim, "ROOT", self.root)
        self.root_patch.start()
        self.commit_patch = patch.object(sim, "code_commit", return_value="a"*40)
        self.commit_patch.start()
        (self.root / "data/processed").mkdir(parents=True)
        (self.root / "results/forecasts").mkdir(parents=True)
        (self.root / "data/processed/manifest.json").write_text(json.dumps({"demand_measure": "input", "w": None}), encoding="utf-8")
        self.params = {"demand_measure": "input", "shortage_target": 0.01,
                       "capacity_tps_input": {"value": 1, "status": "placeholder"},
                       "capacity_tps_output": {"value": 2, "status": "placeholder"},
                       "idle_kw": {"value": 2, "status": "placeholder"}}
        self.write_params()
        pd.DataFrame([dict(series="chat", fold=1, train_start="2024-05-12", train_end="2024-05-13",
                           tune_day="2024-05-14", test_day="2024-05-15")]).to_csv(self.root / "data/processed/folds.csv", index=False)
        for resolution, periods in [(1, 5760), (5, 1152)]:
            index = pd.date_range("2024-05-12", periods=periods, freq=f"{resolution}min", tz="UTC")
            pd.DataFrame({"interval_start_utc": index.strftime("%Y-%m-%dT%H:%M:%SZ"),
                          "requests": resolution, "input_tokens": 60*resolution,
                          "output_tokens": 120*resolution, "demand_tokens": 60*resolution}).to_csv(
                              self.root / f"data/processed/chat_{resolution}min.csv", index=False)
        targets = pd.date_range("2024-05-14", periods=576, freq="5min", tz="UTC")
        self.forecast = pd.DataFrame({"decision_time_utc": (targets-pd.Timedelta(minutes=10)).strftime("%Y-%m-%dT%H:%M:%SZ"),
                                     "target_start_utc": targets.strftime("%Y-%m-%dT%H:%M:%SZ"), "horizon_steps": 3,
                                     "point_tokens": 300.0, "q99_tokens": 600.0})
        self.write_forecasts()

    def tearDown(self):
        self.commit_patch.stop()
        self.root_patch.stop()
        self.tmp.cleanup()

    def write_params(self):
        (self.root / "params.yaml").write_text(yaml.safe_dump(self.params), encoding="utf-8")

    def write_forecasts(self):
        for version in ("naive_yday", "lgbm_q99"):
            self.forecast.to_csv(self.root / f"results/forecasts/{version}_chat_fold1_lead10.csv", index=False)

    def test_public_tune_three_modes_and_test_day_is_unused(self):
        self.assertEqual(sim.tune_margin("chat", 1, "naive_yday", 10, "constant"), -297)
        self.assertEqual(sim.tune_margin("chat", 1, "lgbm_q99", 10, "q99_correction"), -300)
        self.assertEqual(sim.tune_margin("chat", 1, "control_hod", 10, "hour_of_day"), [-297]*24)
        self.forecast.loc[288:, ["point_tokens", "q99_tokens"]] = 1e12
        self.write_forecasts()
        self.assertEqual(sim.tune_margin("chat", 1, "naive_yday", 10, "constant"), -297)
        self.assertEqual(sim.tune_margin("chat", 1, "control_hod", 10, "hour_of_day"), [-297]*24)

    def test_tune_margin_at_capacity_scale(self):
        # Review R45 (D52, T40). Tune day: point 300 and 60 tokens every minute.
        # Scale 1: 300/server-interval, step 3, one server needs plan > 0 -> c = -297.
        # Scale 2: 600/server-interval, step 6, one server (120/min) is enough -> c = -294.
        # Scale 0.5: 150/server-interval, step 1.5, 30/min per server, two servers
        # needed -> plan > 150 -> c > -150 -> c = -148.5.
        self.assertEqual(sim.tune_margin("chat", 1, "naive_yday", 10, "constant", capacity_scale=1.0), -297)
        self.assertEqual(sim.tune_margin("chat", 1, "naive_yday", 10, "constant", 2.0), -294)
        self.assertEqual(sim.tune_margin("chat", 1, "naive_yday", 10, "constant", 0.5), -148.5)
        self.assertEqual(sim.tune_margin("chat", 1, "control_hod", 10, "hour_of_day", 2.0), [-294]*24)
        # q99 = 600: c > -450 is feasible at scale 0.5, but the search starts at -U = -300.
        self.assertEqual(sim.tune_margin("chat", 1, "lgbm_q99", 10, "q99_correction", 0.5), -300)
        for bad in (0, -1, float("nan")):
            with self.assertRaisesRegex(ValueError, "capacity_scale"):
                sim.tune_margin("chat", 1, "naive_yday", 10, "constant", bad)

    def test_fractional_spare_in_runs_row(self):
        # Review R46. Scale 0.8 -> 240 tokens per server-interval. Plan 300 -> 2 servers;
        # actual 300 needs ceil(1.25) = 2, so whole spare is 0; fractional is
        # 2 - 1.25 = 0.75 per interval x 288 intervals / 12 = 18 server-hours.
        row = sim.simulate("chat", 1, "naive_yday", 10, 0, capacity_scale=0.8)
        self.assertEqual(row["short_minute_pct"], 0)
        self.assertEqual(row["spare_server_hours"], 0)
        self.assertAlmostEqual(row["fractional_spare_server_hours"], 18)

    def test_simulate_append_only_schema_and_placeholder(self):
        row = sim.simulate("chat", 1, "naive_yday", 10, 3)
        self.assertEqual(row["spare_server_hours"], 24)
        self.assertEqual(row["fractional_spare_server_hours"], 24)
        self.assertEqual(row["idle_kwh"], 48)
        self.assertEqual(row["short_minute_pct"], 0)
        self.assertEqual(row["params_status"], "placeholder")
        self.assertEqual(row["forecast_wape"], 0)
        self.assertEqual(json.loads(row["margin"]), 3)
        path = self.root / "results/runs.csv"
        before = path.read_bytes()
        with self.assertRaisesRegex(ValueError, "already exists"):
            sim.simulate("chat", 1, "naive_yday", 10, 3)
        self.assertEqual(path.read_bytes(), before)
        self.assertFalse(path.with_suffix(".csv.lock").exists())
        with path.open(newline="", encoding="utf-8") as stream:
            self.assertEqual(csv.DictReader(stream).fieldnames, sim.RUN_COLUMNS)

    def test_q99_provisioning_but_point_wape(self):
        row = sim.simulate("chat", 1, "lgbm_q99", 10, 0)
        self.assertEqual(row["spare_server_hours"], 24)
        self.assertEqual(row["forecast_wape"], 0)
        self.assertEqual(row["goal"], "q99")

    def test_capacity_scale_and_weakest_status(self):
        self.params["capacity_tps_input"].update(status="verified", source="synthetic test")
        self.params["idle_kw"].update(status="estimate", source="synthetic test")
        self.write_params()
        row = sim.simulate("chat", 1, "naive_yday", 10, 0, capacity_scale=0.5)
        self.assertEqual(row["short_minute_pct"], 0)
        self.assertEqual(row["params_status"], "estimate")

    def test_shortage_target_reaches_search_and_runs_row(self):
        # Review R85 (D67): default from params.yaml; 0.005, 0.01, 0.02 rows are distinguishable.
        with patch.object(sim, "search_margin", wraps=sim.search_margin) as search:
            sim.tune_margin("chat", 1, "naive_yday", 10, "constant")
            self.assertEqual(search.call_args.args[3], 0.01)
            sim.tune_margin("chat", 1, "naive_yday", 10, "constant", 1.0, 0.02)
            self.assertEqual(search.call_args.args[3], 0.02)
            self.params["shortage_target"] = 0.005
            self.write_params()
            sim.tune_margin("chat", 1, "control_hod", 10, "hour_of_day")
            self.assertEqual(search.call_args.args[3], 0.005)
        for bad in (0, 1, -0.01, float("nan")):
            with self.assertRaisesRegex(ValueError, "shortage_target"):
                sim.tune_margin("chat", 1, "naive_yday", 10, "constant", 1.0, bad)
            with self.assertRaisesRegex(ValueError, "shortage_target"):
                sim.simulate("chat", 1, "naive_yday", 10, 0, 1.0, bad)
        rows = [sim.simulate("chat", 1, "naive_yday", 10, 0, 1.0, t) for t in (0.01, 0.02)]
        rows.append(sim.simulate("chat", 1, "naive_yday", 10, 0))       # params.yaml now says 0.005
        runs = pd.read_csv(self.root / "results/runs.csv")
        self.assertEqual(list(runs.columns), sim.RUN_COLUMNS)
        self.assertEqual(list(runs["shortage_target"]), [0.01, 0.02, 0.005])
        self.assertEqual(runs["run_id"].nunique(), 3)
        self.assertEqual(rows[0]["run_id"], "naive_yday_chat_f1_L10_c1.0_t0.01")

    def test_per_block_rows_sum_to_daily_totals(self):
        # Review R80 (D65 item 1). Test day 2024-05-15, plan 300 -> 1 server (60 tokens/min).
        # 00:00-00:59: no demand -> 12 intervals x 1 spare server = 1 server-hour, 2 kWh (block 00-06).
        # 12:00-12:59: first minute of each interval is 120 > 60 -> 12 short minutes (block 12-18).
        minute = pd.read_csv(self.root / "data/processed/chat_1min.csv")
        t = pd.to_datetime(minute["interval_start_utc"], utc=True)
        day = t.dt.strftime("%Y-%m-%d") == "2024-05-15"
        cols = ["input_tokens", "demand_tokens"]
        minute.loc[day & (t.dt.hour == 0), cols] = 0
        minute.loc[day & (t.dt.hour == 12) & (t.dt.minute % 5 == 0), cols] = 120
        minute.to_csv(self.root / "data/processed/chat_1min.csv", index=False)
        five = pd.read_csv(self.root / "data/processed/chat_5min.csv")
        sums = minute.groupby(minute.index // 5)[sim.DEMAND_COLUMNS[1:]].sum()
        five[sim.DEMAND_COLUMNS[1:]] = sums.to_numpy()
        five.to_csv(self.root / "data/processed/chat_5min.csv", index=False)
        row = sim.simulate("chat", 1, "naive_yday", 10, 0)
        blocks = pd.read_csv(self.root / "results/runs_blocks.csv", dtype={"block_utc": str})
        self.assertEqual(list(blocks.columns), sim.BLOCK_COLUMNS)
        self.assertEqual(list(blocks["block_utc"]), ["00-06", "06-12", "12-18", "18-24"])
        self.assertEqual(list(blocks["block_start_utc"]), [f"2024-05-15T{h:02d}:00:00Z" for h in (0, 6, 12, 18)])
        self.assertTrue((blocks["run_id"] == row["run_id"]).all())
        self.assertEqual(list(blocks["short_minutes"]), [0, 0, 12, 0])
        np.testing.assert_allclose(blocks["short_minute_share"], [0, 0, 12 / 360, 0])
        self.assertEqual(list(blocks["spare_server_hours"]), [1, 0, 0, 0])
        self.assertEqual(list(blocks["idle_kwh"]), [2, 0, 0, 0])
        self.assertEqual(blocks["block_minutes"].sum(), 1440)
        self.assertAlmostEqual(blocks["short_minutes"].sum() / 1440, row["short_minute_pct"])
        for col in ("spare_server_hours", "fractional_spare_server_hours", "idle_kwh"):
            self.assertAlmostEqual(blocks[col].sum(), row[col])
        # Append-only: a repeat run_id is refused and neither file changes.
        before = [(self.root / f"results/{f}").read_bytes() for f in ("runs.csv", "runs_blocks.csv")]
        with self.assertRaisesRegex(ValueError, "already exists"):
            sim.simulate("chat", 1, "naive_yday", 10, 0)
        self.assertEqual([(self.root / f"results/{f}").read_bytes() for f in ("runs.csv", "runs_blocks.csv")], before)

    def test_failed_block_write_leaves_no_run_row(self):
        # R97: runs.csv is written first; if the block write fails, its row is removed again.
        real = sim._append_run
        def fail_blocks(path, row, columns=None):
            if path.name == "runs_blocks.csv":
                raise OSError("disk full (simulated)")
            return real(path, row, columns)
        results = self.root / "results"
        with patch.object(sim, "_append_run", fail_blocks), self.assertRaisesRegex(OSError, "simulated"):
            sim.simulate("chat", 1, "naive_yday", 10, 0)                   # fresh files
        self.assertEqual((results / "runs.csv").read_bytes(), b"")
        self.assertFalse((results / "runs_blocks.csv").exists())
        first = sim.simulate("chat", 1, "naive_yday", 10, 0)               # a later good run is not blocked
        before = [(results / f).read_bytes() for f in ("runs.csv", "runs_blocks.csv")]
        with patch.object(sim, "_append_run", fail_blocks), self.assertRaisesRegex(OSError, "simulated"):
            sim.simulate("chat", 1, "naive_yday", 10, 0, shortage_target=0.02)   # files with earlier rows
        self.assertEqual([(results / f).read_bytes() for f in ("runs.csv", "runs_blocks.csv")], before)
        self.assertEqual(sorted(p.name for p in results.glob("*.lock")), [])
        self.assertEqual(list(pd.read_csv(results / "runs.csv")["run_id"]), [first["run_id"]])

    def test_undo_with_lock_held_says_not_rolled_back(self):
        # R101: another writer holds runs.csv's lock when the undo starts; its lock stays and the error says so.
        real = sim._append_run
        results = self.root / "results"
        lock = results / "runs.csv.lock"
        def fail_blocks(path, row, columns=None):
            if path.name == "runs_blocks.csv":
                lock.write_text("other writer", encoding="utf-8")
                raise OSError("disk full (simulated)")
            return real(path, row, columns)
        with patch.object(sim, "_append_run", fail_blocks), \
                self.assertRaisesRegex(RuntimeError, "not rolled back, check it by hand"):
            sim.simulate("chat", 1, "naive_yday", 10, 0)
        self.assertEqual(lock.read_text(encoding="utf-8"), "other writer")   # somebody else's lock is kept
        self.assertEqual(len(pd.read_csv(results / "runs.csv")), 1)          # the orphan row is still there

    def test_alignment_and_horizon_errors(self):
        self.forecast.loc[288, "horizon_steps"] = 2
        self.write_forecasts()
        with self.assertRaisesRegex(ValueError, "horizon"):
            sim.simulate("chat", 1, "naive_yday", 10, 0)

    def test_demand_mismatch_rejected(self):
        self.params["demand_measure"] = "output"
        self.write_params()
        with self.assertRaisesRegex(ValueError, "demand_measure"):
            sim.simulate("chat", 1, "naive_yday", 10, 0)

    def test_missing_parameters_are_not_fabricated(self):
        (self.root / "params.yaml").unlink()
        with self.assertRaises(FileNotFoundError):
            sim.tune_margin("chat", 1, "naive_yday", 10, "constant")

    def test_weighted_pool_rounds_services_before_summing(self):
        # Each service has input=1, output=0 per minute; half-even(0.5)=0.
        # Pool demand must remain 0, not round(0.5*(1+1))=1.
        self.params["demand_measure"] = "weighted"
        self.params["w"] = {"value": 0.5, "status": "placeholder"}
        self.params["capacity_tps_weighted"] = {"value": 2, "status": "placeholder"}
        self.write_params()
        manifest = {"demand_measure": "weighted", "w": "0.5",
                    "rounding": "half-even per service-minute; sum minutes and services"}
        (self.root / "data/processed/manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
        index = pd.date_range("2024-05-12", periods=5, freq="min", tz="UTC")
        for series, factor in [("chat", 1), ("coding", 1), ("pool", 2)]:
            pd.DataFrame({"interval_start_utc": index.strftime("%Y-%m-%dT%H:%M:%SZ"),
                          "requests": factor, "input_tokens": factor,
                          "output_tokens": 0, "demand_tokens": 0}).to_csv(
                              self.root / f"data/processed/{series}_1min.csv", index=False)
        result = sim._demand("pool", 1, index[0], index[0]+pd.Timedelta(minutes=5), sim._params())
        self.assertEqual(result["demand_tokens"].sum(), 0)

    def test_weighted_reads_weighted_capacity(self):
        # Review R02: weighted demand is output-equivalent, so the simulator must use
        # capacity_tps_weighted (here 2 tokens/s = 600 per interval), never the input capacity (1).
        self.params["demand_measure"] = "weighted"
        self.params["w"] = {"value": 0.5, "status": "placeholder"}
        self.params["capacity_tps_weighted"] = {"value": 2, "status": "placeholder"}
        self.write_params()
        manifest = {"demand_measure": "weighted", "w": "0.5",
                    "rounding": "half-even per service-minute; sum minutes and services"}
        (self.root / "data/processed/manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
        self.assertEqual(sim._params()["capacity"], 2)
        del self.params["capacity_tps_weighted"]
        self.write_params()
        with self.assertRaisesRegex(ValueError, "capacity_tps_weighted"):
            sim._params()

    def test_weighted_manifest_mismatch_fails(self):
        self.params["demand_measure"] = "weighted"
        self.params["w"] = {"value": 0.5, "status": "placeholder"}
        self.params["capacity_tps_weighted"] = {"value": 2, "status": "placeholder"}
        self.write_params()
        with self.assertRaisesRegex(ValueError, "manifest"):
            sim.tune_margin("chat", 1, "naive_yday", 10, "constant")

    def test_weighted_manifest_w_must_equal_params_w(self):
        # R69: same demand measure but data built for another w (stale after a sensitivity change) fails.
        self.params["demand_measure"] = "weighted"
        self.params["w"] = {"value": 0.47, "status": "placeholder"}
        self.params["capacity_tps_weighted"] = {"value": 2, "status": "placeholder"}
        self.write_params()
        path = self.root / "data/processed/manifest.json"
        for w, ok in (("0.47", True), ("0.470", True), ("0.5", False), ("0.4700001", False), (None, False)):
            path.write_text(json.dumps({"demand_measure": "weighted", "w": w, "rounding":
                                        "half-even per service-minute; sum minutes and services"}), encoding="utf-8")
            if ok:
                self.assertEqual(sim._params()["w"], 0.47)
            else:
                with self.assertRaisesRegex(ValueError, r"manifest w .* differs from params.yaml w \(0.47\)"):
                    sim._params()


class CleanTreeTests(unittest.TestCase):
    """Review R07: rows only from a committed tree; results/ itself may change."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        git = ["git", "-c", "user.name=t", "-c", "user.email=t@example.com", "-c", "commit.gpgsign=false"]
        self.git = lambda *a: subprocess.run([*git, *a], cwd=self.root, check=True, capture_output=True, text=True)
        self.git("init", "-q")
        (self.root / "src").mkdir()
        (self.root / "src/model.py").write_text("x = 1\n", encoding="utf-8")
        (self.root / "results").mkdir()
        (self.root / "results/runs.csv").write_text("a\n", encoding="utf-8")
        self.git("add", ".")
        self.git("commit", "-q", "-m", "init")

    def tearDown(self):
        self.tmp.cleanup()

    def test_clean_tree_returns_head(self):
        head = self.git("rev-parse", "HEAD").stdout.strip()
        self.assertEqual(sim.code_commit(self.root), head)

    def test_changes_under_results_are_allowed(self):
        (self.root / "results/runs.csv").write_text("a\nb\n", encoding="utf-8")
        (self.root / "results/forecasts").mkdir()
        (self.root / "results/forecasts/new.csv").write_text("x\n", encoding="utf-8")
        self.assertEqual(len(sim.code_commit(self.root)), 40)

    def test_modified_untracked_or_staged_code_is_refused(self):
        (self.root / "src/model.py").write_text("x = 2\n", encoding="utf-8")
        with self.assertRaisesRegex(RuntimeError, "Uncommitted"):
            sim.code_commit(self.root)
        self.git("checkout", "--", "src/model.py")
        (self.root / "src/new_model.py").write_text("y = 1\n", encoding="utf-8")
        with self.assertRaisesRegex(RuntimeError, "Uncommitted"):
            sim.code_commit(self.root)
        self.git("add", "src/new_model.py")
        with self.assertRaisesRegex(RuntimeError, "Uncommitted"):
            sim.code_commit(self.root)

    def test_assume_unchanged_or_skip_worktree_is_refused(self):
        # Review R31: these flags hide edits from git status, so a dirty file looked clean.
        for flag in ("--assume-unchanged", "--skip-worktree"):
            self.git("update-index", flag, "src/model.py")
            (self.root / "src/model.py").write_text("x = 4\n", encoding="utf-8")
            self.assertEqual(self.git("status", "--porcelain").stdout, "")
            with self.assertRaisesRegex(RuntimeError, "assume-unchanged or skip-worktree"):
                sim.code_commit(self.root)
            self.git("update-index", flag.replace("--", "--no-", 1), "src/model.py")
            self.git("checkout", "--", "src/model.py")
        # The same flags under results/ are allowed, like other changes there.
        self.git("update-index", "--skip-worktree", "results/runs.csv")
        self.assertEqual(len(sim.code_commit(self.root)), 40)

    def test_simulate_refuses_before_reading_inputs(self):
        (self.root / "src/model.py").write_text("x = 3\n", encoding="utf-8")
        with patch.object(sim, "ROOT", self.root), self.assertRaisesRegex(RuntimeError, "Uncommitted"):
            sim.simulate("chat", 1, "naive_yday", 10, 0)
        self.assertEqual((self.root / "results/runs.csv").read_text(encoding="utf-8"), "a\n")


if __name__ == "__main__":
    unittest.main()
