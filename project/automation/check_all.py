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
    # The rule's date is 6 Nov in the team's local time (UTC-6, as the commits record it): a file added at
    # 18:44 on 5 Nov local (00:44 UTC on 6 Nov), e.g. proposal.md, predates the rule (13 Nov fix).
    log = subprocess.run(["git", "log", "--diff-filter=A", "--since=2026-11-06T00:00:00-06:00", "--name-only",
                          "--format="],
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


def model_spec() -> None:
    """cloud-forecasting/models.md's machine-readable block must match the model code (read with ast, not imported)."""
    import ast
    import yaml
    spec_file = CF / "models.md"
    if not spec_file.exists():
        check("model spec matches code", False, "cloud-forecasting/models.md missing")
        return
    m = re.search(r"```yaml\n(.*?)```", spec_file.read_text(encoding="utf-8").split("## Machine-readable block")[-1], re.S)
    spec = yaml.safe_load(m.group(1)) if m else None
    diffs = []

    def consts(path):
        tree = ast.parse(path.read_text(encoding="utf-8"))
        env, versions = {}, []
        for node in tree.body:
            if isinstance(node, ast.Assign):
                for tgt in node.targets:
                    if isinstance(tgt, ast.Name) and tgt.id == "VERSIONS" and isinstance(node.value, ast.Dict):
                        versions = [k.value for k in node.value.keys if isinstance(k, ast.Constant)]
                    names = [tgt] if isinstance(tgt, ast.Name) else (tgt.elts if isinstance(tgt, ast.Tuple) else [])
                    vals = [node.value] if isinstance(tgt, ast.Name) else (node.value.elts if isinstance(node.value, ast.Tuple) else [])
                    for n, v in zip(names, vals):
                        if isinstance(n, ast.Name):
                            try:
                                env[n.id] = ast.literal_eval(v)
                            except Exception:  # noqa: BLE001
                                if isinstance(v, ast.Call) and getattr(v.func, "id", "") == "dict":
                                    env[n.id] = {kw.arg: (ast.literal_eval(kw.value) if not isinstance(kw.value, ast.Name)
                                                          else env.get(kw.value.id)) for kw in v.keywords}
        return env, versions

    if not spec:
        check("model spec matches code", False, "no machine-readable block in models.md")
        return
    ml_env, ml_versions = consts(ROOT / spec["ml"]["file"])
    for key in ("SEED", "N_LAGS", "QUANTILE", "LGBM_ROUNDS", "NN_HIDDEN", "NN_EPOCHS", "NN_LR"):
        if ml_env.get(key) != spec["ml"][key]:
            diffs.append(f"ml.{key}: spec {spec['ml'][key]} vs code {ml_env.get(key)}")
    for key, val in spec["ml"]["lgbm"].items():
        if ml_env.get("LGBM_PARAMS", {}).get(key) != val:
            diffs.append(f"ml.lgbm.{key}: spec {val} vs code {ml_env.get('LGBM_PARAMS', {}).get(key)}")
    feat = None
    for node in ast.parse((ROOT / spec["ml"]["file"]).read_text(encoding="utf-8")).body:
        if isinstance(node, ast.Assign) and any(getattr(t, "id", "") == "FEATURES" for t in node.targets):
            # Evaluate the list expression with only N_LAGS and range available (repo code, no imports).
            feat = eval(compile(ast.Expression(node.value), "FEATURES", "eval"),
                        {"__builtins__": {}, "range": range}, {"N_LAGS": ml_env.get("N_LAGS")})
    if feat is None or len(feat) != spec["ml"]["n_inputs"]:
        diffs.append(f"ml.n_inputs: spec {spec['ml']['n_inputs']} vs code {None if feat is None else len(feat)} (len(FEATURES))")
    if sorted(ml_versions) != sorted(spec["ml"]["versions"]):
        diffs.append(f"ml versions: spec {spec['ml']['versions']} vs code {ml_versions}")
    ch_path = ROOT / spec["chronos"]["file"]
    ch_env, ch_versions = consts(ch_path)
    for key in ("MODEL_ID", "MODEL_REVISION"):
        if ch_env.get(key) != spec["chronos"][key]:
            diffs.append(f"chronos.{key}: spec {spec['chronos'][key]} vs code {ch_env.get(key)}")
    lv = re.search(r"levels = (\[[^\]]*\])", ch_path.read_text(encoding="utf-8"))
    if not lv or ast.literal_eval(lv.group(1)) != spec["chronos"]["quantile_levels"]:
        diffs.append("chronos quantile levels differ from spec")
    if sorted(ch_versions) != sorted(spec["chronos"]["versions"]):
        diffs.append(f"chronos versions: spec {spec['chronos']['versions']} vs code {ch_versions}")
    stat_path = ROOT / spec["stat"]["file"]
    if stat_path.exists():
        _, st_versions = consts(stat_path)
        if spec["stat"].get("status") == "not written yet":
            diffs.append("stat.py exists but models.md still says 'not written yet'")
        elif sorted(st_versions) != sorted(spec["stat"]["versions"]):
            diffs.append(f"stat versions: spec {spec['stat']['versions']} vs code {st_versions}")
    elif spec["stat"].get("status") != "not written yet":
        diffs.append("models.md says stat.py exists, but it does not")
    sim = (CF / "src" / "simulator.py").read_text(encoding="utf-8")
    if f"np.quantile(values, {spec['control']['hod_shape_quantile']}" not in sim:
        diffs.append("control_hod shape quantile differs from spec")
    sys.path.insert(0, str(CF))
    from src.common import horizon_steps  # light import: pandas only
    if horizon_steps(spec["lead_min"]) != spec["horizon_steps"]:
        diffs.append("horizon_steps differs from spec")
    check("model spec (models.md) matches code", not diffs, "; ".join(diffs))


def md_links() -> None:
    """Every relative markdown link resolves (D57). http(s), mailto and anchor-only links are skipped."""
    bad = []
    for f in sorted(ROOT.rglob("*.md")):
        rel = f.relative_to(ROOT)
        if rel.parts[0] == ".git":
            continue
        for m in re.finditer(r"\]\(([^)\s]+)\)", f.read_text(encoding="utf-8", errors="ignore")):
            link = m.group(1)
            if re.match(r"(https?:|mailto:|#)", link):
                continue
            target = link.split("#")[0]
            if target and not (f.parent / target).resolve().exists():
                bad.append(f"{rel} -> {link}")
    check(f"relative markdown links resolve ({len(bad)} broken)", not bad, "; ".join(bad[:10]))


def main() -> int:
    run_tests()
    file_formats()
    version_references()
    register()
    summary_lines()
    agent_files()
    archive_age()
    model_spec()
    md_links()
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
