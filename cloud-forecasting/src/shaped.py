"""What this file is for: F1 margins that follow the day (decision D96, 2 Dec 2026). v0.6 tuned one margin per run,
the same all day; D96 makes the main F1 runs use a margin that varies within the day, decided before any F1 result
was viewed. D97 (2 Dec) adds chronos2 (median) as a third forecaster check; the default --versions is unchanged. It re-tunes and re-simulates from the saved forecasts (no refit, no new forecast, src/simulator.py not
edited, so the re-simulation guard R103 still accepts them) and writes, in one go, the daily rows to
results/runs_shaped.csv and 24 hourly rows per run to results/runs_shaped_hourly.csv (the v0.6 §5.3 columns).
New (2 Dec 2026, Reina's AI). Tested on made-up data only.

Two margin forms (D96):
- 'pct' (Azure chat and coding): planned demand = (1 + c) x forecast, so the buffer is a share of the forecast and
  grows in busy hours. One c per level, tuned on the tune day by bisection on a 0.001 grid. Every forecast must be
  positive (otherwise the buffer would shrink as c grows); the run stops if one is not.
- 'hod' (BurstGPT): margin[h] = c + e_h, e_h = 99th percentile of copy-yesterday errors in hour h over the training
  days (simulator.hour_of_day_shape, the control_hod method), the same shape for both forecasters; c is tuned by the
  unchanged simulator.search_margin with that shape.
Both forms then go through the unchanged simulator.interval_metrics, so servers, short minutes, spare servers and
idle kWh are counted exactly as in every other run.

Guarantees, all checked before anything is written:
- --approval must be a decision recorded in project/decisions.md (resimulate.check_approval, R113);
- the tree is clean outside results/ (R07); each saved forecast passes resimulate.check_forecast (R68/R103);
- only lgbm and naive_yday (v0.6 §5.1), plus chronos2 as the third forecaster check (D97, median forecast); targets in (0, 1); scales positive; run_ids not already written;
- the tune day only sets c (T5); the test day is never used for tuning;
- the 24 hourly rows add up to the daily row (short minutes and spare server-intervals exactly, kWh within 1e-9),
  otherwise stop (v0.6 §8);
- the daily rows are written first, then the hourly rows; if the hourly append fails, the daily append is undone.
It prints run counts only, never an energy, spare-server or margin value.

From cloud-forecasting/, with the code committed:

    python -m src.shaped --series chat --folds 1,2,3,4 --versions lgbm,naive_yday \\
        --targets 0.1,0.05,0.01,0.001,0.0005 --scales 0.1,1 --approval D96
"""
from __future__ import annotations

import argparse
import json
import math
from datetime import datetime, timezone

import numpy as np
import pandas as pd

from . import hourly, resimulate, simulator

RUNS_FILE = "results/runs_shaped.csv"
HOURLY_FILE = "results/runs_shaped_hourly.csv"
COLUMNS = simulator.RUN_COLUMNS + ["margin_mode", "approval", "forecast_sha256"]
VERSIONS = ("lgbm", "naive_yday", "chronos2")   # v0.6 §5.1: LightGBM main, copy-yesterday reference; D97: Chronos-2 check
PCT_STEP = 0.001                        # grid of c for the percent form (0.1% of the forecast)
LEAD_MIN = 10


def mode_of(series: str) -> str:
    """D96: BurstGPT uses the hour-of-day error shape, Azure series the percent-of-forecast form."""
    return "hod" if series.startswith("burstgpt") else "pct"


def run_id(version, series, fold, lead, scale, target, mode) -> str:
    return f"{resimulate.run_id(version, series, fold, lead, scale, target)}_{mode}"


def search_pct(forecast, minute_demand, capacity_tps, target) -> float:
    """Smallest c on the 0.001 grid with at most floor(target x minutes) short minutes when planned = (1 + c) x f."""
    f = np.asarray(forecast, dtype=float)
    m = np.asarray(minute_demand, dtype=float)
    simulator.interval_metrics(f, m, 0.0, capacity_tps)                 # validates shapes and values
    if not (f > 0).all():
        raise SystemExit("percent margin needs a positive forecast in every interval; stop, nothing written")
    if not 0 < target < 1:
        raise SystemExit(f"target must be in (0, 1), got {target}")
    allowed = math.floor(target * m.size)

    def short(n):
        return simulator.interval_metrics(f, m, n * PCT_STEP * f, capacity_tps)["short_minutes"]

    # At (1 + c) x f_k >= 5 x the busiest minute of interval k, every minute is covered: always feasible.
    last = math.ceil(max(float((5 * m.max(axis=1) / f - 1).max()), 0.0) / PCT_STEP) + 1
    first = -round(1 / PCT_STEP)                                       # c = -1: nothing planned
    if short(last) > allowed:
        raise SystemExit("percent margin infeasible at its upper bound; stop and report (v0.6 §8)")
    lo, hi = first, last
    while lo < hi:
        mid = (lo + hi) // 2
        if short(mid) <= allowed:
            hi = mid
        else:
            lo = mid + 1
    return round(lo * PCT_STEP, 6)


