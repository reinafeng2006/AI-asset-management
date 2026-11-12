"""What this file is for: hand-checkable synthetic checks of David's simulator.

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

    def test_simulate_append_only_schema_and_placeholder(self):
        row = sim.simulate("chat", 1, "naive_yday", 10, 3)
        self.assertEqual(row["spare_server_hours"], 24)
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

    def test_simulate_refuses_before_reading_inputs(self):
        (self.root / "src/model.py").write_text("x = 3\n", encoding="utf-8")
        with patch.object(sim, "ROOT", self.root), self.assertRaisesRegex(RuntimeError, "Uncommitted"):
            sim.simulate("chat", 1, "naive_yday", 10, 0)
        self.assertEqual((self.root / "results/runs.csv").read_text(encoding="utf-8"), "a\n")


if __name__ == "__main__":
    unittest.main()
