"""What this file is for: the hourly output of protocol amendment v0.6 §5.3 (approved D91, V3): for each listed
runs.csv row it reloads the saved forecast and the test-day demand, applies the row's recorded margin through the
unchanged simulator.interval_metrics, and appends 24 rows to results/runs_hourly.csv. It stops, writing nothing,
if the hourly sums differ from the daily row (short minutes and spare server-intervals exactly, kWh within 1e-9).
New (30 Nov 2026, David's AI): first version. 30 Nov evening (D1 verification N1-N4): BurstGPT hours are labelled
'dNNN-HH' as f1_analysis.py reads them, servers-on hours are checked against the day, docstring lists every input. src/simulator.py is not edited (V3), so the re-simulation guard
(GUARDED in resimulate.py, R103) still accepts the saved forecasts. Tested on made-up data only; it has not been
run on Azure data.

Guarantees, all checked for every listed run before anything is written:
- reads only: runs.csv, the saved forecast and its meta.json (through the same provenance check as resimulate,
  R68/R103), data/processed (demand, folds.csv, manifest.json) and params.yaml; writes only results/runs_hourly.csv,
  in one append (an I/O error part-way through that append is not rolled back, as for runs_blocks.csv, R99);
- the tree is clean outside results/ (R07) and nothing in GUARDED (data/processed, params.yaml, src/simulator.py)
  differs between the run row's recorded code_commit and now, so the row is recomputed from the same inputs;
- the recomputed run_id, test day and demand measure equal the row's; a run_id listed twice, missing from runs.csv,
  present more than once there, or already in runs_hourly.csv is refused (append-only);
- hourly sums equal the daily row: short minutes = short_minute_pct x 1,440 and spare server-intervals =
  spare_server_hours x 12, both exactly; idle_kwh within 1e-9 kWh; otherwise stop (v0.6 §8 stop rule).
It prints run_ids and row counts only, never an energy or spare-server value.

From cloud-forecasting/, with the runs committed:

    python -m src.hourly --run-ids lgbm_chat_f1_L10_c0.1_t0.01,naive_yday_chat_f1_L10_c0.1_t0.01
"""
from __future__ import annotations

import argparse
import csv
import json
import math

import numpy as np
import pandas as pd

from . import resimulate, simulator

OUT_FILE = "results/runs_hourly.csv"
HOURLY_COLUMNS = ["run_id", "hour_start", "clock", "servers_on_hours", "spare_server_hours", "short_minutes",
                  "idle_kwh"]
KWH_TOLERANCE = 1e-9          # v0.6 §5.3: kWh sums within 1e-9 kWh of the daily row
INTEGRAL_TOLERANCE = 1e-6     # a daily value read from CSV must be this close to a whole count to be one
DAY_MINUTES = 288 * 5


def clock_of(series: str) -> str:
    """v0.6 §5.3: 'utc' for Azure series, 'trace' for BurstGPT (the trace's own clock, zone not named). BurstGPT's
    series is named `burstgpt` (D88); names that extend it (e.g. a superposition check) also use the trace clock."""
    return "trace" if series.startswith("burstgpt") else "utc"


def trace_day0(series: str):
    """Day 0 of a BurstGPT trace: the first interval's calendar date in data/processed/<series>_5min.csv (the
    conversion places trace second 0 at midnight of a stand-in date, D2), so trace day NNN = date - day 0."""
    path = simulator.ROOT / f"data/processed/{series}_5min.csv"
    with path.open(newline="", encoding="utf-8") as stream:
        first = next(csv.DictReader(stream), None)
    if first is None:
        raise SystemExit(f"{path} is empty; cannot number trace days; nothing written")
    return simulator._times(pd.Series([first["interval_start_utc"]]), "Trace start")[0].normalize()


def hour_label(start, clock: str, day0=None) -> str:
    """hour_start as f1_analysis.py reads it: ISO 'YYYY-MM-DDTHH:00:00Z' (utc) or 'dNNN-HH' (trace day from 0)."""
    if clock == "utc":
        return start.strftime("%Y-%m-%dT%H:%M:%SZ")
    return f"d{(start.normalize() - day0).days:03d}-{start.hour:02d}"


def _whole(value: float, label: str, run: str) -> int:
    n = round(value)
    if not math.isfinite(value) or abs(value - n) > INTEGRAL_TOLERANCE:
        raise SystemExit(f"{run}: the daily {label} in runs.csv is not a whole count; stop, nothing written")
    return int(n)


def daily_rows(root, run_ids: list[str]) -> dict[str, dict]:
    """The runs.csv row of each listed run_id; refuses a schema change, a missing or repeated run_id."""
    path = root / "results/runs.csv"
    if not path.exists():
        raise SystemExit(f"{path} does not exist; nothing written")
    with path.open(newline="", encoding="utf-8") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != simulator.RUN_COLUMNS:
            raise SystemExit("runs.csv schema differs from simulator.RUN_COLUMNS; nothing written")
        found: dict[str, list[dict]] = {r: [] for r in run_ids}
        for row in reader:
            if row["run_id"] in found:
                found[row["run_id"]].append(row)
    missing = sorted(r for r, rows in found.items() if not rows)
    repeated = sorted(r for r, rows in found.items() if len(rows) > 1)
    if missing or repeated:
        raise SystemExit(f"runs.csv: missing {missing}, repeated {repeated}; nothing written")
    return {r: rows[0] for r, rows in found.items()}


