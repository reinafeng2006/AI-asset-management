"""What this file is for: synthetic checks of the re-simulate command (src/resimulate.py; review R103, D67, D72):
rows at a new shortage target appear with that target and four block rows, the approval and both commits are
logged, a target already written is refused before anything is written, forecast and energy files are never
written or changed, nothing is refit, and a forecast file failing the provenance check (R68) is refused.
New (13 Nov, relay leg 12). Repair round: a change in data/processed, params.yaml or src/simulator.py since the
forecast's commit is refused and a change elsewhere is accepted and logged in changed_paths (the runner's twin
rule is unchanged); a failed simulate removes its log row; a duplicate only in runs_blocks.csv or only in
resimulations.csv is refused. Uses the runner tests' fake module and made-up demand in a temporary git
repository; no Azure data, no model run."""
import hashlib
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from src import resimulate, runner, simulator  # noqa: E402
import test_runner as tr  # noqa: E402


class ResimulateTests(unittest.TestCase):
    setUp, tearDown = tr.RunnerTests.setUp, tr.RunnerTests.tearDown
    run_runner, commit_results = tr.RunnerTests.run_runner, tr.RunnerTests.commit_results

    def phase(self):
        """A runner run of naive_yday and lgbm at the main 1% target, results committed."""
        self.run_runner("naive_yday,lgbm", {"stat": tr.FakeModule(["naive_yday"]), "ml": tr.FakeModule(["lgbm"])})
        self.commit_results()

    def resim(self, target, versions="naive_yday,control_hod,lgbm", extra=()):
        resimulate.main(["--series", "chat", "--fold", "1", "--lead", "10", "--versions", versions,
                         "--shortage-target", str(target), "--approval", "D-TEST", *extra])

    def snapshot(self):
        """SHA-256 of every file under results/ (forecasts, energy, runs, blocks, log)."""
        base = self.root / "results"
        return {p.relative_to(base).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
                for p in sorted(base.rglob("*")) if p.is_file()}

    def test_new_target_rows_appear_with_that_target(self):
        self.phase()
        self.resim(0.02)
        runs = pd.read_csv(self.root / "results/runs.csv")
        new = runs[runs["shortage_target"] == 0.02]
        expected = [resimulate.run_id(v, "chat", 1, 10, 1.0, 0.02) for v in ("naive_yday", "control_hod", "lgbm")]
        self.assertEqual(list(new["run_id"]), expected)                   # resimulate.run_id matches simulate's
        self.assertEqual(expected[0], "naive_yday_chat_f1_L10_c1.0_t0.02")
        self.assertEqual(len(runs[runs["shortage_target"] == 0.01]), 2)  # the main rows are untouched
        blocks = pd.read_csv(self.root / "results/runs_blocks.csv")
        self.assertEqual(sorted(blocks[blocks["shortage_target"] == 0.02]["run_id"]), sorted(expected * 4))
        log = pd.read_csv(self.root / resimulate.LOG_FILE)
        head = self.git("rev-parse", "HEAD").stdout.strip()
        self.assertEqual(list(log["run_id"]), expected)
        self.assertTrue((log["approval"] == "D-TEST").all())
        self.assertTrue((log["simulate_commit"] == head).all() and log["forecast_commit"].notna().all())
        self.assertEqual(log["forecast_file"].iloc[1], "results/forecasts/naive_yday_chat_fold1_lead10.csv")

    def test_margin_is_tuned_at_the_new_target(self):
        self.phase()
        with patch.object(simulator, "tune_margin", wraps=simulator.tune_margin) as tune, \
                patch.object(simulator, "simulate", wraps=simulator.simulate) as sim_call:
            self.resim(0.005, versions="lgbm", extra=["--capacity-scale", "2"])
        self.assertEqual(tune.call_args.args, ("chat", 1, "lgbm", 10, "constant", 2.0, 0.005))
        self.assertEqual(sim_call.call_args.args[5:], (2.0, 0.005))

    def test_no_forecast_or_energy_file_written_and_no_refit(self):
        self.phase()
        before = self.snapshot()
        with patch.object(runner, "load_module", side_effect=AssertionError("model loaded")), \
                patch.object(runner, "run_group", side_effect=AssertionError("refit")), \
                patch.object(runner, "write_new", side_effect=AssertionError("forecast/energy write")), \
                patch.object(runner, "write_meta", side_effect=AssertionError("meta write")):
            self.resim(0.02)
        after = self.snapshot()
        kept = {k: v for k, v in after.items() if k.startswith(("forecasts/", "energy/"))}
        self.assertEqual(kept, {k: v for k, v in before.items() if k.startswith(("forecasts/", "energy/"))})
        self.assertEqual(set(after) - set(before), {"resimulations.csv"})

    def test_target_already_written_is_refused_before_writing(self):
        self.phase()
        before = self.snapshot()
        with self.assertRaisesRegex(SystemExit, "Already written in runs.csv"):
            self.resim(0.01)                                          # the runner's own target
        self.assertEqual(self.snapshot(), before)
        self.resim(0.02, versions="lgbm")
        before = self.snapshot()
        with self.assertRaisesRegex(SystemExit, "lgbm_chat_f1_L10_c1.0_t0.02"):
            self.resim(0.02, versions="naive_yday,lgbm")              # one new, one repeated: neither written
        self.assertEqual(self.snapshot(), before)

    def test_provenance_failures_are_refused_before_writing(self):
        self.phase()

        def edit_csv():
            f = self.root / "results/forecasts/lgbm_chat_fold1_lead10.csv"
            df = pd.read_csv(f)
            df.loc[0, "point_tokens"] = 1.0
            f.unlink()
            df.to_csv(f, index=False)

        def drop_record():
            runner.meta_path(self.root / "results/forecasts/naive_yday_chat_fold1_lead10.csv").unlink()

        def write(rel, text="X = 1\n"):
            def change():
                p = self.root / rel
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text(p.read_text(encoding="utf-8") + text if p.exists() else text, encoding="utf-8")
            return change

        cases = [(edit_csv, "lgbm", "changed after the runner wrote it"),
                 (drop_record, "control_hod", "no provenance record"),
                 (write("data/processed/folds.csv", "\n"), "lgbm", "simulation inputs changed"),
                 (write("params.yaml", "# note\n"), "lgbm", "simulation inputs changed"),
                 (write("src/simulator.py"), "control_hod", "simulation inputs changed")]
        for change, versions, message in cases:
            with self.subTest(message):
                self.git("reset", "-q", "--hard")
                change()
                self.commit_results()
                before = self.snapshot()
                with self.assertRaisesRegex(SystemExit, message):
                    self.resim(0.02, versions=versions)
                self.assertEqual(self.snapshot(), before)
                self.git("reset", "-q", "--hard", "HEAD~1")

    def test_change_outside_guarded_paths_is_accepted_and_logged(self):
        # R103 repair: code or docs other than data/processed, params.yaml and src/simulator.py may differ.
        self.phase()
        (self.root / "notes.md").write_text("doc\n", encoding="utf-8")
        (self.root / "src").mkdir()
        (self.root / "src/resimulate.py").write_text("X = 1\n", encoding="utf-8")
        self.commit_results()
        self.resim(0.02, versions="lgbm")
        log = pd.read_csv(self.root / resimulate.LOG_FILE)
        self.assertEqual(log["changed_paths"].iloc[0], "notes.md;src/resimulate.py")
        self.assertNotEqual(log["forecast_commit"].iloc[0], log["simulate_commit"].iloc[0])

    def test_runner_twin_rule_unchanged(self):
        # The narrowed check is for re-simulation only: the runner's q99 twin still needs the same code tree.
        self.phase()
        (self.root / "notes.md").write_text("doc\n", encoding="utf-8")
        self.commit_results()
        head = self.git("rev-parse", "HEAD").stdout.strip()
        with self.assertRaisesRegex(SystemExit, "differ from the current commit"):
            runner.check_twin(self.root, "lgbm", "chat", 1, 10, head, False)

    def test_failed_simulate_rolls_back_its_log_row(self):
        self.phase()
        with patch.object(simulator, "simulate", side_effect=RuntimeError("block write failed")):
            with self.assertRaisesRegex(RuntimeError, "block write failed"):
                self.resim(0.02, versions="lgbm")
        self.assertEqual(len(pd.read_csv(self.root / resimulate.LOG_FILE)) if
                         (self.root / resimulate.LOG_FILE).stat().st_size else 0, 0)
        self.resim(0.02, versions="lgbm")                               # nothing left behind blocks a rerun
        self.assertEqual(len(pd.read_csv(self.root / resimulate.LOG_FILE)), 1)

    def test_duplicate_only_in_blocks_or_log_is_refused(self):
        rid = resimulate.run_id("lgbm", "chat", 1, 10, 1.0, 0.02)
        for name, columns in (("runs_blocks.csv", simulator.BLOCK_COLUMNS),
                              ("resimulations.csv", resimulate.LOG_COLUMNS)):
            with self.subTest(name):
                self.tearDown()                                         # a fresh repository per file
                self.setUp()
                self.phase()
                simulator._append_run(self.root / "results" / name, {c: "" for c in columns} | {"run_id": rid},
                                      columns)
                before = self.snapshot()
                with self.assertRaisesRegex(SystemExit, f"Already written in {name}"):
                    self.resim(0.02, versions="naive_yday,lgbm")
                self.assertEqual(self.snapshot(), before)

    def test_debug_forecasts_are_refused(self):
        self.run_runner("naive_yday", {"stat": tr.FakeModule(["naive_yday"])}, extra=["--allow-missing-energy"])
        self.commit_results()
        with self.assertRaisesRegex(SystemExit, "DEBUG run"):
            self.resim(0.02, versions="naive_yday")

    def test_bad_arguments_refused_before_anything(self):
        self.phase()
        before = self.snapshot()
        for args in (dict(target=1.5), dict(target=0), dict(target=0.02, versions="ets_x"),
                     dict(target=0.02, extra=["--capacity-scale", "0"])):
            with self.subTest(**{k: str(v) for k, v in args.items()}), self.assertRaises(SystemExit):
                self.resim(args["target"], versions=args.get("versions", "lgbm"), extra=args.get("extra", ()))
        self.assertEqual(self.snapshot(), before)

    def test_dirty_tree_is_refused(self):
        self.phase()
        (self.root / "stray.py").write_text("X = 1\n", encoding="utf-8")
        with self.assertRaisesRegex(RuntimeError, "Uncommitted changes"):
            self.resim(0.02, versions="lgbm")
        self.assertFalse((self.root / resimulate.LOG_FILE).exists())


if __name__ == "__main__":
    unittest.main()
