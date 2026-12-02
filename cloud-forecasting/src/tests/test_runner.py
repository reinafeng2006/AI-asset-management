"""What this file is for: synthetic end-to-end checks of David's runner (src/runner.py): files and columns it
writes, one fit then separately timed tune and test passes, append-only outputs, the clean-tree rule (R07),
the same-call pairing of chronos2/chronos2_q99 and the GPU cool-down rule (R15). New (review round 2, 12 Nov).
New (12 Nov, relay leg 2): missing energy components stop the run (R27), the root must equal simulator.ROOT
(R32), and a module's load() runs before any measured phase (R26). New (12 Nov, relay leg 6): CPU versions
get no GPU idle rows (D52, R41/R28); a 99% ML version runs after its exact twin and is refused without the
twin's forecasts (R40); an energy-check failure lists the files already written (R34). New (12 Nov, relay
leg 6, R68): every forecast gets a provenance record, and a 99% version refuses a twin file with no record, an
edited CSV, a debug twin in a result run, or a twin from a commit whose code differs (results-only commits pass).
New (13 Nov, relay leg 9): --shortage-target reaches tune_margin, simulate and runs.csv (D67, R85), and an
unregistered version (ets) is refused before anything runs or is written (R81). New (13 Nov, relay leg 10): a
--shortage-target outside (0, 1) is refused before anything runs or is written (R96), and
--allow-cpu-for-gpu-versions sets the environment variable that lets ml.py and chronos.py use the CPU (R56),
and main() restores its earlier value (unset, or the old value) when it exits, also after an error (R100).
New (2 Dec, David's AI): a CodeCarbon stop() that gives no data or raises ends in MissingEnergy, not a crash.
Uses a fake model module, fake energy meters and made-up demand in a temporary git repository; no Azure data,
no Colab, no model run."""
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

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from src import runner, simulator  # noqa: E402
from src.common import target_intervals, horizon_steps  # noqa: E402


class FakeModule:
    """Forecasts a constant 300 tokens; counts fits so 'fit once' can be checked."""

    def __init__(self, versions):
        self.fits, self.calls = 0, []
        self.VERSIONS = {v: self._forecast(v) for v in versions}
        self.FIT = {v: self._fit for v in versions if v != "naive_yday"}

    def clear(self):
        self.fitted = False

    def _fit(self, series, fold, lead, **kw):
        if not getattr(self, "fitted", False):
            self.fits += 1
            self.fitted = True

    def _forecast(self, version):
        def f(series, fold, lead, days=("tune", "test"), **kw):
            self.calls.append((version, days))
            t = target_intervals(series, fold, days)
            return pd.DataFrame({"decision_time_utc": (t - pd.Timedelta(minutes=lead)).strftime("%Y-%m-%dT%H:%M:%SZ"),
                                 "target_start_utc": t.strftime("%Y-%m-%dT%H:%M:%SZ"),
                                 "horizon_steps": horizon_steps(lead), "point_tokens": 300.0,
                                 "q99_tokens": 360.0 if version.endswith("_q99") else np.nan})
        return f


class FakeMeter:
    def __init__(self, gpu):
        self.gpu = gpu

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.result = {"seconds": 2.0, "cpu_kwh": 1e-5, "ram_kwh": 5e-6, "cpu_name": "Fake Xeon",
                       "cpu_threads": 2, "ram_gb": 12.7, "cc_version": "3.0.7"}
        if self.gpu:
            self.result.update(gpu_kwh=2e-5, gpu_name="Tesla T4", gpu_mean_w=36.0)
        return False


def fake_idle():
    return {"seconds": 60.0, "kwh": 60 * 11.0 / 3.6e6, "gpu_name": "Tesla T4", "note": "waited 10 s: reached"}


class RunnerTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        git = ["git", "-c", "user.name=t", "-c", "user.email=t@example.com", "-c", "commit.gpgsign=false"]
        self.git = lambda *a: subprocess.run([*git, *a], cwd=self.root, check=True, capture_output=True, text=True)
        (self.root / "data/processed").mkdir(parents=True)
        (self.root / "data/processed/manifest.json").write_text(json.dumps({"demand_measure": "input"}), encoding="utf-8")
        params = {"demand_measure": "input", "shortage_target": 0.01,
                  "capacity_tps_input": {"value": 1, "status": "placeholder"},
                  "idle_kw": {"value": 2, "status": "placeholder"}}
        (self.root / "params.yaml").write_text(yaml.safe_dump(params), encoding="utf-8")
        pd.DataFrame([dict(series="chat", fold=1, train_start="2024-05-12", train_end="2024-05-13",
                           tune_day="2024-05-14", test_day="2024-05-15")]).to_csv(
                               self.root / "data/processed/folds.csv", index=False)
        for res, periods in [(1, 5760), (5, 1152)]:
            idx = pd.date_range("2024-05-12", periods=periods, freq=f"{res}min", tz="UTC")
            pd.DataFrame({"interval_start_utc": idx.strftime("%Y-%m-%dT%H:%M:%SZ"), "requests": res,
                          "input_tokens": 60 * res, "output_tokens": 120 * res,
                          "demand_tokens": 60 * res}).to_csv(self.root / f"data/processed/chat_{res}min.csv", index=False)
        self.git("init", "-q")
        self.git("add", ".")
        self.git("commit", "-q", "-m", "fixture")
        self.patches = [patch.object(simulator, "ROOT", self.root)]
        for p in self.patches:
            p.start()

    def tearDown(self):
        for p in self.patches:
            p.stop()
        self.tmp.cleanup()

    def run_runner(self, versions, modules, repeats=1, extra=()):
        args = ["--series", "chat", "--fold", "1", "--lead", "10", "--versions", versions,
                "--repeats", str(repeats), "--approval", "TEST", *extra]
        runner.main(args, root=self.root, modules=modules, meter=FakeMeter, idle=fake_idle)

    def test_capacity_scale_reaches_tune_margin(self):
        # Review R45 (D52): the margin is re-tuned at the run's capacity scale.
        with patch.object(simulator, "tune_margin", wraps=simulator.tune_margin) as tune:
            self.run_runner("naive_yday", {"stat": FakeModule(["naive_yday"])}, extra=["--capacity-scale", "2"])
        self.assertEqual(tune.call_args.args[5], 2.0)
        runs = pd.read_csv(self.root / "results/runs.csv")
        self.assertEqual(list(runs["capacity_scale"]), [2.0])

    def test_shortage_target_reaches_tune_margin_and_simulate(self):
        # Review R85 (D67): --shortage-target goes to both calls and into runs.csv; default is params.yaml.
        with patch.object(simulator, "tune_margin", wraps=simulator.tune_margin) as tune, \
                patch.object(simulator, "simulate", wraps=simulator.simulate) as sim_call:
            self.run_runner("naive_yday", {"stat": FakeModule(["naive_yday"])}, extra=["--shortage-target", "0.02"])
        self.assertEqual(tune.call_args.args[6], 0.02)
        self.assertEqual(sim_call.call_args.args[6], 0.02)
        runs = pd.read_csv(self.root / "results/runs.csv")
        self.assertEqual(list(runs["shortage_target"]), [0.02])
        self.assertEqual(list(runs["run_id"]), ["naive_yday_chat_f1_L10_c1.0_t0.02"])
        self.assertEqual(len(pd.read_csv(self.root / "results/runs_blocks.csv")), 4)   # R80: four UTC blocks

    def test_bad_shortage_target_refused_before_anything_runs(self):
        # Review R96: checked right after argument parsing, before any model run or energy file.
        stat = FakeModule(["naive_yday"])
        for bad in ("0", "1", "1.5", "-0.01", "nan"):
            with patch.object(simulator, "code_commit") as commit, \
                    self.assertRaisesRegex(SystemExit, "shortage-target must be in"):
                self.run_runner("naive_yday", {"stat": stat}, extra=["--shortage-target", bad])
            commit.assert_not_called()
        self.assertEqual(stat.calls, [])
        self.assertFalse((self.root / "results").exists())

    def test_cpu_debug_flag_sets_the_modules_cpu_switch(self):
        # Review R56 (D52): ml.py/chronos.py accept a non-cuda device only when the runner's debug flag set this.
        # Review R100: the switch is set only while main() runs; afterwards it has its earlier value again.
        torch_stub = type(sys)("torch")
        torch_stub.cuda = type("cuda", (), {"is_available": staticmethod(lambda: False)})
        env = {k: v for k, v in runner.os.environ.items() if k != runner.ALLOW_CPU_ENV}
        debug = ["--allow-cpu-for-gpu-versions", "--allow-missing-energy"]
        seen = []
        ml_fake = FakeModule(["nn"])
        ml_fake.FIT["nn"] = lambda *a, **k: seen.append(runner.os.environ.get(runner.ALLOW_CPU_ENV))
        with patch.dict(runner.os.environ, env, clear=True), patch.dict(sys.modules, {"torch": torch_stub}):
            with self.assertRaisesRegex(SystemExit, "CUDA"):
                self.run_runner("nn", {"ml": FakeModule(["nn"])})
            self.assertNotIn(runner.ALLOW_CPU_ENV, runner.os.environ)
            self.run_runner("nn", {"ml": ml_fake}, extra=debug)
            self.assertEqual(set(seen), {"1"})                                   # set during the run
            self.assertNotIn(runner.ALLOW_CPU_ENV, runner.os.environ)             # unset again afterwards
            runner.os.environ[runner.ALLOW_CPU_ENV] = "0"                         # an earlier value is restored,
            with self.assertRaisesRegex(SystemExit, "Refusing to overwrite"):    # also when main() stops early
                self.run_runner("nn", {"ml": FakeModule(["nn"])}, extra=debug)
            self.assertEqual(runner.os.environ.get(runner.ALLOW_CPU_ENV), "0")
        e = pd.read_csv(self.root / "results/energy/nn_chat_fold1_lead10.csv")
        self.assertTrue(e["note"].str.contains("DEBUG: GPU version run on CPU").all())

    def test_unregistered_version_refused_before_anything_runs(self):
        # Review R81: ets is in ALL_VERSIONS but not registered in stat.VERSIONS yet.
        stat = FakeModule(["naive_yday"])
        with self.assertRaisesRegex(SystemExit, "ets is not registered in src/models/stat.py"):
            self.run_runner("naive_yday,ets", {"stat": stat})
        self.assertEqual(stat.calls, [])
        self.assertFalse((self.root / "results").exists())

    def test_end_to_end_files_rows_and_phases(self):
        stat, ml = FakeModule(["naive_yday"]), FakeModule(["lgbm", "lgbm_q99"])
        self.run_runner("naive_yday,lgbm_q99,lgbm,control_hod", {"stat": stat, "ml": ml}, repeats=2)
        runs = pd.read_csv(self.root / "results/runs.csv")
        self.assertEqual(list(runs["version"]), ["naive_yday", "lgbm_q99", "lgbm", "control_hod"])
        self.assertEqual(list(runs.columns), simulator.RUN_COLUMNS)
        self.assertEqual(runs["code_commit"].iloc[0], self.git("rev-parse", "HEAD").stdout.strip())
        self.assertTrue((runs["short_minute_pct"] <= 0.01).all())
        fc = pd.read_csv(self.root / "results/forecasts/lgbm_q99_chat_fold1_lead10.csv")
        self.assertEqual(list(fc.columns), runner.FORECAST_COLUMNS)
        self.assertEqual(len(fc), 576)
        energy = pd.read_csv(self.root / "results/energy/lgbm_q99_chat_fold1_lead10.csv")
        self.assertEqual(list(energy.columns), runner.ENERGY_COLUMNS)
        self.assertEqual(set(energy["phase"]), {"train", "tune", "forecast"})   # CPU version: no idle rows (R41)
        self.assertEqual(set(energy["component"]), {"cpu", "ram"})
        self.assertEqual(set(energy["repeat"]), {1, 2})
        self.assertTrue(energy["note"].str.contains("approval TEST").all())
        self.assertEqual(ml.fits, 4)                                  # once per version and repeat, never per pass
        self.assertEqual(ml.calls, [(v, d) for v in ("lgbm", "lgbm_q99") for d in [("tune",), ("test",)] * 2])
        naive_e = pd.read_csv(self.root / "results/energy/naive_yday_chat_fold1_lead10.csv")
        self.assertNotIn("train", set(naive_e["phase"]))              # no separate fit: no train rows

    def test_outputs_are_never_overwritten(self):
        self.run_runner("naive_yday", {"stat": FakeModule(["naive_yday"])})
        before = (self.root / "results/runs.csv").read_bytes()
        with self.assertRaises(SystemExit):
            self.run_runner("naive_yday", {"stat": FakeModule(["naive_yday"])})
        self.assertEqual((self.root / "results/runs.csv").read_bytes(), before)

    def test_dirty_tree_is_refused_before_any_output(self):
        (self.root / "params.yaml").write_text("demand_measure: output\n", encoding="utf-8")
        with self.assertRaisesRegex(RuntimeError, "Uncommitted"):
            self.run_runner("naive_yday", {"stat": FakeModule(["naive_yday"])})
        self.assertFalse((self.root / "results").exists())

    def test_approval_is_required(self):
        with self.assertRaises(SystemExit):
            runner.main(["--fold", "1"], root=self.root, modules={}, meter=FakeMeter, idle=fake_idle)

    def test_chronos_pair_is_one_call_with_identical_energy(self):
        self.assertEqual(runner.plan(["chronos2", "chronos2_q99"]), [("chronos2_q99", ["chronos2", "chronos2_q99"])])
        self.assertEqual(runner.plan(["chronos2"]), [("chronos2", ["chronos2"])])
        self.assertEqual(runner.plan(["naive_yday", "control_hod"]), [("naive_yday", ["naive_yday"])])
        mod = FakeModule(["chronos2_q99"])
        with patch.dict(runner.MODULE_OF, {"chronos2": "chronos", "chronos2_q99": "chronos"}), \
                patch.object(runner, "GPU_VERSIONS", set()):
            self.run_runner("chronos2,chronos2_q99", {"chronos": mod})
        a = pd.read_csv(self.root / "results/energy/chronos2_chat_fold1_lead10.csv")
        b = pd.read_csv(self.root / "results/energy/chronos2_q99_chat_fold1_lead10.csv")
        pd.testing.assert_series_equal(a["kwh"], b["kwh"])
        self.assertTrue(pd.read_csv(self.root / "results/forecasts/chronos2_chat_fold1_lead10.csv")["q99_tokens"].isna().all())
        self.assertEqual(len(mod.calls), 2)                           # one tune pass + one test pass in total

    def test_cpu_versions_get_no_idle_rows_gpu_versions_do(self):
        # D52 device decision (R41, closes R28): idle() runs only for GPU versions.
        calls = []

        def idle():
            calls.append(1)
            return fake_idle()
        _, rows = runner.run_group("lgbm", "chat", 1, 10, 2, "n", module=FakeModule(["lgbm"]), meter=FakeMeter,
                                   idle=idle)
        self.assertEqual(calls, [])
        self.assertNotIn("idle_baseline", {r["phase"] for r in rows})
        self.assertEqual({r["component"] for r in rows}, {"cpu", "ram"})
        _, rows = runner.run_group("nn", "chat", 1, 10, 2, "n", module=FakeModule(["nn"]), meter=FakeMeter,
                                   idle=idle)
        self.assertEqual(len(calls), 2)                               # one per repeat
        self.assertEqual(sum(r["phase"] == "idle_baseline" for r in rows), 2)
        self.assertEqual(runner.GPU_VERSIONS, {"nn", "nn_q99", "chronos2", "chronos2_q99"})

    def test_q99_twin_runs_first_and_is_required(self):
        # R40: lgbm_q99 / nn_q99 read point_tokens from the twin's saved file, so the twin runs first.
        self.assertEqual(runner.plan(["lgbm_q99", "nn_q99", "lgbm", "nn"]),
                         [("lgbm", ["lgbm"]), ("lgbm_q99", ["lgbm_q99"]), ("nn", ["nn"]), ("nn_q99", ["nn_q99"])])
        with self.assertRaisesRegex(SystemExit, "run lgbm first"):
            self.run_runner("lgbm_q99", {"ml": FakeModule(["lgbm_q99"])})
        self.assertFalse((self.root / "results").exists())

    def commit_results(self):
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "results")

    def twin_then_q99(self, between=None, twin_extra=(), q99_extra=()):
        """Run lgbm, commit results (as the runner asks), optionally change something, then run lgbm_q99."""
        self.run_runner("lgbm", {"ml": FakeModule(["lgbm"])}, extra=twin_extra)
        self.commit_results()
        if between:
            between()
        self.run_runner("lgbm_q99", {"ml": FakeModule(["lgbm_q99"])}, extra=q99_extra)

    def test_twin_provenance_recorded_in_same_run(self):
        # R68: the twin written in this run carries the current commit; the q99 energy note names it.
        self.run_runner("lgbm,lgbm_q99", {"ml": FakeModule(["lgbm", "lgbm_q99"])})
        head = self.git("rev-parse", "HEAD").stdout.strip()
        f = self.root / "results/forecasts/lgbm_chat_fold1_lead10.csv"
        rec = json.loads(runner.meta_path(f).read_text(encoding="utf-8"))
        self.assertEqual(rec["code_commit"], head)
        self.assertEqual(rec["approval"], "TEST")
        self.assertFalse(rec["debug"])
        self.assertEqual(list(pd.read_csv(f).columns), runner.FORECAST_COLUMNS)     # CSV columns unchanged
        energy = pd.read_csv(self.root / "results/energy/lgbm_q99_chat_fold1_lead10.csv")
        self.assertTrue(energy["note"].str.contains(f"twin lgbm from commit {head[:12]}, approval TEST").all())

    def test_twin_from_results_only_commit_is_accepted(self):
        self.twin_then_q99()
        self.assertTrue((self.root / "results/forecasts/lgbm_q99_chat_fold1_lead10.csv").exists())

    def test_twin_from_other_code_commit_is_refused(self):
        def change_code():
            (self.root / "model_change.py").write_text("X = 1\n", encoding="utf-8")
            self.commit_results()
        with self.assertRaisesRegex(SystemExit, "differ from the current commit"):
            self.twin_then_q99(between=change_code)
        self.assertFalse((self.root / "results/forecasts/lgbm_q99_chat_fold1_lead10.csv").exists())

    def test_twin_without_record_is_refused(self):
        def drop_record():
            runner.meta_path(self.root / "results/forecasts/lgbm_chat_fold1_lead10.csv").unlink()
            self.commit_results()
        with self.assertRaisesRegex(SystemExit, "no provenance record"):
            self.twin_then_q99(between=drop_record)

    def test_edited_twin_csv_is_refused(self):
        def edit():
            f = self.root / "results/forecasts/lgbm_chat_fold1_lead10.csv"
            df = pd.read_csv(f)
            df.loc[0, "point_tokens"] = 1.0
            f.unlink()
            df.to_csv(f, index=False)
            self.commit_results()
        with self.assertRaisesRegex(SystemExit, "changed after the runner wrote it"):
            self.twin_then_q99(between=edit)

    def test_debug_twin_refused_in_result_run(self):
        with self.assertRaisesRegex(SystemExit, "DEBUG run"):
            self.twin_then_q99(twin_extra=["--allow-missing-energy"])

    def test_energy_failure_lists_files_already_written(self):
        # R34: a later version failing the energy check names the earlier version's files.
        class FailSecond(FakeMeter):
            def __exit__(self, *exc):
                super().__exit__(*exc)
                if self.gpu:
                    del self.result["gpu_kwh"]
                return False
        mods = {"stat": FakeModule(["naive_yday"]), "ml": FakeModule(["nn"])}
        args = ["--series", "chat", "--fold", "1", "--lead", "10", "--versions", "naive_yday,nn", "--approval", "TEST"]
        torch_stub = type(sys)("torch")
        torch_stub.cuda = type("cuda", (), {"is_available": staticmethod(lambda: True)})
        with patch.dict(sys.modules, {"torch": torch_stub}), patch("builtins.print") as out, \
                self.assertRaises(runner.MissingEnergy):
            runner.main(args, root=self.root, modules=mods, meter=FailSecond, idle=fake_idle)
        printed = " ".join(str(c.args[0]) for c in out.call_args_list)
        self.assertIn("naive_yday_chat_fold1_lead10.csv", printed)
        self.assertIn("Files already written", printed)

    def test_cublas_setting_is_set_before_torch_for_gpu_versions(self):
        # R33: set once by the runner, whatever the version order.
        seen = []
        torch_stub = type(sys)("torch")
        torch_stub.cuda = type("cuda", (), {"is_available": staticmethod(
            lambda: seen.append(runner.os.environ.get("CUBLAS_WORKSPACE_CONFIG")) or False)})
        env = {k: v for k, v in runner.os.environ.items() if k != "CUBLAS_WORKSPACE_CONFIG"}
        with patch.dict(runner.os.environ, env, clear=True), patch.dict(sys.modules, {"torch": torch_stub}):
            with self.assertRaisesRegex(SystemExit, "CUDA"):
                self.run_runner("chronos2,nn", {})                # Chronos-2 first: still set
        self.assertEqual(seen, [runner.CUBLAS_WORKSPACE])

    def test_missing_energy_component_stops_unless_debug(self):
        class NoCodeCarbon(FakeMeter):
            def __exit__(self, *exc):
                self.result = {"seconds": 2.0, "warning": "CodeCarbon unavailable: test"}
                return False
        args = ["--series", "chat", "--fold", "1", "--lead", "10", "--versions", "naive_yday", "--approval", "TEST"]
        with self.assertRaisesRegex(runner.MissingEnergy, "cpu"):
            runner.main(args, root=self.root, modules={"stat": FakeModule(["naive_yday"])}, meter=NoCodeCarbon,
                        idle=fake_idle)
        self.assertFalse((self.root / "results").exists())
        runner.main(args + ["--allow-missing-energy"], root=self.root, modules={"stat": FakeModule(["naive_yday"])},
                    meter=NoCodeCarbon, idle=fake_idle)
        e = pd.read_csv(self.root / "results/energy/naive_yday_chat_fold1_lead10.csv")
        self.assertTrue(e["note"].str.contains("DEBUG: missing energy").all())

    def test_root_must_match_simulator_root(self):
        with tempfile.TemporaryDirectory() as other:
            with self.assertRaisesRegex(SystemExit, "simulator.ROOT"):
                runner.main(["--fold", "1", "--versions", "naive_yday", "--approval", "TEST"], root=Path(other),
                            modules={"stat": FakeModule(["naive_yday"])}, meter=FakeMeter, idle=fake_idle)
        self.assertFalse((self.root / "results").exists())

    def test_model_load_runs_before_any_measured_phase(self):
        events = []
        mod = FakeModule(["chronos2"])
        mod.load = lambda **kw: events.append("load")

        class Recording(FakeMeter):
            def __enter__(self):
                events.append("phase")
                return self
        runner.run_group("chronos2", "chat", 1, 10, 2, "n", module=mod, meter=Recording, idle=lambda: None)
        self.assertEqual(events[0], "load")
        self.assertEqual(events.count("load"), 1)


