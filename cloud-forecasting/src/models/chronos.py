"""What this file is for: the Chronos-2 forecasters (versions `chronos2` and `chronos2_q99`) behind the
shared forecast() interface (interfaces.md §4). Owner: Reina. Chronos-2 is used zero-shot (no training on
our data); point forecast = median (0.5 quantile), 99% goal = the 0.99 quantile. New (10 Nov): forecast
days are selectable (the trial uses the tune day only), and the output shape is asserted rather than assumed.
New (12 Nov, relay leg 2): load(device) loads the weights up front, so the runner can time the model load
outside every measured phase, as the trial does (review R26); forecast() reuses the loaded pipeline.
New (13 Nov, relay leg 10, R56): load() and forecast() refuse any device other than cuda (decided, D52: GPU
versions run on the GPU) instead of silently falling back to the CPU; the CPU is allowed only when the
environment variable CF_ALLOW_CPU_FOR_GPU_VERSIONS=1 is set, which the runner does for its debug flag
--allow-cpu-for-gpu-versions (rows then marked not a result)."""
from __future__ import annotations
import os
import numpy as np
import pandas as pd
from ..common import load_demand, fold_days, target_intervals, horizon_steps, STEP_MIN

MODEL_ID = "amazon/chronos-2"
MODEL_REVISION = "29ec3766d36d6f73f0696f85560a422f50e8498c"   # Hugging Face commit, pinned 7 Nov 2026 (last modified 2026-06-05)
ZERO_SHOT = True          # no fitting on our data: there is no `train` phase to log (energy-accounting.md §1)
ALLOW_CPU_ENV = "CF_ALLOW_CPU_FOR_GPU_VERSIONS"   # R56: set by runner --allow-cpu-for-gpu-versions (debug)
_PIPE = {}


def _pipeline(device: str | None = None):
    import torch
    device = device or ("cuda" if torch.cuda.is_available() else "cpu")
    if not str(device).startswith("cuda") and os.environ.get(ALLOW_CPU_ENV) != "1":      # R56: no silent fallback
        raise RuntimeError(f"chronos2/chronos2_q99 must run on a CUDA GPU (decided, D52), got device {device!r}; "
                           f"for debugging use runner --allow-cpu-for-gpu-versions (sets {ALLOW_CPU_ENV}=1)")
    from chronos import Chronos2Pipeline
    if device not in _PIPE:
        _PIPE[device] = Chronos2Pipeline.from_pretrained(MODEL_ID, revision=MODEL_REVISION, device_map=device)
    return _PIPE[device]


def load(device: str | None = None):
    """Load the pinned Chronos-2 weights onto `device` (cached). Not part of any energy phase (R26)."""
    return _pipeline(device)


def build_contexts(series: str, fold: int, lead_min: int = 10, days=("tune", "test")):
    """For each target interval: (decision time, target start, context array).

    Context = every interval with start < decision time, from the first training day on (T1). The last
    context interval must be [t-5, t); a gap raises instead of silently forecasting further ahead."""
    y = load_demand(series)
    d = fold_days(series, fold)
    y = y[y.index >= d["train_start"]]
    step = pd.Timedelta(minutes=STEP_MIN)
    out = []
    for T in target_intervals(series, fold, days):
        decision = T - pd.Timedelta(minutes=lead_min)
        ctx = y[y.index < decision]
        if len(ctx) == 0 or ctx.index[-1] != decision - step:
            raise ValueError(f"context gap before {decision}")
        out.append((decision, T, ctx.to_numpy(dtype="float32")))
    return out


def pick_horizon(q, h: int, n_levels: int):
    """Value at horizon step h from one Chronos-2 quantile output, after checking its shape.
    Expected shape (n_variates=1, prediction_length=h, n_quantiles); anything else raises."""
    q = np.asarray(q)
    if q.shape != (1, h, n_levels):
        raise ValueError(f"Unexpected Chronos-2 output shape {q.shape}; expected (1, {h}, {n_levels})")
    return q[0, h - 1, :]


def forecast(series: str, fold: int, lead_min: int = 10, goal: str = "exact", batch_size: int = 64,
             device: str | None = None, days=("tune", "test")) -> pd.DataFrame:
    """Forecast every 5-min interval of the named days of a fold (default: tune day and test day)."""
    h = horizon_steps(lead_min)
    items = build_contexts(series, fold, lead_min, days)
    pipe = _pipeline(device)
    levels = [0.5, 0.99]
    p50, p99 = [], []
    for i in range(0, len(items), batch_size):
        batch = [c[None, :] for _, _, c in items[i:i + batch_size]]   # each (n_variates=1, time)
        quantiles, _mean = pipe.predict_quantiles(batch, prediction_length=h, quantile_levels=levels)
        for q in quantiles:
            v = pick_horizon(q.detach().cpu().numpy(), h, len(levels))
            p50.append(float(v[0]))
            p99.append(float(v[1]))
    out = pd.DataFrame([(dcs, T) for dcs, T, _ in items], columns=["decision_time_utc", "target_start_utc"])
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
