"""What this file is for: hand-checkable data and fold checks, without model runs.

New (12 Nov, relay leg 6, R37): the reproduction test rebuilds with the measure and w that the
committed manifest records (weighted, D52), not the input-only default.
"""
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

DATA = Path(__file__).resolve().parents[2] / "data"
spec = importlib.util.spec_from_file_location("prepare_demand", DATA / "prepare_demand.py")
prep = importlib.util.module_from_spec(spec)
spec.loader.exec_module(prep)


class PreparationTests(unittest.TestCase):
    def test_unpinned_source_cannot_claim_archived_provenance(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "conv_1min.csv"
            path.write_text("altered data", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "pinned repository snapshot"):
                prep.check_source(path)

    def test_token_selection_and_conservation(self):
        values = [[1, 3, 2], [1, 1, 0], [0, 0, 0], [1, 2, 1], [1, 4, 3]]
        self.assertEqual([r[-1] for r in prep.add_demand(values)], [3, 1, 0, 2, 4])
        self.assertEqual([r[-1] for r in prep.add_demand(values, "output")], [2, 0, 0, 1, 3])
        weighted = prep.add_demand(values, "weighted", "0.5")
        self.assertEqual([r[-1] for r in weighted], [4, 0, 0, 2, 5])
        self.assertEqual(prep.aggregate(weighted), [[4, 10, 6, 11]])
        for w in (None, "NaN", "-1"):
            with self.assertRaises(ValueError):
                prep.add_demand(values, "weighted", w)

    def test_fold_calendar(self):
        rows = prep.folds()
        self.assertEqual(len(rows), 10)
        self.assertEqual(rows[0], ["chat", 1, "2024-05-12", "2024-05-13", "2024-05-14", "2024-05-15"])
        self.assertEqual(rows[4], ["coding", 1, "2024-05-10", "2024-05-11", "2024-05-12", "2024-05-13"])
        self.assertEqual(rows[-1], ["pool", 2, "2024-05-12", "2024-05-14", "2024-05-15", "2024-05-16"])

    def test_missing_interval_is_not_filled_as_observed_zero(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "summary.csv"
            prep.write_csv(path, ["interval_start_utc", *prep.BASE_COLUMNS],
                           [["2024-05-12T00:00:00Z", 0, 0, 0]])
            with self.assertRaisesRegex(ValueError, "Missing"):
                prep.read_summary(path, "2024-05-12", 1)

    def test_utc_and_complete_windows(self):
        self.assertEqual(prep.iso(prep.stamp("2024-05-12 00:00:00")), "2024-05-12T00:00:00Z")
        with self.assertRaises(ValueError):
            prep.stamp("2024-05-12T00:00:00+01:00")
        with self.assertRaises(ValueError):
            prep.aggregate([[1, 2, 3]])

    def test_archived_outputs_reproduce_byte_for_byte(self):
        # Data integrity/reproduction only: does not forecast, tune or evaluate a model.
        with tempfile.TemporaryDirectory() as directory:
            out = Path(directory)
            manifest = json.loads((DATA / "processed" / "manifest.json").read_text(encoding="utf-8"))
            result = prep.prepare(output=out, measure=manifest["demand_measure"], weight=manifest["w"],
                                  burstgpt=(manifest.get("burstgpt") or {}).get("variant"))
            for entry in result["artifacts"]:
                self.assertEqual((out / entry["path"]).read_bytes(),
                                 (DATA / "processed" / entry["path"]).read_bytes())
            self.assertEqual((out / "manifest.json").read_bytes(),
                             (DATA / "processed" / "manifest.json").read_bytes())

    def test_burstgpt_variant_is_added_only_when_asked(self):
        # Sprint D5 prep (2 Dec): the staged variant is copied byte for byte and its folds appended; input data only.
        staged = DATA / "burstgpt" / "conversation"
        if not (staged / "SHA256SUMS").exists():
            self.skipTest("no staged BurstGPT variant")
        with tempfile.TemporaryDirectory() as directory:
            out = Path(directory)
            result = prep.prepare(output=out, measure="weighted", weight="0.47", burstgpt="conversation")
            for name in ("burstgpt_conv_1min.csv", "burstgpt_conv_5min.csv"):
                self.assertEqual((out / name).read_bytes(), (staged / name).read_bytes())
            folds = (out / "folds.csv").read_text(encoding="utf-8").splitlines()
            self.assertEqual(len(folds) - 1, 10 + 27)
            self.assertEqual(result["burstgpt"]["series"], "burstgpt_conv")
            with self.assertRaises(ValueError):
                prep.prepare(output=out, measure="input", burstgpt="conversation")


if __name__ == "__main__":
    unittest.main()
