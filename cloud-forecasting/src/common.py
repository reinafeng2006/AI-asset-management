"""What this file is for: shared read-only helpers for model modules: demand series, fold calendar,
parameters and forecast timing (interfaces.md §1-§4). Owner: Reina; David owns the data files themselves.
New (10 Nov): reads David's processed files and Steven's params.yaml; the old Block 1 fallbacks are kept
only for checkouts without them. The step length is a parameter (Alibaba data uses 10-minute steps), and
target days are built from the named days rather than assuming they are consecutive."""
from __future__ import annotations
import os
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # .../cloud-forecasting
STEP_MIN = 5

# Fallback fold calendar (interfaces.md §2), used only when data/processed/folds.csv is absent.
_FIRST_DAY = {"chat": "2024-05-12", "coding": "2024-05-10", "pool": "2024-05-12"}
_N_FOLDS = {"chat": 4, "coding": 4, "pool": 2}
_FALLBACK_SUMMARY = {"chat": "conv_5min.csv", "coding": "code_5min.csv"}


def demand_measure() -> str:
    """The demand measure in force: params.yaml `demand_measure` (A1), default `input`."""
    p = os.path.join(ROOT, "params.yaml")
    if os.path.exists(p):
        import yaml
        with open(p, encoding="utf-8") as f:
            return (yaml.safe_load(f) or {}).get("demand_measure", "input")
    return "input"


def load_demand(series: str, res: str = "5min") -> pd.Series:
    """Demand in tokens per interval, indexed by interval start (UTC, tz-aware).

    Uses David's data/processed/<series>_<res>.csv, whose demand_tokens column is already built for the
    demand measure in params.yaml (the simulator checks the two match). Without processed files, falls back
    to Steven's Block 1 summaries; the weighted measure has no fallback."""
    p = os.path.join(ROOT, "data", "processed", f"{series}_{res}.csv")
    if os.path.exists(p):
        df = pd.read_csv(p)
        col = "demand_tokens"
    else:
        measure = demand_measure()
        if series == "pool":
            a, b = load_demand("chat", res), load_demand("coding", res)
            idx = a.index.intersection(b.index)
            return (a[idx] + b[idx]).rename("demand_tokens")
        if measure not in ("input", "output"):
            raise FileNotFoundError(f"No processed data and no fallback for demand_measure={measure}")
        name = _FALLBACK_SUMMARY[series].replace("5min", res)
        df = pd.read_csv(os.path.join(ROOT, "data", "summaries", name))
        col = f"{measure}_tokens"
    idx = pd.to_datetime(df["interval_start_utc"], utc=True)
    return pd.Series(df[col].to_numpy(dtype="float64"), index=idx, name="demand_tokens")


def fold_days(series: str, fold: int) -> dict:
    """train_start, train_end (inclusive), tune_day, test_day as UTC Timestamps (midnight)."""
    p = os.path.join(ROOT, "data", "processed", "folds.csv")
    if os.path.exists(p):
        f = pd.read_csv(p)
        sel = f[(f.series == series) & (f.fold == fold)]
        if sel.empty:
            raise ValueError(f"No fold {fold} for series {series} in folds.csv")
        r = sel.iloc[0]
        return {k: pd.Timestamp(r[k], tz="UTC") for k in ("train_start", "train_end", "tune_day", "test_day")}
    if not 1 <= fold <= _N_FOLDS[series]:
        raise ValueError(f"{series} has folds 1..{_N_FOLDS[series]}")
    day0 = pd.Timestamp(_FIRST_DAY[series], tz="UTC")
    one = pd.Timedelta(days=1)
    return {"train_start": day0, "train_end": day0 + fold * one,
            "tune_day": day0 + (fold + 1) * one, "test_day": day0 + (fold + 2) * one}


def all_test_days(series: str) -> set:
    """Every test day of every fold of a series (UTC midnights). Used to keep pilots off test data."""
    n = _N_FOLDS[series]
    p = os.path.join(ROOT, "data", "processed", "folds.csv")
    if os.path.exists(p):
        f = pd.read_csv(p)
        return {pd.Timestamp(d, tz="UTC") for d in f.loc[f.series == series, "test_day"]}
    return {fold_days(series, k)["test_day"] for k in range(1, n + 1)}


def target_intervals(series: str, fold: int, days=("tune", "test"), step_min: int = STEP_MIN) -> pd.DatetimeIndex:
    """Every interval start on the named days of a fold (default: tune day, then test day), interfaces §4."""
    d = fold_days(series, fold)
    parts = []
    for name in days:
        start = d[f"{name}_day"]
        parts.append(pd.date_range(start, start + pd.Timedelta(days=1), freq=f"{step_min}min", inclusive="left"))
    out = parts[0]
    for x in parts[1:]:
        out = out.append(x)
    return out


def horizon_steps(lead_min: int, step_min: int = STEP_MIN) -> int:
    """Steps from the last COMPLETE interval to the target interval.
    Decision at t = target_start - lead_min; the last interval known at t is [t - step, t);
    the target starts lead_min later, so it is lead_min/step + 1 steps ahead (10 min at 5-min steps -> 3;
    10 min at 10-min steps -> 2)."""
    if lead_min % step_min:
        raise ValueError("lead_min must be a multiple of the step length")
    return lead_min // step_min + 1
