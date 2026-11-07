"""What this file is for: shared helpers for model modules that only READ the interface files
(demand series, fold calendar, params) and fall back to Block 1 stand-ins until David's and
Steven's files exist. Owner: Reina (read-only helpers; David owns the data files themselves)."""
from __future__ import annotations
import os
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # .../cloud-forecasting
STEP_MIN = 5

# Fallback fold calendar (interfaces.md §2), used only until data/processed/folds.csv exists.
_FIRST_DAY = {"chat": "2024-05-12", "coding": "2024-05-10", "pool": "2024-05-12"}
_N_FOLDS = {"chat": 4, "coding": 4, "pool": 2}
_FALLBACK_SUMMARY = {"chat": "conv_5min.csv", "coding": "code_5min.csv"}


def load_demand(series: str, res: str = "5min", demand_measure: str = "input") -> pd.Series:
    """Demand in tokens per interval, indexed by interval start (UTC, tz-aware)."""
    p = os.path.join(ROOT, "data", "processed", f"{series}_{res}.csv")
    if os.path.exists(p):
        df = pd.read_csv(p)
        col = "demand_tokens"
    else:  # Block 1 fallback: Steven's summaries (input tokens = default demand measure)
        if series == "pool":
            a = load_demand("chat", res, demand_measure)
            b = load_demand("coding", res, demand_measure)
            idx = a.index.intersection(b.index)
            return (a[idx] + b[idx]).rename("demand_tokens")
        name = _FALLBACK_SUMMARY[series].replace("5min", res)
        df = pd.read_csv(os.path.join(ROOT, "data", "summaries", name))
        col = {"input": "input_tokens", "output": "output_tokens"}[demand_measure]
    idx = pd.to_datetime(df["interval_start_utc"], utc=True)
    return pd.Series(df[col].to_numpy(dtype="float64"), index=idx, name="demand_tokens")


def fold_days(series: str, fold: int) -> dict:
    """train_start, train_end, tune_day, test_day as UTC Timestamps (midnight)."""
    p = os.path.join(ROOT, "data", "processed", "folds.csv")
    if os.path.exists(p):
        f = pd.read_csv(p)
        r = f[(f.series == series) & (f.fold == fold)].iloc[0]
        d = {k: pd.Timestamp(r[k], tz="UTC") for k in ("train_start", "train_end", "tune_day", "test_day")}
    else:
        if not 1 <= fold <= _N_FOLDS[series]:
            raise ValueError(f"{series} has folds 1..{_N_FOLDS[series]}")
        day0 = pd.Timestamp(_FIRST_DAY[series], tz="UTC")
        one = pd.Timedelta(days=1)
        d = {"train_start": day0, "train_end": day0 + fold * one,
             "tune_day": day0 + (fold + 1) * one, "test_day": day0 + (fold + 2) * one}
    return d


def target_intervals(series: str, fold: int) -> pd.DatetimeIndex:
    """Every 5-min interval start on the tune day and the test day (interfaces.md §4)."""
    d = fold_days(series, fold)
    return pd.date_range(d["tune_day"], d["test_day"] + pd.Timedelta(days=1), freq="5min", inclusive="left")


def horizon_steps(lead_min: int) -> int:
    """Steps from the last COMPLETE interval to the target interval.
    Decision at t = target_start - lead_min; the last interval known at t is [t-5, t);
    the target starts lead_min later, so it is lead_min/5 + 1 steps ahead (10 min -> 3)."""
    return lead_min // STEP_MIN + 1
