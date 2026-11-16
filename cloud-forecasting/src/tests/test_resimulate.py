"""What this file is for: synthetic checks of the re-simulate command (src/resimulate.py; review R103, D67, D72):
rows at a new shortage target appear with that target and four block rows, the approval and both commits are
logged, a target already written is refused before anything is written, forecast and energy files are never
written or changed, nothing is refit, and a forecast file failing the provenance check (R68) is refused.
New (13 Nov, relay leg 12). Repair round: a change in data/processed, params.yaml or src/simulator.py since the
forecast's commit is refused and a change elsewhere is accepted and logged in changed_paths (the runner's twin
rule is unchanged); a failed simulate removes its log row; a duplicate only in runs_blocks.csv or only in
resimulations.csv is refused. Relay leg 14: changed paths with spaces, quotes or renames are logged whole and
under both names (R111); src/simulator.py must import no local module, so the guarded set stays complete (R112);
an --approval that is not a decision in project/decisions.md is refused, D72 is accepted, from any working
directory (R113). Uses the runner tests' fake module and made-up demand in a temporary git repository; no Azure
data, no model run."""
import ast
import hashlib
import os
import tempfile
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
                         "--shortage-target", str(target), "--approval", "D72", *extra])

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
        self.assertTrue((log["approval"] == "D72").all())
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

    def test_changed_paths_with_spaces_quotes_and_renames_are_logged_whole(self):
        # R111: NUL-separated diff with rename detection off, so each path is whole and a rename gives both names.
        (self.root / "old name.md").write_text("a fairly long document line\n" * 20, encoding="utf-8")
        self.commit_results()
        self.phase()
        self.git("mv", "old name.md", "new name.md")
        (self.root / 'say "hi".md').write_text("doc\n", encoding="utf-8")
        self.commit_results()
        self.resim(0.02, versions="lgbm")
        log = pd.read_csv(self.root / resimulate.LOG_FILE)
        self.assertEqual(sorted(log["changed_paths"].iloc[0].split(";")),
                         sorted(["new name.md", "old name.md", 'say "hi".md']))

    def test_simulator_imports_no_local_module(self):
        # R112: GUARDED lists src/simulator.py alone; a local import would be a simulation input it does not guard.
        src = Path(resimulate.__file__).resolve().parent
        local = {p.stem for p in src.glob("*.py")} | {p.name for p in src.iterdir() if p.is_dir()} | {"src"}
        found = []
        for node in ast.walk(ast.parse((src / "simulator.py").read_text(encoding="utf-8"))):
            if isinstance(node, ast.ImportFrom) and (node.level or (node.module or "").split(".")[0] in local):
                found.append(ast.unparse(node))
            elif isinstance(node, ast.Import):
                found += [f"import {n.name}" for n in node.names if n.name.split(".")[0] in local]
        self.assertEqual(found, [], "src/simulator.py imports a local module: add it to resimulate.GUARDED")

    def test_unrecorded_approval_is_refused_before_anything(self):
        # R113 (level 2): --approval must be a decision recorded in project/decisions.md.
        self.phase()
        before = self.snapshot()
        for bad in ("D-TEST", "D99999", "approved by David", "d72", "D72 "):
            with self.subTest(bad), patch.object(simulator, "code_commit") as commit, \
                    self.assertRaisesRegex(SystemExit, "not a decision recorded"):
                resimulate.main(["--series", "chat", "--fold", "1", "--versions", "lgbm",
                                 "--shortage-target", "0.02", "--approval", bad])
            commit.assert_not_called()
        self.assertEqual(self.snapshot(), before)

    def test_decision_log_is_found_from_the_repository_root(self):
        # R113: the path does not depend on the working directory; D72 is in the real log.
        self.assertEqual(resimulate.DECISIONS, Path(__file__).resolve().parents[3] / "project" / "decisions.md")
        here = os.getcwd()
        with tempfile.TemporaryDirectory() as other:
            os.chdir(other)
            try:
                self.assertEqual(resimulate.check_approval("D72"), "D72")
                self.assertIn("D70", resimulate.recorded_decisions())
            finally:
                os.chdir(here)

    def test_recorded_decisions_reads_entries_and_index_rows(self):
        # R113, made-up log: 'D5 — ' entries and '| D6 |' index rows count; mentions inside text do not.
        with tempfile.TemporaryDirectory() as d:
            log = Path(d) / "decisions.md"
            log.write_text("| D6 | 1 Nov | index row |\nD5 — 2026-11-01. text that mentions D7.\n", encoding="utf-8")
            self.assertEqual(resimulate.recorded_decisions(log), {"D5", "D6"})
            self.assertEqual(resimulate.check_approval("D6", log), "D6")
            with self.assertRaisesRegex(SystemExit, "not a decision recorded"):
                resimulate.check_approval("D7", log)
            with self.assertRaisesRegex(SystemExit, "cannot read the decision log"):
                resimulate.check_approval("D5", Path(d) / "missing.md")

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
