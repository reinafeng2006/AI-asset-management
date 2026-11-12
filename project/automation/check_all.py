"""What this file is for: every check that needs no AI judgment, run in one command at the start and end of
each relay leg, so AI tokens are spent only on what a script cannot decide. New (12 Nov 2026, Reina's AI
session): first version. It runs the unit tests, checks file formats against interfaces.md, version
references, the issue register's rules (no self-verification, decisions never closed by an AI) and the
"What this file is for" summary lines.

Run from the repository root:  python project/automation/check_all.py   (exit code 1 if any check fails)
Writes project/automation/last-check.md, which the coordinator reads instead of re-running each check itself.
"""
from __future__ import annotations

import csv
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CF = ROOT / "cloud-forecasting"
REGISTER = CF / "meetings" / "pre-block2-review.md"

DEMAND_COLS = ["interval_start_utc", "requests", "input_tokens", "output_tokens", "demand_tokens"]
FOLD_COLS = ["series", "fold", "train_start", "train_end", "tune_day", "test_day"]
FORECAST_COLS = ["decision_time_utc", "target_start_utc", "horizon_steps", "point_tokens", "q99_tokens"]
ENERGY_REQUIRED = ["version", "series", "fold", "phase", "repeat", "seconds", "kwh", "method", "tool",
                   "hardware", "component", "timestamp_utc"]
STATUSES = {"open", "fixed", "verified", "reopened", "needs decision", "decided", "backlog"}
PEOPLE = ("Reina", "David", "Steven")

results: list[tuple[str, bool, str]] = []


def check(name: str, ok: bool, detail: str = "") -> None:
    results.append((name, ok, detail))


def header(path: Path) -> list[str]:
    with path.open(newline="", encoding="utf-8") as f:
        return next(csv.reader(f), [])


def run_tests() -> None:
    p = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "cloud-forecasting/src/tests"],
                       cwd=ROOT, capture_output=True, text=True)
    tail = (p.stderr or p.stdout).strip().splitlines()
    summary = " / ".join(l for l in tail[-3:] if l.strip())
    check("unit tests", p.returncode == 0, summary)


def file_formats() -> None:
    proc = CF / "data" / "processed"
    for f in sorted(proc.glob("*_[15]min.csv")):
        h = header(f)
        check(f"format {f.relative_to(ROOT)}", h == DEMAND_COLS, "" if h == DEMAND_COLS else f"columns {h}")
    folds = proc / "folds.csv"
    if folds.exists():
        h = header(folds)
        check("format folds.csv", h == FOLD_COLS, "" if h == FOLD_COLS else f"columns {h}")
    for f in sorted((CF / "results" / "forecasts").glob("*.csv")):
        h = header(f)
        check(f"format {f.relative_to(ROOT)}", h == FORECAST_COLS, "" if h == FORECAST_COLS else f"columns {h}")
    for f in sorted((CF / "results" / "energy").glob("*.csv")):
        h = header(f)
        if "version" not in h:          # Steven's Colab check log: a different, older format
            continue
        missing = [c for c in ENERGY_REQUIRED if c not in h]
        check(f"format {f.relative_to(ROOT)}", not missing, f"missing {missing}" if missing else "")


def version_references() -> None:
    text = (CF / "interfaces.md").read_text(encoding="utf-8")
    m = re.search(r"# Interfaces \(draft v([0-9.]+)\)", text)
    current = m.group(1) if m else "?"
    stale = []
    for f in [CF / "protocol.md", ROOT / "project" / "stages" / "step-2-3-contract.yaml"]:
        for ref in re.findall(r"interfaces(?:\.md`?)? v([0-9.]+)", f.read_text(encoding="utf-8")):
            if ref != current:
                stale.append(f"{f.name} cites v{ref}")
    check(f"interface version references (current v{current})", not stale, "; ".join(stale))