def applied_margin(margin: dict, forecast, hours) -> np.ndarray:
    """Per-interval margin (tokens per 5-min interval) from the recorded margin JSON."""
    f = np.asarray(forecast, dtype=float)
    if margin["mode"] == "pct":
        return float(margin["c"]) * f
    if margin["mode"] == "hod":
        shape = np.asarray(margin["shape"], dtype=float)
        if shape.shape != (24,):
            raise SystemExit("hod margin needs 24 hourly values")
        return shape[np.asarray(hours)] + float(margin["c"])
    raise SystemExit(f"unknown margin mode {margin['mode']!r}")


def tune(series, fold, version, scale, target, params) -> dict:
    """Tune day only (T5): return the margin record {'mode', 'c'[, 'shape']}."""
    mode = mode_of(series)
    days, five, minutes, fc, chosen = simulator._day_inputs(series, fold, version, LEAD_MIN, "tune_day", params)
    f = fc[chosen].to_numpy()
    capacity = params["capacity"] * scale
    if mode == "pct":
        return {"mode": "pct", "c": search_pct(f, minutes, capacity, target)}
    training = simulator._demand(series, 5, days["train_start"], days["train_end"] + pd.Timedelta(days=1),
                                 params)
    shape = np.asarray(simulator.hour_of_day_shape(training["demand_tokens"]))
    c = simulator.search_margin(f, minutes, capacity, target, shape[five.index.hour])
    return {"mode": "hod", "c": float(c), "shape": shape.tolist()}


def test_day(series, fold, version, scale, target, margin, params, commit, approval, sha) -> tuple[dict, list]:
    """Apply the tuned margin to the test day; return the daily row and its 24 checked hourly rows."""
    days, five, minutes, fc, chosen = simulator._day_inputs(series, fold, version, LEAD_MIN, "test_day", params)
    f = fc[chosen].to_numpy()
    hours = five.index.hour
    applied = applied_margin(margin, f, hours)
    idle_kw = params["idle_kw"]
    m = simulator.interval_metrics(f, minutes, applied, params["capacity"] * scale, idle_kw)
    actual = five["demand_tokens"].to_numpy()
    wape = float(np.abs(fc["point_tokens"].to_numpy() - actual).sum() / actual.sum()) if actual.sum() else None
    rid = run_id(version, series, fold, LEAD_MIN, scale, target, margin["mode"])
    row = {"run_id": rid, "series": series, "version": version, "fold": fold,
           "test_day": days["test_day"].date().isoformat(), "lead_min": LEAD_MIN, "goal": "exact",
           "capacity_scale": scale, "shortage_target": target, "demand_measure": params["measure"],
           "margin": json.dumps(margin, allow_nan=False), "short_minute_pct": m["short_minute_pct"],
           "spare_server_hours": m["spare_server_hours"],
           "fractional_spare_server_hours": m["fractional_spare_server_hours"], "idle_kwh": m["idle_kwh"],
           "forecast_wape": wape, "params_status": params["status"], "code_commit": commit,
           "run_timestamp_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
           "margin_mode": margin["mode"], "approval": approval, "forecast_sha256": sha}
    clock = hourly.clock_of(series)
    day0 = hourly.trace_day0(series) if clock == "trace" else None
    out = []
    for h in range(24):
        mask = hours == h
        if mask.sum() != 12:
            raise SystemExit(f"{rid}: hour {h} has {int(mask.sum())} intervals, not 12; nothing written")
        spare = float(m["spare_servers"][mask].sum() / 12)
        out.append({"run_id": rid, "hour_start": hourly.hour_label(five.index[mask][0], clock, day0), "clock": clock,
                    "servers_on_hours": float(m["servers_on"][mask].sum() / 12), "spare_server_hours": spare,
                    "short_minutes": int(m["short_by_interval"][mask].sum()), "idle_kwh": spare * float(idle_kw)})
    # v0.6 §8 stop rule: hourly sums equal the daily row.
    if sum(r["short_minutes"] for r in out) != m["short_minutes"]:
        raise SystemExit(f"{rid}: hourly short minutes do not add up to the day; stop, nothing written")
    if sum(int(m["spare_servers"][hours == h].sum()) for h in range(24)) != int(m["spare_servers"].sum()):
        raise SystemExit(f"{rid}: hourly spare server-intervals do not add up to the day; stop, nothing written")
    if not abs(math.fsum(r["idle_kwh"] for r in out) - m["idle_kwh"]) <= hourly.KWH_TOLERANCE:
        raise SystemExit(f"{rid}: hourly idle_kwh differs from the day; stop, nothing written")
    return row, out


