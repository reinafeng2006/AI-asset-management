"""What this file is for: the re-simulate command (David's area; review R103): re-tunes the margin on the tune day
at another shortage target (or capacity scale) and re-simulates the test day from forecasts the runner already
saved, with no refit and no new model run, for the energy-reliability trade-off curve (decided, D67) and the
comparison at equal achieved reliability (decided, D72: targets 0.5%, 1%, 1.5%, 2%, 3%, 5%). New (13 Nov,
relay leg 12, R103): first version; in the leg's repair round the forecast-commit check is narrowed to the
simulation inputs (GUARDED below) and the log gets a changed_paths column. Relay leg 14: changed paths are read
NUL-separated with rename detection off (R111), a test keeps src/simulator.py free of local imports so GUARDED
stays complete (R112), and --approval must be a decision recorded in project/decisions.md (R113). Tested on
made-up data only; it has not been run on Azure data.

Guarantees (interfaces sections 6-7), all checked before anything is written:
- never refits or forecasts: this module imports no model module and no energy meter; it only reads
  results/forecasts/ through simulator.tune_margin and simulator.simulate;
- never writes forecast or energy files: its only writes are simulate()'s runs.csv and runs_blocks.csv rows
  and one row per run_id in results/resimulations.csv, which records --approval and both commits;
- provenance (check_forecast; narrowed from the runner's twin check R68 for re-simulation only, AI's level-2
  choice in relay leg 12, David may veto): every forecast file read (naive_yday's for control_hod) needs its
  meta.json record, an unchanged SHA-256 and no debug flag, and nothing in GUARDED (data/processed/,
  params.yaml, src/simulator.py) may differ between its recorded commit and the current commit; other paths
  may differ and are listed in the log's changed_paths column; the tree must be clean outside results/ (R07);
  GUARDED is complete only while src/simulator.py imports no local module (a test enforces this, R112);
- --approval must be a decision ID (D<number>) recorded in project/decisions.md at the repository root (R113);
- a run_id (version, series, fold, lead, capacity scale, target) already in runs.csv, runs_blocks.csv or
  resimulations.csv is refused for every requested version before any row is written.
Versions are written one at a time. If a later version fails, the earlier versions' rows stay written and
rerunning the same --versions list is refused as a duplicate, so rerun only the remaining versions.

From cloud-forecasting/, after the runner's forecasts are committed:

    python -m src.resimulate --series chat --fold 1 --lead 10 --versions naive_yday,lgbm \
        --shortage-target 0.02 --approval D72
"""
from __future__ import annotations

import argparse
import json
import math
import re
import subprocess
from pathlib import Path

from . import runner, simulator

LOG_FILE = "results/resimulations.csv"
LOG_COLUMNS = ["run_id", "approval", "forecast_file", "forecast_sha256", "forecast_commit", "forecast_approval",
               "simulate_commit", "changed_paths", "timestamp_utc"]
# Paths (relative to cloud-forecasting/) that must be identical at the forecast's commit and now (R103 repair).
# Complete only while src/simulator.py imports no local module (test_simulator_imports_no_local_module, R112).
GUARDED = ("data/processed", "params.yaml", "src/simulator.py")
# The decision log, found from this file's location (repository root), not from the working directory (R113).
DECISIONS = Path(__file__).resolve().parents[2] / "project" / "decisions.md"


def _diff(root: Path, old: str, new: str, spec: list[str]) -> list[str]:
    # -z: NUL-separated, so paths with spaces or quotes survive; --no-renames: both names of a rename (R111).
    out = subprocess.run(["git", "diff", "-z", "--no-renames", "--name-only", old, new, "--", *spec], cwd=root,
                         text=True, capture_output=True)
    if out.returncode != 0:
        raise SystemExit(f"cannot compare commits {old[:12] or '?'} and {new[:12]}: {out.stderr.strip()}")
    return [p for p in out.stdout.split("\0") if p]


def recorded_decisions(path: Path | None = None) -> set[str]:
    """Decision IDs in the log: entries starting a line with 'D72 — ' and index rows '| D72 |' (R113)."""
    p = DECISIONS if path is None else path
    try:
        text = p.read_text(encoding="utf-8")
    except OSError as exc:
        raise SystemExit(f"cannot read the decision log {p}: {exc}") from exc
    return set(re.findall(r"^(D\d+) —", text, re.M)) | set(re.findall(r"^\|\s*(D\d+)\s*\|", text, re.M))


def check_approval(approval: str, path: Path | None = None) -> str:
    """Refuse (SystemExit) an --approval that is not a decision recorded in project/decisions.md (R113)."""
    if not re.fullmatch(r"D\d+", approval) or approval not in recorded_decisions(path):
        raise SystemExit(f"--approval {approval!r} is not a decision recorded in {DECISIONS if path is None else path}"
                         " (R113); nothing written")
    return approval