def register() -> None:
    if not REGISTER.exists():
        check("issue register", False, "missing")
        return
    rows = [l for l in REGISTER.read_text(encoding="utf-8").splitlines() if re.match(r"\| R\d+ \|", l)]
    problems = []
    for line in rows:
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 9:
            problems.append(f"{cells[0]}: fewer than 9 columns")
            continue
        rid, typ, owner, status, fixed_by, verified_by = cells[0], cells[4], cells[5], cells[6], cells[7], cells[8]
        word = status.split(":")[0].split("(")[0].strip().lower()
        if word not in STATUSES:
            problems.append(f"{rid}: status '{word}' not in the allowed list")
        if typ.lower() == "decision" and word in {"fixed", "verified"}:
            problems.append(f"{rid}: a decision closed as '{word}' (only people decide; use 'decided (D..)')")
        if word == "verified":
            fixers = {p for p in PEOPLE if p in owner}
            verifier = {p for p in PEOPLE if f"{p}'s AI" in verified_by}
            if fixers and verifier and verifier <= fixers and len(fixers) == 1:
                problems.append(f"{rid}: verified by the owner's own AI ({', '.join(verifier)})")
    check(f"issue register rules ({len(rows)} issues)", not problems, "; ".join(problems))


def summary_lines() -> None:
    """The rule (AGENTS.md, Reina, 6 Nov 2026) covers reference files created from 6 Nov on.
    Agent definition files (*/agents/*.md) are exempt: Claude Code needs them to start with frontmatter."""
    log = subprocess.run(["git", "log", "--diff-filter=A", "--since=2026-11-06", "--name-only", "--format="],
                         cwd=ROOT, capture_output=True, text=True).stdout.split()
    added = {l for l in log if l.endswith(".md") and "archive/" not in l and "/README" not in l
             and not l.startswith("README") and "/agents/" not in l}  # agent files start with frontmatter
    missing = []
    for rel in sorted(added):
        f = ROOT / rel
        if f.exists() and not f.read_text(encoding="utf-8").lstrip().startswith("> **What this file is for:**"):
            missing.append(rel)
    check(f"'What this file is for' line on reference files added since 6 Nov ({len(added)})", not missing,
          ", ".join(missing))


def agent_files() -> None:
    """Agent definition files must have frontmatter Claude Code can load (name, description, tools, model)."""
    import yaml
    bad = []
    files = sorted((ROOT / "project" / "automation" / "agents").glob("*.md")) + sorted((ROOT / ".claude" / "agents").glob("*.md"))
    for f in files:
        if f.name == "README.md":
            continue
        text = f.read_text(encoding="utf-8")
        try:
            meta = yaml.safe_load(text.split("---")[1]) if text.startswith("---") else None
            missing = [k for k in ("name", "description", "tools", "model") if not meta or k not in meta]
            if missing:
                bad.append(f"{f.relative_to(ROOT)}: missing {missing}")
        except Exception as e:  # noqa: BLE001
            bad.append(f"{f.relative_to(ROOT)}: frontmatter does not parse ({type(e).__name__})")
    check(f"agent definition frontmatter ({len(files) - sum(1 for f in files if f.name == 'README.md')} files)", not bad, "; ".join(bad))


def archive_age() -> None:
    """Archived rule versions are kept 7 days (D54); older folders should be deleted by the next relay leg."""
    import datetime as dt
    base = ROOT / "project" / "automation" / "archive"
    old = []
    if base.exists():
        today = dt.datetime.now(dt.timezone.utc).date()
        for d in sorted(p for p in base.iterdir() if p.is_dir()):
            try:
                if (today - dt.date.fromisoformat(d.name)).days > 7:
                    old.append(d.name)
            except ValueError:
                old.append(f"{d.name} (not a date)")
    check("archive folders at most 7 days old", not old, "delete: " + ", ".join(old) if old else "")


def main() -> int:
    run_tests()
    file_formats()
    version_references()
    register()
    summary_lines()
    agent_files()
    archive_age()
    failed = [r for r in results if not r[1]]
    out = ["> **What this file is for:** the latest output of `project/automation/check_all.py`, so the coordinator "
           "and the people can see which zero-token checks pass without re-running them. Overwritten on every run.",
           "", f"# Last check: {len(results) - len(failed)} of {len(results)} pass", "",
           "| Check | Result | Detail |", "| --- | --- | --- |"]
    out += [f"| {n} | {'pass' if ok else '**FAIL**'} | {d} |" for n, ok, d in results]
    (ROOT / "project" / "automation" / "last-check.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    for n, ok, d in results:
        print(("PASS " if ok else "FAIL ") + n + (f": {d}" if d and not ok else ""))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
