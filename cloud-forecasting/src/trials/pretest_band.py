"""What this file is for: the pre-test reliability check (review R44; decided D52, D-M4; protocol rule 2). Owner: David.
New (12 Nov, relay leg 7): copy-yesterday is tuned on 13 May and measured on 14 May, and the shortage seen is
written to results/checks/r44_pretest_band.json, so the team can set the reliability band before reading any test-day
result. This file proposes no band: the band is a people's decision (fallback 0.75-1.5%, D52).

Setup: chat only, constant margin, capacity_scale 1.0, lead 10 min (copy-yesterday's value does not depend on the
lead; it is recorded anyway). Why chat only: 13-14 May are pre-test days for chat (its test days are 15-18 May),
but 13-16 May are coding's test days and the pool sums coding demand, so coding and the pool cannot be used.

Time guard: it refuses if any chat test day in data/processed/folds.csv falls in the loaded window (12-14 May), and it
loads only demand intervals starting before 2024-05-15T00:00:00Z, through simulator._demand's [start, end) window.
Note: pandas parses each processed file whole and the rows from 15 May on are dropped at once, before any demand value is
checked or used (only timestamp format and order are checked on all rows); nothing from 15 May on enters a computed or printed value.

Needs a clean tree (simulator.code_commit; interfaces section 7, R07); the run itself is approved by D52 (R44).
From the cloud-forecasting/ folder:
    python -m src.trials.pretest_band
"""
from __future__ import annotations

import json
import math
import sys
from datetime import datetime, timezone

import numpy as np
import pandas as pd

from .. import simulator as sim

SERIES = "chat"
LEAD_MIN = 10
CAPACITY_SCALE = 1.0
SHORTAGE_TARGET = 0.01
SOURCE_DAY = pd.Timestamp("2024-05-12", tz="UTC")       # copy-yesterday source for 13 May
TUNE_DAY = pd.Timestamp("2024-05-13", tz="UTC")
MEASURE_DAY = pd.Timestamp("2024-05-14", tz="UTC")
CUTOFF = pd.Timestamp("2024-05-15", tz="UTC")           # first chat test day; nothing from here on is read
ONE_DAY = pd.Timedelta(days=1)
OUT = "results/checks/r44_pretest_band.json"


def check_no_test_days():
    """Refuse if a chat test day falls on a loaded day (12-14 May), using folds.csv."""
    folds = pd.read_csv(sim.ROOT / "data/processed/folds.csv")
    test_days = {pd.Timestamp(d, tz="UTC") for d in folds.loc[folds["series"] == SERIES, "test_day"]}
    if not test_days:
        raise ValueError(f"folds.csv lists no test days for {SERIES}; cannot check the time guard")
    clash = sorted(d for d in test_days if SOURCE_DAY <= d < CUTOFF)
    if clash:
        raise ValueError(f"{SERIES} test day {clash[0].date()} is inside the pre-test window; refusing (D52, D-M4)")


def copy_yesterday(y: pd.Series, day: pd.Timestamp, lead_min: int = LEAD_MIN) -> np.ndarray:
    """Point forecast for each 5-min target T on `day` = observed demand at T - 1 day (as stat.forecast_naive_yday)."""
    targets = pd.date_range(day, day + ONE_DAY, freq="5min", inclusive="left")
    src = targets - ONE_DAY
    decision = targets - pd.Timedelta(minutes=lead_min)
    if not (src < decision).all():                       # time rule T1: inputs strictly before decision time
        raise ValueError("copy-yesterday source is not before the decision time")
    values = y.reindex(src).to_numpy(dtype="float64")
    if not np.isfinite(values).all():
        raise ValueError(f"Missing or non-finite demand one day before a target on {day.date()}")
    return values


def run() -> dict:
    commit = sim.code_commit()                           # first: a dirty tree refuses before any work (R07)
    out = sim.ROOT / OUT
    if out.exists():
        raise FileExistsError(f"{OUT} already exists; refusing to overwrite it")
    check_no_test_days()
    p = sim._params()
    if p["target"] != SHORTAGE_TARGET:
        raise ValueError(f"params.yaml shortage_target {p['target']} differs from {SHORTAGE_TARGET}")
    five = sim._demand(SERIES, 5, SOURCE_DAY, CUTOFF, p)
    minute = sim._demand(SERIES, 1, TUNE_DAY, CUTOFF, p)
    if five.index.max() >= CUTOFF or minute.index.max() >= CUTOFF:
        raise ValueError("Loaded demand reaches 15 May; refusing")
    y = five["demand_tokens"].astype("float64")
    capacity = p["capacity"] * CAPACITY_SCALE

    days = {}
    for day in (TUNE_DAY, MEASURE_DAY):
        m = minute.loc[(minute.index >= day) & (minute.index < day + ONE_DAY), "demand_tokens"].to_numpy()
        actual = y.loc[(y.index >= day) & (y.index < day + ONE_DAY)].to_numpy()
        m = m.reshape(288, 5)
        if not np.array_equal(m.sum(axis=1), actual):
            raise ValueError("Five-minute demand must equal the sum of its five minutes")
        days[day] = (copy_yesterday(y, day), m)

    c = sim.search_margin(*days[TUNE_DAY], capacity, SHORTAGE_TARGET)
    result = {"code_commit": commit,
              "run_timestamp_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
              "check": "R44 pre-test reliability check (D52, D-M4)", "version": "naive_yday",
              "series": SERIES, "lead_min": LEAD_MIN, "capacity_scale": CAPACITY_SCALE,
              "demand_measure": p["measure"], "params_status": p["status"], "capacity_tps": capacity,
              "idle_kw": p["idle_kw"], "margin": c, "shortage_target": SHORTAGE_TARGET,
              "allowed_short_minutes": math.floor(SHORTAGE_TARGET * 1440),
              "units": "fractions of 1440 minutes (0.01 = 1%)"}
    for label, day in (("tune_13may", TUNE_DAY), ("measure_14may", MEASURE_DAY)):
        r = sim.interval_metrics(*days[day], c, capacity, p["idle_kw"])
        result[label] = {"day": day.date().isoformat(), "short_minutes": r["short_minutes"],
                         "minutes": 1440, "short_minute_pct": r["short_minute_pct"],
                         "spare_server_hours": r["spare_server_hours"],
                         "fractional_spare_server_hours": r["fractional_spare_server_hours"],
                         "forecast_wape": r["forecast_wape"]}
    pct13 = result["tune_13may"]["short_minute_pct"]
    pct14 = result["measure_14may"]["short_minute_pct"]
    result["shift_vs_target"] = pct14 - SHORTAGE_TARGET
    result["shift_vs_tune_day"] = pct14 - pct13
    result["note"] = "No band is proposed here; the team sets it from this shift (D52, D-M4)."
    text = json.dumps(result, indent=2, allow_nan=False)
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("x", encoding="utf-8") as stream:      # "x": never overwrite, even in a race
        stream.write(text + "\n")
    print(text)
    return result


def main():
    try:
        run()
    except (RuntimeError, ValueError, FileExistsError, FileNotFoundError) as exc:
        sys.exit(f"pretest_band refused: {exc}")


if __name__ == "__main__":
    main()
