"""What this file is for: deterministic capacity accounting and margin tuning.

Implements draft interfaces v0.7 sections 6-7, with the margin search decided in
D52 (D-M7, David's v0.5 proposal): grid n * step anchored at 0, searched over [-U, U] with
U = 5 * max 1-min demand + max(0, -min planned base), so c = U never has a short
minute. New (review round 2, 12 Nov): demand_measure weighted reads
capacity_tps_weighted (R02), and simulate() refuses to write a row unless
cloud-forecasting/ is clean apart from results/ (R07, interfaces v0.6 section 7). New (relay
leg 5): tune_margin takes capacity_scale and tunes at the scaled capacity (D52, R45);
runs.csv gets fractional_spare_server_hours as a check on whole spare servers (D52,
D-M10, R46); flagged assume-unchanged/skip-worktree files count as dirty (R31). New (12 Nov,
relay leg 6): a weighted-demand manifest whose w differs from params.yaml w (exact decimal) is
refused with both values in the error (R69). New (13 Nov, relay leg 9): tune_margin and simulate take
shortage_target (default params.yaml shortage_target) for the energy-reliability trade-off curve, and runs.csv
records it in a shortage_target column, also in run_id (decided, D67; R85); simulate also writes four rows per run
to results/runs_blocks.csv, one per 6-hour UTC block, whose sums equal the daily totals (D65 item 1; R80).
New (13 Nov, relay leg 10, R97): simulate writes the runs.csv row first and the block rows second; if the
block write fails, the runs.csv row just appended is removed again. A block write that fails part-way can still
leave some block rows in runs_blocks.csv; a rerun with the same run_id is then refused until they are removed by
hand (R99). New (13 Nov, relay leg 10, R101): if another writer holds the lock during that undo, the error says
the runs.csv row was not rolled back and must be checked by hand; the original block-write error stays in the
traceback (R102).
No model is trained here: callers supply saved forecasts. Real runs still
require approval. HOD quantiles use linear interpolation. Neither convention is a
research result.
"""
from __future__ import annotations

import csv
import json
import math
import re
import subprocess
from datetime import datetime, timezone
from decimal import Decimal, ROUND_HALF_EVEN
from pathlib import Path

import numpy as np
import pandas as pd
import yaml

ROOT = Path(__file__).resolve().parents[1]
Margin = float | list[float]
DEMAND_COLUMNS = ["interval_start_utc", "requests", "input_tokens", "output_tokens", "demand_tokens"]
RUN_COLUMNS = ["run_id", "series", "version", "fold", "test_day", "lead_min", "goal",
               "capacity_scale", "shortage_target", "demand_measure", "margin", "short_minute_pct",
               "spare_server_hours", "fractional_spare_server_hours", "idle_kwh", "forecast_wape", "params_status",
               "code_commit", "run_timestamp_utc"]
# D65 item 1 (R80): per-block results, four fixed 6-hour UTC blocks of each test day, in results/runs_blocks.csv.
BLOCK_HOURS = 6
BLOCK_COLUMNS = ["run_id", "series", "version", "fold", "test_day", "lead_min", "goal", "capacity_scale",
                 "shortage_target", "demand_measure", "block_utc", "block_start_utc", "block_minutes",
                 "short_minutes", "short_minute_share", "spare_server_hours", "fractional_spare_server_hours",
                 "idle_kwh", "params_status", "code_commit", "run_timestamp_utc"]
CAPACITY_KEY = {"input": "capacity_tps_input", "output": "capacity_tps_output",
                "weighted": "capacity_tps_weighted"}
# Paths (relative to cloud-forecasting/) that may differ from HEAD when a row is written:
# results/ holds the outputs themselves (interfaces section 7, v0.6; review R07).
CLEAN_TREE_EXCLUDE = ("results",)


def _finite(values, label, nonnegative=False):
    a = np.asarray(values, dtype=float)
    if not np.isfinite(a).all() or (nonnegative and (a < 0).any()):
        raise ValueError(f"{label} must be finite" + (" and nonnegative" if nonnegative else ""))
    return a


