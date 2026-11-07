"""What this file is for: the Chronos-2 forecasters (versions `chronos2` and `chronos2_q99`) behind the
shared forecast() interface (interfaces.md §4). Owner: Reina. Chronos-2 is used zero-shot (no training on
our data); point forecast = median (0.5 quantile), 99% goal = the 0.99 quantile."""
from __future__ import annotations
import numpy as np
import pandas as pd
from ..common import load_demand, fold_days, target_intervals, horizon_steps, STEP_MIN

MODEL_ID = "amazon/chronos-2"
MODEL_REVISION = "29ec3766d36d6f73f0696f85560a422f50e8498c"   # Hugging Face commit, pinned 7 Nov 2026 (last modified 2026-06-05)
_PIPE = {}


def _pipeline(device: str | None = None):
    import torch
    from chronos import Chronos2Pipeline
    device = device or ("cuda" if torch.cuda.is_available() else "cpu")
    if device not in _PIPE:
        kw = {"device_map": device}
        if MODEL_REVISION:
            kw["revision"] = MODEL_REVISION
        _PIPE[device] = Chronos2Pipeline.from_pretrained(MODEL_ID, **kw)
    return _PIPE[device]


def forecast(series: str, fold: int, lead_min: int = 10, goal: str = "exact",
             batch_size: int = 64, device: str | None = None, limit: int | None = None) -> pd.DataFrame:
    """Forecast every 5-min interval of the fold's tune day and test day.
    Context for each target = all intervals that ended at or before the decision time,
    starting from the first training day (no data from the target or later is used)."""
    y = load_demand(series)
    d = fold_days(series, fold)
    y = y[y.index >= d["train_start"]]
    h = horizon_steps(lead_min)
    targets = target_intervals(series, fold)
    if limit:
        targets = targets[:limit]
    step = pd.Timedelta(minutes=STEP_MIN)
    contexts, rows = [], []
    for T in targets:
        decision = T - pd.Timedelta(minutes=lead_min)
        ctx = y[y.index < decision]                    # intervals with start < decision time
        last_start = decision - step                   # [t-5, t) is the last complete interval
        if len(ctx) == 0 or ctx.index[-1] != last_start:
            raise ValueError(f"context gap before {decision}")
        contexts.append(ctx.to_numpy(dtype="float32"))
        rows.append((decision, T))
    pipe = _pipeline(device)
    q_levels = [0.5, 0.99]
    p50, p99 = [], []
    for i in range(0, len(contexts), batch_size):
        batch = [c[None, :] for c in contexts[i:i + batch_size]]   # (n_variates=1, time)
        quantiles, _mean = pipe.predict_quantiles(batch, prediction_length=h, quantile_levels=q_levels)
        for q in quantiles:                         # q: (n_variates, h, n_quantiles)
            q = q.detach().cpu().numpy()
            p50.append(float(q[0, h - 1, 0]))
            p99.append(float(q[0, h - 1, 1]))
    out = pd.DataFrame(rows, columns=["decision_time_utc", "target_start_utc"])
    out["horizon_steps"] = h
    out["point_tokens"] = p50
    out["q99_tokens"] = p99 if goal == "q99" else np.nan
    for c in ("decision_time_utc", "target_start_utc"):
        out[c] = out[c].dt.strftime("%Y-%m-%dT%H:%M:%SZ")
    return out


VERSIONS = {
    "chronos2": lambda series, fold, lead_min=10, **kw: forecast(series, fold, lead_min, "exact", **kw),
    "chronos2_q99": lambda series, fold, lead_min=10, **kw: forecast(series, fold, lead_min, "q99", **kw),
}