def _floats(text, name):
    try:
        values = [float(x) for x in text.split(",") if x.strip()]
    except ValueError:
        raise SystemExit(f"--{name} must be comma-separated numbers: {text}")
    if not values or len(set(values)) != len(values) or not all(math.isfinite(v) for v in values):
        raise SystemExit(f"Empty, repeated or non-finite values in --{name}: {text}")
    return values


def main(argv=None):
    ap = argparse.ArgumentParser(description="F1 runs with a margin that follows the day (D96), re-simulated from "
                                             "saved forecasts; writes runs_shaped.csv and runs_shaped_hourly.csv.")
    ap.add_argument("--series", required=True)
    ap.add_argument("--folds", required=True, help="comma-separated, e.g. 1,2,3,4")
    ap.add_argument("--versions", default="lgbm,naive_yday")
    ap.add_argument("--targets", default="0.1,0.05,0.01,0.001,0.0005")
    ap.add_argument("--scales", default="0.1,1")
    ap.add_argument("--approval", required=True, help="decision ID recorded in project/decisions.md, e.g. D96")
    a = ap.parse_args(argv)
    resimulate.check_approval(a.approval)
    folds = [int(x) for x in _floats(a.folds, "folds")]
    versions = [v.strip() for v in a.versions.split(",") if v.strip()]
    if not versions or len(set(versions)) != len(versions) or set(versions) - set(VERSIONS):
        raise SystemExit(f"--versions must be distinct values from {VERSIONS}: {a.versions}")
    targets, scales = _floats(a.targets, "targets"), _floats(a.scales, "scales")
    if not all(0 < t < 1 for t in targets) or not all(s > 0 for s in scales):
        raise SystemExit("targets must be in (0, 1) and scales positive")

    root = simulator.ROOT
    commit = simulator.code_commit(root)                              # R07: clean tree before any work
    params = simulator._params()
    runs_path, hourly_path = root / RUNS_FILE, root / HOURLY_FILE
    shas = {}
    for fold in folds:
        for v in versions:
            try:
                rec, _ = resimulate.check_forecast(root, v, a.series, fold, LEAD_MIN, commit)
            except SystemExit as exc:
                raise SystemExit(f"{v} fold {fold} refused, nothing written: {exc}") from exc
            shas[(fold, v)] = rec.get("sha256")
    mode = mode_of(a.series)
    ids = [run_id(v, a.series, f, LEAD_MIN, s, t, mode) for f in folds for v in versions for s in scales for t in targets]
    taken = sorted((set(ids) & simulator._existing_ids(runs_path, COLUMNS))
                   | (set(ids) & simulator._existing_ids(hourly_path, hourly.HOURLY_COLUMNS)))
    if taken:
        raise SystemExit(f"Already written: {taken[:5]}{' ...' if len(taken) > 5 else ''}; append-only, nothing written")

    rows, hours = [], []
    for fold in folds:
        for v in versions:
            for s in scales:
                for t in targets:
                    margin = tune(a.series, fold, v, s, t, params)
                    row, hr = test_day(a.series, fold, v, s, t, margin, params, commit, a.approval, shas[(fold, v)])
                    rows.append(row)
                    hours.extend(hr)
    sizes = simulator._append_run(runs_path, rows, COLUMNS)
    try:
        simulator._append_run(hourly_path, hours, hourly.HOURLY_COLUMNS)
    except BaseException:
        simulator._undo_append(runs_path, *sizes)
        raise
    print(f"{len(rows)} runs ({mode} margin) and {len(hours)} hourly rows written for {a.series}; "
          f"hourly sums match the daily rows. Commit results/ now.")


if __name__ == "__main__":
    main()