def _positive(value, label):
    value = float(value)
    if not math.isfinite(value) or value <= 0:
        raise ValueError(f"{label} must be positive and finite")
    return value


def interval_metrics(forecast, minute_demand, margin, capacity_tps, idle_kw=0.0):
    """Pure accounting: N forecasts and N x 5 minute demands (tokens).

    short_minute_pct is a FRACTION, as specified by interfaces v0.3, despite
    its historical name. Zero total actual demand gives undefined WAPE (None).
    """
    capacity = _positive(capacity_tps, "capacity_tps")
    idle = float(_finite(idle_kw, "idle_kw", True))
    f = _finite(forecast, "forecast")
    m = _finite(minute_demand, "minute_demand", True)
    if f.ndim != 1 or not len(f) or m.shape != (len(f), 5):
        raise ValueError("Expected N forecasts and N x 5 minute demands")
    extra = _finite(margin, "margin")
    if extra.ndim > 1 or (extra.ndim == 1 and extra.shape != f.shape):
        raise ValueError("Margin must be scalar or one value per interval")
    servers = np.ceil(np.maximum(f + extra, 0) / (capacity * 300))
    actual = m.sum(axis=1)
    short = m > capacity * 60 * servers[:, None]
    spare = np.maximum(servers - np.ceil(actual / (capacity * 300)), 0)
    hours = float(spare.sum() / 12)
    # D52 (D-M10): whole spare servers are the headline; unused capacity without
    # rounding the need up to whole servers is a check (interfaces sections 6-7, v0.7).
    fractional = np.maximum(servers - actual / (capacity * 300), 0)
    return {"servers_on": servers, "short_minutes": int(short.sum()),
            "short_by_interval": short.sum(axis=1), "fractional_spare_servers": fractional,
            "short_minute_pct": float(short.mean()), "spare_servers": spare,
            "spare_server_hours": hours, "fractional_spare_server_hours": float(fractional.sum() / 12),
            "idle_kwh": hours * idle,
            "forecast_wape": float(np.abs(f - actual).sum() / actual.sum()) if actual.sum() else None}


def search_margin(forecast, minute_demand, capacity_tps, shortage_target=0.01, shape=0.0):
    """Return the smallest feasible grid value by integer bisection (interfaces v0.5 proposal).

    Grid: c = n * step, step = 1/100 server-interval, anchored at 0 so the result
    does not depend on U. Searched from the smallest grid value >= -U up to the
    smallest grid value >= U, where U = 5 * max 1-min demand + max(0, -min(base))
    and base = forecast + shape. At c >= U every interval plans at least 5 * max
    1-min demand, so each minute's capacity covers the busiest minute and no
    minute is short: the top of the range is always feasible.
    N x 5 fixtures are allowed here; public tune_margin requires a full day.
    """
    capacity = _positive(capacity_tps, "capacity_tps")
    target = float(shortage_target)
    if not math.isfinite(target) or not 0 <= target < 1:
        raise ValueError("shortage_target must be in [0, 1)")
    # Validate shapes and values even when an endpoint would already pass.
    interval_metrics(forecast, minute_demand, shape, capacity)
    demand = np.asarray(minute_demand, dtype=float)
    base = np.asarray(forecast, dtype=float) + np.asarray(shape, dtype=float)
    upper = 5 * float(demand.max()) + max(0.0, -float(base.min()))
    step = capacity * 300 * 0.01
    first, last = math.ceil(-upper / step), math.ceil(upper / step)
    allowed = math.floor(target * demand.size)

    def passes(n):
        result = interval_metrics(forecast, demand, np.asarray(shape) + n * step, capacity)
        return result["short_minutes"] <= allowed

    if not passes(last):
        # Cannot happen by construction; kept as a guard (protocol section 9 pause trigger).
        raise ValueError("Margin U is infeasible; stop run and report (interfaces section 6)")
    lo, hi = first, last
    while lo < hi:
        mid = (lo + hi) // 2
        if passes(mid):
            hi = mid
        else:
            lo = mid + 1
    return float(lo * step)