class EnergyRuleTests(unittest.TestCase):
    def test_gpu_version_logs_gpu_measured_and_cpu_ram_estimated(self):
        m = FakeMeter(True)
        with m:
            pass
        rows = runner.energy_rows(m.result, {"version": "nn", "series": "chat", "fold": 1, "lead_min": 10,
                                             "note": "n"}, "forecast", 1, True)
        self.assertEqual([(r["component"], r["method"]) for r in rows],
                         [("gpu", "measured"), ("cpu", "estimated"), ("ram", "estimated")])
        self.assertIn("2 threads", rows[1]["note"])                   # R14: CPU model and threads recorded

    def test_cool_down_waits_for_ten_seconds_below_15_w(self):
        class Sampler:
            def __enter__(self):
                self.kwh, self.name, self.mean_w = 1e-4, "Tesla T4", 11.0
                return self

            def __exit__(self, *e):
                return False

        watts = iter([31.0] * 6 + [12.0] * 20)
        slept = []
        b = runner.idle_baseline(read_w=lambda: next(watts, 12.0), sleep=slept.append, sampler=Sampler)
        self.assertIn("reached", b["note"])
        self.assertNotIn("NOT", b["note"])
        self.assertEqual(sum(slept[:-1]), 15)   # 1st reading only checks NVML; 5 warm s, then 10 s below 15 W
        self.assertEqual(slept[-1], 60)
        hot = runner.idle_baseline(read_w=lambda: 31.0, sleep=lambda s: None, sampler=Sampler)
        self.assertIn("NOT reached", hot["note"])
        self.assertIn("180 s", hot["note"])

    def test_gpu_version_without_nvml_reading_is_refused(self):
        m = FakeMeter(False)
        with m:
            pass
        base = {"version": "nn", "series": "chat", "fold": 1, "lead_min": 10, "note": "n"}
        with self.assertRaisesRegex(runner.MissingEnergy, "gpu"):
            runner.energy_rows(m.result, base, "forecast", 1, True)
        rows = runner.energy_rows(m.result, base, "forecast", 1, True, strict=False)
        self.assertEqual([r["component"] for r in rows], ["cpu", "ram"])

    def test_no_nvml_means_no_baseline(self):
        self.assertIsNone(runner.idle_baseline(read_w=lambda: None, sleep=lambda s: None))