def hourly_rows(row: dict, params: dict) -> list[dict]:
    """Recompute one run's test day from its recorded margin and return its 24 hourly rows (checked)."""
    run = row["run_id"]
    series, version = row["series"], row["version"]
    fold, lead, scale = int(row["fold"]), int(row["lead_min"]), float(row["capacity_scale"])
    if row["demand_measure"] != params["measure"]:
        raise SystemExit(f"{run}: demand measure differs from params.yaml; nothing written")
    expected_id = resimulate.run_id(version, series, fold, lead, scale, float(row["shortage_target"]))
    if expected_id != run:
        raise SystemExit(f"{run}: fields give run_id {expected_id}; nothing written")
    days, five, minutes, forecasts, chosen = simulator._day_inputs(series, fold, version, lead, "test_day", params)
    if days["test_day"].date().isoformat() != row["test_day"]:
        raise SystemExit(f"{run}: test day differs from folds.csv; nothing written")
    margin = np.asarray(json.loads(row["margin"]), dtype=float)
    if version == "control_hod":                      # same application as simulator.simulate
        if margin.shape != (24,):
            raise SystemExit(f"{run}: control_hod needs 24 margins; nothing written")
        applied = margin[five.index.hour]
    else:
        if margin.ndim != 0:
            raise SystemExit(f"{run}: a scalar margin is needed; nothing written")
        applied = float(margin)
    idle_kw = params["idle_kw"]
    m = simulator.interval_metrics(forecasts[chosen].to_numpy(), minutes, applied,
                                   params["capacity"] * scale, idle_kw)

    hours = five.index.hour
    clock, out = clock_of(series), []
    day0 = trace_day0(series) if clock == "trace" else None
    for h in range(24):
        mask = hours == h
        if mask.sum() != 12:
            raise SystemExit(f"{run}: hour {h} has {int(mask.sum())} intervals, not 12; nothing written")
        start = five.index[mask][0]
        out.append({"run_id": run,
                    "hour_start": hour_label(start, clock, day0),
                    "clock": clock,
                    "servers_on_hours": float(m["servers_on"][mask].sum() / 12),
                    "spare_server_hours": float(m["spare_servers"][mask].sum() / 12),
                    "short_minutes": int(m["short_by_interval"][mask].sum()),
                    "idle_kwh": float(m["spare_servers"][mask].sum() / 12) * float(idle_kw)})

    # v0.6 §5.3 / §8 stop rule: hourly sums equal the daily row.
    short_day = _whole(float(row["short_minute_pct"]) * DAY_MINUTES, "short minutes", run)
    spare_day = _whole(float(row["spare_server_hours"]) * 12, "spare server-intervals", run)
    short_sum = sum(r["short_minutes"] for r in out)
    spare_sum = int(sum(int(m["spare_servers"][hours == h].sum()) for h in range(24)))
    on_sum = int(sum(int(m["servers_on"][hours == h].sum()) for h in range(24)))
    if on_sum != int(m["servers_on"].sum()) or abs(math.fsum(r["servers_on_hours"] for r in out) * 12 - on_sum) > 1e-6:
        raise SystemExit(f"{run}: hourly servers-on do not add up to the day; stop, nothing written")   # N3
    kwh_sum = math.fsum(r["idle_kwh"] for r in out)
    if short_sum != short_day or short_sum != m["short_minutes"]:
        raise SystemExit(f"{run}: hourly short minutes do not add up to the daily row; stop, nothing written")
    if spare_sum != spare_day or spare_sum != int(m["spare_servers"].sum()):
        raise SystemExit(f"{run}: hourly spare server-intervals do not add up to the daily row; stop, nothing written")
    if not abs(kwh_sum - float(row["idle_kwh"])) <= KWH_TOLERANCE:
        raise SystemExit(f"{run}: hourly idle_kwh differs from the daily row by more than {KWH_TOLERANCE} kWh; "
                         "stop, nothing written")
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description="Hourly rows for listed runs.csv rows from their recorded margins "
                                             "(protocol v0.6 §5.3); stops if hourly sums differ from the daily row.")
    ap.add_argument("--run-ids", required=True, help="comma-separated run_ids from results/runs.csv")
    a = ap.parse_args(argv)
    run_ids = [r.strip() for r in a.run_ids.split(",") if r.strip()]
    if not run_ids or len(set(run_ids)) != len(run_ids):
        raise SystemExit(f"Empty or repeated run_ids in --run-ids: {a.run_ids}")

    root = simulator.ROOT
    commit = simulator.code_commit(root)                         # R07: clean outside results/, before any work
    out_path = root / OUT_FILE
    taken = sorted(set(run_ids) & simulator._existing_ids(out_path, HOURLY_COLUMNS))
    if taken:
        raise SystemExit(f"Already in {out_path.name}: {taken}; append-only, nothing written")
    rows = daily_rows(root, run_ids)
    params = simulator._params()

    hourly = []
    for run in run_ids:
        row = rows[run]
        recorded = row["code_commit"]
        if not recorded:
            raise SystemExit(f"{run}: runs.csv records no code commit; nothing written")
        if recorded != commit:
            changed = resimulate._diff(root, recorded, commit, list(resimulate.GUARDED))
            if changed:
                raise SystemExit(f"{run} was written at {recorded[:12]}; since then the simulation inputs changed "
                                 f"({'; '.join(changed[:10])}); nothing written (R103)")
        try:                                                     # saved forecast unchanged, not debug (R68)
            resimulate.check_forecast(root, resimulate.source_version(row["version"]), row["series"],
                                      int(row["fold"]), int(row["lead_min"]), commit)
        except SystemExit as exc:
            raise SystemExit(f"{run}: {exc}; nothing written") from exc
        hourly.extend(hourly_rows(row, params))

    simulator._append_run(out_path, hourly, HOURLY_COLUMNS)      # one append for all listed runs
    for run in run_ids:
        print(f"{run}: 24 hourly rows written; sums match the daily row")
    print(f"Commit {OUT_FILE} now.")


if __name__ == "__main__":
    main()