def hour_of_day_shape(training):
    """24 linear 99th percentiles of training-only copy-yesterday errors.

    training is a UTC DatetimeIndex Series of consecutive 5-minute demand.
    No values outside the passed training slice are consulted.
    """
    if not isinstance(training.index, pd.DatetimeIndex) or str(training.index.tz) != "UTC":
        raise ValueError("Training index must be UTC")
    _finite(training.to_numpy(), "training demand", True)
    if training.index.has_duplicates or not training.index.is_monotonic_increasing:
        raise ValueError("Training timestamps must be ordered and unique")
    if len(training) < 576 or not (training.index.to_series().diff().dropna() == pd.Timedelta(minutes=5)).all():
        raise ValueError("HOD shape needs at least two continuous training days")
    yesterday = training.reindex(training.index - pd.Timedelta(days=1)).to_numpy()
    errors = training.to_numpy() - yesterday
    shape = []
    for hour in range(24):
        values = errors[(training.index.hour == hour) & np.isfinite(errors)]
        if not len(values):
            raise ValueError(f"No training-only errors for UTC hour {hour}")
        shape.append(float(np.quantile(values, 0.99, method="linear")))
    return shape


def _target(value):
    target = float(value)
    if not math.isfinite(target) or not 0 < target < 1:
        raise ValueError("shortage_target must be in (0, 1)")
    return target