def check_forecast(root: Path, version: str, series: str, fold: int, lead: int, commit: str) -> tuple[dict, list]:
    """Provenance of one saved forecast file for re-simulation. Returns (meta record, changed paths).

    Refuses (SystemExit) a file with no record, a CSV changed since it was written, a debug file, or a recorded
    commit at which anything in GUARDED differs from `commit`. Other paths outside results/ may differ; they are
    returned so the log lists them. runner.check_twin (whole-tree rule for the runner's q99 twin) is unchanged."""
    f = runner.forecast_path(root, version, series, fold, lead)
    m = runner.meta_path(f)
    if not f.exists() or not m.exists():
        raise SystemExit(f"{f} has no provenance record {m.name} (R68): only runner-written forecasts are used")
    rec = json.loads(m.read_text(encoding="utf-8"))
    if rec.get("sha256") != runner._sha256(f):
        raise SystemExit(f"{f} changed after the runner wrote it (SHA-256 differs from {m.name}); R68")
    if rec.get("debug"):
        raise SystemExit(f"{f} comes from a DEBUG run (not a result); it cannot be re-simulated (R68)")
    tc = str(rec.get("code_commit") or "")
    if not tc:
        raise SystemExit(f"{m.name} records no code commit (R68)")
    if tc == commit:
        return rec, []
    guarded = _diff(root, tc, commit, list(GUARDED))
    if guarded:
        raise SystemExit(f"{f} was written at commit {tc[:12]}; since then the simulation inputs changed "
                         f"({'; '.join(guarded[:10])}), so it cannot be re-simulated at {commit[:12]} (R103)")
    changed = _diff(root, tc, commit, ["."] + [f":(exclude){x}" for x in simulator.CLEAN_TREE_EXCLUDE])
    return rec, changed


def run_id(version: str, series: str, fold: int, lead: int, capacity_scale: float, target: float) -> str:
    """The run_id simulate() writes (interfaces section 7); a test checks the two agree."""
    return f"{version}_{series}_f{fold}_L{lead}_c{float(capacity_scale)}_t{float(target)}"


def source_version(version: str) -> str:
    """Whose forecast file a version reads: control_hod reads naive_yday's (interfaces section 6)."""
    return "naive_yday" if version == "control_hod" else version


def main(argv=None):
    ap = argparse.ArgumentParser(description="Re-tune the margin and re-simulate the test day from saved "
                                             "forecasts; no refit, no forecast or energy files (R103).")
    ap.add_argument("--series", default="chat")
    ap.add_argument("--fold", type=int, required=True)
    ap.add_argument("--lead", type=int, default=10)
    ap.add_argument("--versions", required=True, help="comma-separated, e.g. naive_yday,lgbm,control_hod")
    ap.add_argument("--shortage-target", type=float, required=True,
                    help="margin-search target in (0, 1), e.g. 0.005 or 0.02 (D67, D72)")
    ap.add_argument("--capacity-scale", type=float, default=1.0)
    ap.add_argument("--approval", required=True, help="decision ID recorded in project/decisions.md that approves "
                                                      "this re-simulation, e.g. D72 (R113)")
    a = ap.parse_args(argv)
    check_approval(a.approval)
    if not 0 < a.shortage_target < 1:
        raise SystemExit(f"--shortage-target must be in (0, 1), got {a.shortage_target}")
    if not math.isfinite(a.capacity_scale) or a.capacity_scale <= 0:
        raise SystemExit(f"--capacity-scale must be positive and finite, got {a.capacity_scale}")
    versions = [v.strip() for v in a.versions.split(",") if v.strip()]
    unknown = sorted(set(versions) - set(runner.ALL_VERSIONS))
    if unknown or not versions or len(set(versions)) != len(versions):
        raise SystemExit(f"Unknown or repeated versions in --versions: {a.versions}")

    root = simulator.ROOT                                         # R32: one tree for reads and writes
    commit = simulator.code_commit(root)                          # R07: refuse a dirty tree before any work
    records = {}
    for v in versions:                                            # provenance, narrowed R68 check (R103)
        src = source_version(v)
        try:
            rec, changed = check_forecast(root, src, a.series, a.fold, a.lead, commit)
        except SystemExit as exc:
            raise SystemExit(f"Re-simulation of {v} refused, nothing written: {exc}") from exc
        records[v] = (runner.forecast_path(root, src, a.series, a.fold, a.lead), rec, changed)

    ids = {v: run_id(v, a.series, a.fold, a.lead, a.capacity_scale, a.shortage_target) for v in versions}
    log_path = root / LOG_FILE
    for path, columns in ((root / "results/runs.csv", simulator.RUN_COLUMNS),
                          (root / "results/runs_blocks.csv", simulator.BLOCK_COLUMNS), (log_path, LOG_COLUMNS)):
        taken = sorted(set(ids.values()) & simulator._existing_ids(path, columns))
        if taken:
            raise SystemExit(f"Already written in {path.name}: {taken}; append-only, nothing written")

    margins = {v: simulator.tune_margin(a.series, a.fold, v, a.lead, runner.margin_mode(v), a.capacity_scale,
                                        a.shortage_target) for v in versions}   # tune day only (T5)
    for v in versions:
        f, rec, changed = records[v]
        entry = {"run_id": ids[v], "approval": a.approval, "forecast_file": f.relative_to(root).as_posix(),
                 "forecast_sha256": rec.get("sha256"), "forecast_commit": rec.get("code_commit"),
                 "forecast_approval": rec.get("approval"), "simulate_commit": commit,
                 "changed_paths": ";".join(changed), "timestamp_utc": runner.utc_now()}
        sizes = simulator._append_run(log_path, entry, LOG_COLUMNS)
        try:
            row = simulator.simulate(a.series, a.fold, v, a.lead, margins[v], a.capacity_scale, a.shortage_target)
        except BaseException:
            simulator._undo_append(log_path, *sizes)              # no log row without its runs.csv row
            raise
        if row["run_id"] != ids[v]:
            raise RuntimeError(f"simulate wrote {row['run_id']}, expected {ids[v]}: check {LOG_FILE} by hand")
        print(f"{v}: re-simulated at shortage_target {row['shortage_target']}; runs.csv row {row['run_id']} written")
    print("Commit results/ now.")


if __name__ == "__main__":
    main()