class MeterStopTests(unittest.TestCase):
    """The real Meter.__exit__ with fake CodeCarbon trackers (2 Dec, BurstGPT fold 13): a stop() that gives no
    data, or raises, leaves CPU and RAM unmeasured, so energy_rows stops with MissingEnergy instead of the meter
    crashing with AttributeError."""

    BASE = {"version": "lgbm", "series": "s", "fold": 1, "lead_min": 10, "note": "n"}

    def exit_with(self, tracker):
        m = runner.Meter(False)
        m.nv, m.cc, m.cc_version, m.t0 = None, tracker, "3.0.7", 0.0
        self.assertFalse(m.__exit__(None, None, None))
        return m.result

    def test_good_stop_gives_cpu_and_ram(self):
        class Good:
            _conf = {"cpu_model": "x", "cpu_count": 4, "ram_total_size": 8}
            def stop(self):
                self.final_emissions_data = type("E", (), {"cpu_energy": 1e-4, "ram_energy": 2e-5})()
        r = self.exit_with(Good())
        self.assertEqual((r["cpu_kwh"], r["ram_kwh"]), (1e-4, 2e-5))
        self.assertNotIn("warning", r)
        self.assertEqual({x["component"] for x in runner.energy_rows(r, self.BASE, "train", 1, False)}, {"cpu", "ram"})

    def test_stop_without_data_stops_with_missing_energy(self):
        class Silent:                                              # CodeCarbon's @suppress swallowed an error
            def stop(self):
                return None
        r = self.exit_with(Silent())
        self.assertIsNone(r["cpu_kwh"])
        self.assertIn("no emissions data", r["warning"])
        with self.assertRaisesRegex(runner.MissingEnergy, r"\['cpu', 'ram'\].*no emissions data"):
            runner.energy_rows(r, self.BASE, "train", 1, False)

    def test_stop_that_raises_stops_with_missing_energy(self):
        class Raises:
            def stop(self):
                raise OSError("lock file")
        r = self.exit_with(Raises())
        self.assertIn("lock file", r["warning"])
        with self.assertRaisesRegex(runner.MissingEnergy, "lock file"):
            runner.energy_rows(r, self.BASE, "train", 1, False)


if __name__ == "__main__":
    unittest.main()