def block_metrics(metrics, starts, idle_kw):
    """Split interval_metrics output into four 6-hour UTC blocks (D65 item 1; review R80).

    starts: the UTC start of each 5-min interval of one full test day. Each block's sums
    add up exactly to the daily totals in interval_metrics (same per-interval values)."""
    starts = pd.DatetimeIndex(starts)
    if len(starts) != len(metrics["spare_servers"]) or str(starts.tz) != "UTC":
        raise ValueError("Block split needs one UTC start per interval")
    block = starts.hour // BLOCK_HOURS
    out = []
    for b in range(24 // BLOCK_HOURS):
        mask = block == b
        if not mask.any():
            raise ValueError("Block split needs a full day with every block present")
        hours = float(metrics["spare_servers"][mask].sum() / 12)
        minutes = int(mask.sum()) * 5
        short = int(metrics["short_by_interval"][mask].sum())
        out.append({"block_utc": f"{b * BLOCK_HOURS:02d}-{(b + 1) * BLOCK_HOURS:02d}",
                    "block_start_utc": starts[mask][0].strftime("%Y-%m-%dT%H:%M:%SZ"),
                    "block_minutes": minutes, "short_minutes": short, "short_minute_share": short / minutes,
                    "spare_server_hours": hours,
                    "fractional_spare_server_hours": float(metrics["fractional_spare_servers"][mask].sum() / 12),
                    "idle_kwh": hours * float(idle_kw)})
    return out


def _identifier(value):
    if not isinstance(value, str) or not re.fullmatch(r"[a-zA-Z0-9_.-]+", value):
        raise ValueError("Invalid series/version identifier")
    return value


def _params():
    path = ROOT / "params.yaml"
    if not path.exists():
        raise FileNotFoundError("Steven's params.yaml is missing; supply explicitly labelled placeholders for checks")
    p = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(p, dict):
        raise ValueError("params.yaml must contain a mapping")
    measure = p.get("demand_measure", "input")
    if measure not in {"input", "output", "weighted"}:
        raise ValueError("Invalid demand_measure")
    manifest = json.loads((ROOT / "data/processed/manifest.json").read_text(encoding="utf-8"))
    if manifest.get("demand_measure") != measure:
        raise ValueError("Processed manifest demand_measure differs from params; rebuild data")
    # interfaces section 3 (v0.7, decided D52, D-IN5; review R02-R03): weighted demand is in
    # output-equivalent tokens, so it needs capacity_tps_weighted, never capacity_tps_input.
    key = CAPACITY_KEY[measure]
    used = [key, "idle_kw"] + (["w"] if measure == "weighted" else [])
    levels = {"verified": 0, "estimate": 1, "placeholder": 2}
    statuses = []
    for name in used:
        entry = p.get(name)
        if not isinstance(entry, dict) or entry.get("value") is None or entry.get("status") not in levels:
            raise ValueError(f"{name} needs an explicit value and verified/estimate/placeholder status")
        _finite(entry["value"], name, True)
        if entry["status"] != "placeholder" and not entry.get("source"):
            raise ValueError(f"{name} needs provenance before being labelled {entry['status']}")
        statuses.append(entry["status"])
    if measure == "weighted":
        # R69: exact decimal comparison, so stale processed data from another w never passes
        if manifest.get("w") is None or Decimal(str(manifest["w"])) != Decimal(str(p["w"]["value"])):
            raise ValueError(f"Processed manifest w ({manifest.get('w')}) differs from params.yaml w "
                             f"({p['w']['value']}); rebuild data for this w")
        if manifest.get("rounding") != "half-even per service-minute; sum minutes and services":
            raise ValueError("Unsupported weighted rounding convention in processed manifest")
    return {"capacity": _positive(p[key]["value"], key), "idle_kw": float(p["idle_kw"]["value"]),
            "measure": measure, "w": float(p["w"]["value"]) if measure == "weighted" else None,
            "target": float(p.get("shortage_target", 0.01)), "status": max(statuses, key=levels.get)}


def _fold(series, fold):
    _identifier(series)
    if isinstance(fold, bool) or not isinstance(fold, int) or fold < 1:
        raise ValueError("fold must be a positive integer")
    rows = pd.read_csv(ROOT / "data/processed/folds.csv")
    rows = rows[(rows["series"] == series) & (rows["fold"] == fold)]
    if len(rows) != 1:
        raise ValueError("Expected exactly one matching fold")
    days = {k: pd.Timestamp(rows.iloc[0][k], tz="UTC") for k in ("train_start", "train_end", "tune_day", "test_day")}
    if any(d != d.normalize() for d in days.values()) or not (days["train_start"] <= days["train_end"] < days["tune_day"] < days["test_day"]):
        raise ValueError("Invalid chronological fold boundaries")
    if days["train_end"] + pd.Timedelta(days=1) != days["tune_day"] or days["tune_day"] + pd.Timedelta(days=1) != days["test_day"]:
        raise ValueError("Training, tune and test days must be consecutive")
    return days


def _times(column, label):
    if not column.astype(str).str.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z").all():
        raise ValueError(f"{label} requires ISO UTC timestamps ending in Z")
    times = pd.DatetimeIndex(pd.to_datetime(column, utc=True))
    if times.has_duplicates or not times.is_monotonic_increasing:
        raise ValueError(f"{label} must be ordered and unique")
    return times


def _demand(series, resolution, start, end, params):
    df = pd.read_csv(ROOT / f"data/processed/{series}_{resolution}min.csv")
    if list(df.columns) != DEMAND_COLUMNS:
        raise ValueError("Demand schema mismatch")
    index = _times(df["interval_start_utc"], "Demand")
    df.index = index
    df = df.loc[(index >= start) & (index < end)]
    expected = pd.date_range(start, end, freq=f"{resolution}min", inclusive="left")
    if not df.index.equals(expected):
        raise ValueError("Demand has missing or misaligned intervals")
    values = _finite(df[DEMAND_COLUMNS[1:]].to_numpy(), "Demand values", True)
    if not np.equal(values, np.floor(values)).all():
        raise ValueError("Demand counts must be integers")
    if params["measure"] in {"input", "output"}:
        if not (df["demand_tokens"] == df[f"{params['measure']}_tokens"]).all():
            raise ValueError("Processed demand does not match params demand_measure; rebuild data")
    elif resolution == 1 and series == "pool":
        chat = _demand("chat", 1, start, end, params)
        coding = _demand("coding", 1, start, end, params)
        if not np.array_equal(df[DEMAND_COLUMNS[1:]].to_numpy(),
                              chat[DEMAND_COLUMNS[1:]].to_numpy() + coding[DEMAND_COLUMNS[1:]].to_numpy()):
            raise ValueError("Weighted pool must sum the separately rounded service-minute values")
    elif resolution == 1:
        weight = Decimal(str(params["w"]))
        expected_tokens = [int((weight * Decimal(int(a)) + Decimal(int(b))).quantize(
            Decimal("1"), rounding=ROUND_HALF_EVEN)) for a, b in zip(df["input_tokens"], df["output_tokens"])]
        if not np.array_equal(df["demand_tokens"].to_numpy(), expected_tokens):
            raise ValueError("Weighted minute demand does not match params w; rebuild data")
    return df


def _day_inputs(series, fold, version, lead_min, day_key, params):
    _identifier(version)
    if lead_min not in {5, 10, 15}:
        raise ValueError("lead_min must be 5, 10 or 15")
    days = _fold(series, fold)
    start, end = days[day_key], days[day_key] + pd.Timedelta(days=1)
    minute = _demand(series, 1, start, end, params)
    five = _demand(series, 5, start, end, params)
    summed = minute[DEMAND_COLUMNS[1:]].to_numpy().reshape(288, 5, 4).sum(axis=1)
    if not np.array_equal(summed, five[DEMAND_COLUMNS[1:]].to_numpy()):
        raise ValueError("Five-minute demand must equal the sum of its five minutes")
    source_version = "naive_yday" if version == "control_hod" else version
    forecast = pd.read_csv(ROOT / f"results/forecasts/{source_version}_{series}_fold{fold}_lead{lead_min}.csv")
    required = ["decision_time_utc", "target_start_utc", "horizon_steps", "point_tokens", "q99_tokens"]
    if list(forecast.columns) != required:
        raise ValueError("Forecast schema mismatch")
    index = _times(forecast["target_start_utc"], "Forecast targets")
    forecast.index = index
    forecast = forecast.loc[(index >= start) & (index < end)]
    if not forecast.index.equals(five.index):
        raise ValueError("Forecast targets must exactly cover the requested day")
    decisions = _times(forecast["decision_time_utc"], "Forecast decisions")
    if not decisions.equals(five.index - pd.Timedelta(minutes=lead_min)) or not (forecast["horizon_steps"] == lead_min // 5 + 1).all():
        raise ValueError("Incorrect decision time or horizon_steps")
    _finite(forecast["point_tokens"].to_numpy(), "Point forecast")
    chosen = "q99_tokens" if version.endswith("_q99") else "point_tokens"
    _finite(forecast[chosen].to_numpy(), "Selected forecast")
    return days, five, minute["demand_tokens"].to_numpy().reshape(288, 5), forecast, chosen


def tune_margin(series, fold, version, lead_min, mode, capacity_scale=1.0, shortage_target=None) -> Margin:
    """Read saved tune forecasts only; return the tuned margin (interfaces section 6).

    The margin is tuned at capacity_tps x capacity_scale (decided D52, T40; review R45):
    that capacity sets servers_on and short minutes in the search, and the grid step is
    1/100 of a server-interval at the scaled capacity. capacity_scale=1 is the main run.
    shortage_target None means params.yaml shortage_target (0.01, the main target); 0.005 and
    0.02 give the trade-off curve points (decided, D67; review R85)."""
    expected = "hour_of_day" if version == "control_hod" else ("q99_correction" if version.endswith("_q99") else "constant")
    if mode != expected:
        raise ValueError(f"{version} requires mode {expected}")
    p = _params()
    scale = _positive(capacity_scale, "capacity_scale")
    target = _target(p["target"] if shortage_target is None else shortage_target)
    days, five, minutes, forecasts, chosen = _day_inputs(series, fold, version, lead_min, "tune_day", p)
    shape = np.zeros(24)
    if mode == "hour_of_day":
        training = _demand(series, 5, days["train_start"], days["train_end"] + pd.Timedelta(days=1), p)
        shape = np.asarray(hour_of_day_shape(training["demand_tokens"]))
    c = search_margin(forecasts[chosen].to_numpy(), minutes, p["capacity"] * scale, target, shape[five.index.hour])
    return (shape + c).tolist() if mode == "hour_of_day" else c


def _existing_ids(path, columns):
    """run_ids already in an append-only file; refuses a file whose header differs."""
    if not path.exists() or path.stat().st_size == 0:
        return set()
    with path.open(newline="", encoding="utf-8") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != columns:
            raise ValueError(f"Existing {path.name} schema differs; refusing to alter it")
        return {r["run_id"] for r in reader}


def _append_run(path, row, columns=None):
    """Single-writer append with schema/duplicate checks; refuses overlap.

    row may be one dict or a list of dicts sharing one run_id (the per-block file, R80).
    Returns the file size in bytes before and after the append, for _undo_append (R97)."""
    columns = columns or RUN_COLUMNS
    rows = row if isinstance(row, list) else [row]
    path.parent.mkdir(parents=True, exist_ok=True)
    lock = path.with_suffix(".csv.lock")
    # Exclusive lock creation serializes local writers. Never remove somebody else's lock.
    lock_stream = lock.open("x", encoding="utf-8")
    try:
        with lock_stream:
            before = path.stat().st_size if path.exists() else 0
            exists = before > 0
            if {r["run_id"] for r in rows} & _existing_ids(path, columns):
                raise ValueError(f"Run {rows[0]['run_id']} already exists; append-only output preserved")
            with path.open("a", newline="", encoding="utf-8") as stream:
                writer = csv.DictWriter(stream, fieldnames=columns)
                if not exists:
                    writer.writeheader()
                writer.writerows(rows)
            return before, path.stat().st_size
    finally:
        lock.unlink()


def _undo_append(path, before, after):
    """Remove the bytes one _append_run just added (R97), only if nothing was appended since."""
    lock = path.with_suffix(".csv.lock")
    try:
        lock_stream = lock.open("x", encoding="utf-8")
    except FileExistsError:  # R101: another writer holds the lock; never remove it, say what is left behind
        raise RuntimeError(f"{path.name} is locked by another writer; run row not rolled back, check it by hand")
    try:
        with lock_stream:
            if path.stat().st_size != after:
                raise RuntimeError(f"{path.name} changed after run row was appended; not rolled back, check it by hand")
            with path.open("r+b") as stream:
                stream.truncate(before)
    finally:
        lock.unlink()


def code_commit(root=None) -> str:
    """HEAD hash, only if cloud-forecasting/ is clean apart from results/ (review R07, board T35).

    Tracked changes, staged changes and untracked files all count (a new, uncommitted
    model file would change results), ignored files (raw data, caches) do not. So the
    hash describes the code, data/processed and params.yaml that produced a row.
    Files flagged assume-unchanged (lowercase tag in git ls-files -v) or skip-worktree
    (S) are refused too, since git status does not show their edits (review R31).
    A sparse checkout that leaves out checked files (outside results/) is also refused, because those files are flagged skip-worktree."""
    root = Path(root or ROOT)
    spec = ["--", "."] + [f":(exclude){p}" for p in CLEAN_TREE_EXCLUDE]
    try:
        dirty = subprocess.run(["git", "status", "--porcelain", "--untracked-files=all", *spec],
                               cwd=root, text=True, capture_output=True, check=True).stdout
        tagged = subprocess.run(["git", "ls-files", "-v", *spec],
                                cwd=root, text=True, capture_output=True, check=True).stdout
        head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=root, text=True,
                              capture_output=True, check=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError) as exc:
        raise RuntimeError(f"Cannot read git state in {root}; results need a commit") from exc
    if dirty.strip():
        listed = "; ".join(dirty.strip().splitlines()[:10])
        raise RuntimeError("Uncommitted changes outside results/; commit them before writing results "
                           f"(interfaces section 7): {listed}")
    hidden = [line for line in tagged.splitlines() if line[:1].islower() or line[:1] == "S"]
    if hidden:
        listed = "; ".join(hidden[:10])
        raise RuntimeError("Files flagged assume-unchanged or skip-worktree outside results/ can hide edits "
                           f"from git status; clear the flags before writing results (review R31): {listed}")
    return head


def simulate(series, fold, version, lead_min, margin, capacity_scale=1.0, shortage_target=None) -> dict:
    """Apply a supplied margin to the full test day and append one result row.

    Call only after approval. No forecast is generated and no energy measured.
    shortage_target is the target the margin was tuned at (None: params.yaml), recorded in
    runs.csv and run_id (D67, R85). Also appends four per-block rows to results/runs_blocks.csv (D65, R80).
    Unit tests redirect ROOT to synthetic temporary files.
    """
    commit = code_commit()      # refuse before any work if the tree is dirty (R07)
    p = _params()
    scale = _positive(capacity_scale, "capacity_scale")
    target = _target(p["target"] if shortage_target is None else shortage_target)
    days, five, minutes, forecasts, chosen = _day_inputs(series, fold, version, lead_min, "test_day", p)
    margin_values = _finite(margin, "margin")
    if version == "control_hod":
        if margin_values.shape != (24,):
            raise ValueError("control_hod needs 24 margins")
        applied = margin_values[five.index.hour]
        stored = margin_values.tolist()
    else:
        if margin_values.ndim != 0:
            raise ValueError("Exact/q99 versions need a scalar margin")
        applied = stored = float(margin_values)
    metrics = interval_metrics(forecasts[chosen].to_numpy(), minutes, applied, p["capacity"] * scale, p["idle_kw"])
    # WAPE always uses the point forecast, including q99-goal runs.
    actual = five["demand_tokens"].to_numpy()
    wape = float(np.abs(forecasts["point_tokens"].to_numpy() - actual).sum() / actual.sum()) if actual.sum() else None
    row = {"run_id": f"{version}_{series}_f{fold}_L{lead_min}_c{scale}_t{target}",
           "series": series, "version": version, "fold": fold, "test_day": days["test_day"].date().isoformat(),
           "lead_min": lead_min, "goal": "control" if version == "control_hod" else ("q99" if chosen == "q99_tokens" else "exact"),
           "capacity_scale": scale, "shortage_target": target, "demand_measure": p["measure"], "margin": json.dumps(stored, allow_nan=False),
           "short_minute_pct": metrics["short_minute_pct"], "spare_server_hours": metrics["spare_server_hours"],
           "fractional_spare_server_hours": metrics["fractional_spare_server_hours"],
           "idle_kwh": metrics["idle_kwh"], "forecast_wape": wape, "params_status": p["status"],
           "code_commit": commit, "run_timestamp_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}
    blocks = [{**{k: row[k] for k in BLOCK_COLUMNS if k in row}, **b}
              for b in block_metrics(metrics, five.index, p["idle_kw"])]
    runs_path, blocks_path = ROOT / "results/runs.csv", ROOT / "results/runs_blocks.csv"
    for path, columns in ((runs_path, RUN_COLUMNS), (blocks_path, BLOCK_COLUMNS)):
        if row["run_id"] in _existing_ids(path, columns):  # check both files before writing either (R80)
            raise ValueError(f"Run {row['run_id']} already exists in {path.name}; append-only output preserved")
    sizes = _append_run(runs_path, row)                   # R97: runs.csv first; undone if the blocks fail
    try:
        _append_run(blocks_path, blocks, BLOCK_COLUMNS)
    except BaseException:
        _undo_append(runs_path, *sizes)
        raise
    return row
