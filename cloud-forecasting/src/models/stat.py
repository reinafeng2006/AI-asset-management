"""What this file is for: the statistical forecasters (interfaces.md §4, models.md). Owner: Steven.
New (12 Nov, R43 part 1): `naive_yday` (copy yesterday), the baseline every option is measured against; the
no-AI control `control_hod` reuses its forecasts. ETS and ARIMA (D52 season method: remove a training-day
hour-of-day profile, fit non-seasonal models, add the profile back; statsforecast 2.0.3 `forward()`) are
still to be written and are not registered yet, so the runner refuses them instead of running a stub.
New (12 Nov, relay leg 6, R67): a missing (NaN) or infinite demand value one day before a target raises
ValueError instead of becoming a NaN forecast.
New (13 Nov, relay leg 10, R83): `days` accepts only "tune" and "test"; anything else (e.g. "train") raises
ValueError instead of a KeyError.

naive_yday: point forecast for target interval T = observed demand in the interval T - 1 day.
No parameters, no fitting, no randomness (so no FIT, clear() or seed). It uses only data before the
decision time T - lead_min, because T - 1 day < T - lead_min for any lead under one day.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from ..common import load_demand, target_intervals, horizon_steps

ONE_DAY = pd.Timedelta(days=1)
COLUMNS = ["decision_time_utc", "target_start_utc", "horizon_steps", "point_tokens", "q99_tokens"]


def forecast_naive_yday(series: str, fold: int, lead_min: int = 10, days=("tune", "test"),
                        y: pd.Series | None = None, **_ignored) -> pd.DataFrame:
    """Copy yesterday for every 5-minute interval of the named days (interfaces §4).

    `y` lets tests pass a series; extra keyword arguments from the runner (e.g. `device`) are ignored,
    since this version always runs on CPU (D52 device table)."""
    if not 0 <= lead_min < 24 * 60:
        raise ValueError("lead_min must be under one day, or yesterday's value is not yet observed")
    bad_days = [d for d in days if d not in ("tune", "test")] if not isinstance(days, str) else [days]
    if bad_days:
        raise ValueError(f"days must be a tuple of 'tune' and/or 'test'; got {days!r}")
    y = load_demand(series) if y is None else y
    targets = target_intervals(series, fold, days)
    src = targets - ONE_DAY
    missing = src.difference(y.index)
    if len(missing):
        raise ValueError(f"No observed demand one day before target {missing[0] + ONE_DAY} "
                         f"(needed {missing[0]})")
    decision = targets - pd.Timedelta(minutes=lead_min)
    assert (src < decision).all()                        # time rule T1: inputs strictly before decision time
    out = pd.DataFrame({"decision_time_utc": decision, "target_start_utc": targets})
    out["horizon_steps"] = horizon_steps(lead_min)
    values = y.reindex(src).to_numpy(dtype="float64")
    bad = ~np.isfinite(values)
    if bad.any():
        i = int(np.argmax(bad))
        raise ValueError(f"Demand one day before target {targets[i]} is not a finite number "
                         f"(needed {src[i]})")
    out["point_tokens"] = values
    out["q99_tokens"] = np.nan
    for c in ("decision_time_utc", "target_start_utc"):
        out[c] = out[c].dt.strftime("%Y-%m-%dT%H:%M:%SZ")
    return out[COLUMNS]


VERSIONS = {"naive_yday": forecast_naive_yday}
FIT: dict = {}          # naive_yday fits nothing (interfaces §4: "naive_yday needs neither")
