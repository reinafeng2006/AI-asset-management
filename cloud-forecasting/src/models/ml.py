"""What this file is for: the machine-learning forecasters (versions `lgbm`, `lgbm_q99`, `nn`, `nn_q99`)
behind the shared forecast() interface (interfaces.md section 4). Owner: David. New (review round 2, 12 Nov):
first version, written so Phase A can run end to end (review R20); seeds fixed (R08). Tested on made-up data
only; nothing here has been run on Azure data. David's design is approved (decided, D52, R23); it is frozen
once the first approved run starts (T3). New (12 Nov, relay leg 6): a `*_q99` version takes `point_tokens`
from its exact twin's saved forecast file instead of refitting the twin (decided, D52; review R40). New (12 Nov,
relay leg 6, R68): before a `*_q99` call the runner checks the twin file's provenance record (runner.check_twin).
New (13 Nov, relay leg 10, R56): `nn` and `nn_q99` refuse any device other than cuda (decided, D52: GPU
versions run on the GPU), instead of silently falling back to the CPU; the CPU is allowed only when the
environment variable CF_ALLOW_CPU_FOR_GPU_VERSIONS=1 is set, which the runner does for its debug flag
--allow-cpu-for-gpu-versions (rows then marked not a result) and the unit tests do.

Model (both families, the same inputs):
- Target interval T, decision time t = T - lead_min. The last complete interval is [t-5, t) and is called
  "last". Inputs, all known before t (T1): the 12 most recent complete intervals and the same interval one day
  earlier (T - 1 day), each minus `last`; plus the target's time of day as sin/cos. Output: demand(T) - last.
  Working in differences from `last` lets a model follow a level it never saw in training; T - 1 day carries
  the daily cycle, so fold 1 (2 training days) has 288 training targets (the second training day only).
- Frozen BurstGPT model (sprint D5, D92, protocol v0.6 §5.2.4; 30 Nov): for the series in FROZEN_TRAIN_DAYS the
  training window is the first 28 days of the fold's train_start (days 0-27), whatever the fold's train_end, so
  every fold of a cycle fits the same model (deterministic settings below: identical trees). The fold calendar
  keeps train_end = tune_day - 1 because the simulator requires consecutive days; folds whose train_end is
  before the frozen window's end are refused.
- Fit once on the training days only (T2, T4): every input and target of a training row lies in
  [train_start, train_end + 1 day). After that, forecasting only builds inputs from observed values before
  each decision time ("filter forward"); parameters, trees and scaling constants never change.
- Exact goal: LightGBM squared-error regression / MLP with mean-squared error.
  99% goal: LightGBM quantile objective (alpha 0.99) / MLP with pinball loss at 0.99. A `*_q99` version
  must also fill `point_tokens` (interfaces v0.5). It fits only its own 99% model and copies `point_tokens`
  from its exact twin's saved forecast file, results/forecasts/<twin>_<series>_fold<k>_lead<L>.csv (path from
  runner.forecast_path under simulator.ROOT), so no model is fitted twice and its energy is its own fit and
  forecasts only (decided, D52, R23; review R40). A missing twin file, or one whose rows do not match the
  targets, stops the call with an error; the runner runs the twin first (runner.plan). The runner also refuses a
  twin file that it did not record as written at the current code (R68: runner.check_twin, `<file>.meta.json`).

Fixed hyperparameters (T3), not tuned on any data:
- LightGBM 4.6.0 (native `lgb.train`; the pinned set has no scikit-learn): 200 rounds, learning rate 0.05,
  15 leaves, at least 20 rows per leaf, no row or column sampling, deterministic=True, force_row_wise=True,
  num_threads=1, seed 0.
- MLP (torch 2.8.0): inputs standardised with training-only mean and sd; 2 hidden layers of 64 ReLU units;
  Adam, learning rate 1e-3, 500 full-batch epochs; target standardised by its training sd.

Fixed seeds (R08, interfaces v0.6 section 4): SEED = 0 for LightGBM (`seed`, which also sets its
bagging/feature/data seeds) and for torch (`torch.manual_seed`, CPU and CUDA), which fixes the MLP's initial
weights; training is full-batch, so there is no data order to randomise. `torch.use_deterministic_algorithms`
is switched on with warn_only=True: CUDA kernels without a deterministic version are allowed within contract
check C7's 1% tolerance, as interfaces section 4 permits.

New (12 Nov, relay leg 2): deterministic mode is switched on only during NN fit and predict and the previous
setting is restored afterwards, so a later version in the same process (Chronos-2) runs as it would alone
(review R29). CUBLAS_WORKSPACE_CONFIG=":4096:8" is set (if not already set) when this module is imported,
before torch is imported here, so cuBLAS matrix products in the NN can be deterministic (review R30). It is an
environment variable, so it is process-wide and only takes effect if no cuBLAS handle exists yet; remaining
CUDA nondeterminism stays within C7's 1% tolerance. New (12 Nov, relay leg 6): the runner now sets the same
value once, before it imports torch, for every GPU version (review R33), so under the runner this module's
setdefault changes nothing; it is kept only so ml.py used on its own still gets the setting.
"""
from __future__ import annotations

import os
from contextlib import contextmanager

os.environ.setdefault("CUBLAS_WORKSPACE_CONFIG", ":4096:8")      # R30; the runner sets it first (R33), so harmless

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

from ..common import load_demand, fold_days, target_intervals, horizon_steps, STEP_MIN

SEED = 0
N_LAGS = 12                      # the last hour of complete 5-minute intervals
QUANTILE = 0.99
LGBM_ROUNDS = 200
LGBM_PARAMS = dict(learning_rate=0.05, num_leaves=15, min_data_in_leaf=20, bagging_fraction=1.0,
                   feature_fraction=1.0, deterministic=True, force_row_wise=True, num_threads=1,
                   seed=SEED, verbose=-1)     # native API: the pinned set has no scikit-learn
NN_HIDDEN, NN_EPOCHS, NN_LR = 64, 500, 1e-3
FEATURES = [f"lag{k}_minus_last" for k in range(2, N_LAGS + 1)] + ["yesterday_minus_last", "tod_sin", "tod_cos"]

FROZEN_TRAIN_DAYS = {"burstgpt": 28, "burstgpt_conv": 28}   # D92 / v0.6 §5.2.4: train on days 0-27, then freeze
ALLOW_CPU_ENV = "CF_ALLOW_CPU_FOR_GPU_VERSIONS"   # R56: set by runner --allow-cpu-for-gpu-versions (debug)
_FITTED: dict = {}               # (model, goal, series, fold, lead_min) -> fitted model; never refit (section 4)


def clear() -> None:
    """Forget every fitted model. The runner calls this before each energy repeat so training is measured."""
    _FITTED.clear()


def features(y: pd.Series, targets: pd.DatetimeIndex, lead_min: int) -> tuple[np.ndarray, np.ndarray]:
    """(X, last) for each target. Reads only y at times strictly before each decision time (T1).

    Missing input values give NaN rows; callers decide whether that is allowed."""
    step = pd.Timedelta(minutes=STEP_MIN)
    last_start = targets - pd.Timedelta(minutes=lead_min) - step          # [t-5, t)
    lags = np.column_stack([y.reindex(last_start - (k - 1) * step).to_numpy(dtype=float)
                            for k in range(1, N_LAGS + 1)])
    last = lags[:, 0]
    yesterday = y.reindex(targets - pd.Timedelta(days=1)).to_numpy(dtype=float)
    minute = (targets.hour * 60 + targets.minute).to_numpy(dtype=float)
    angle = 2 * np.pi * minute / 1440
    X = np.column_stack([lags[:, 1:] - last[:, None], yesterday - last, np.sin(angle), np.cos(angle)])
    return X, last


def training_rows(series: str, fold: int, lead_min: int, y: pd.Series | None = None):
    """(X, target, last) from the training days only (T2, T4); rows needing earlier data are dropped."""
    d = fold_days(series, fold)
    start, end = d["train_start"], d["train_end"] + pd.Timedelta(days=1)
    if series in FROZEN_TRAIN_DAYS:                                   # sprint D5: one frozen 28-day model
        frozen_end = start + pd.Timedelta(days=FROZEN_TRAIN_DAYS[series])
        if end < frozen_end:
            raise ValueError(f"{series} fold {fold}: train_end is before the frozen {FROZEN_TRAIN_DAYS[series]}-day "
                             "training window ends; the tune day would be a training day")
        end = frozen_end
    y = load_demand(series) if y is None else y
    train = y[(y.index >= start) & (y.index < end)]                    # nothing after train_end is visible
    targets = train.index
    X, last = features(train, targets, lead_min)
    target = train.reindex(targets).to_numpy(dtype=float) - last
    keep = np.isfinite(X).all(axis=1) & np.isfinite(target)
    if keep.sum() < 50:
        raise ValueError(f"Only {int(keep.sum())} complete training rows for {series} fold {fold}")
    return X[keep], target[keep]


def _fit_lgbm(X, target, goal):
    import lightgbm as lgb
    params = dict(LGBM_PARAMS, **({"objective": "quantile", "alpha": QUANTILE} if goal == "q99"
                                  else {"objective": "regression"}))
    data = lgb.Dataset(np.asarray(X, dtype=float), label=target, feature_name=FEATURES, free_raw_data=False)
    return lgb.train(params, data, num_boost_round=LGBM_ROUNDS)


@contextmanager
def _deterministic():
    """Deterministic torch algorithms inside the block only; the previous setting is restored (R29)."""
    import torch
    prev, prev_warn = torch.are_deterministic_algorithms_enabled(), torch.is_deterministic_algorithms_warn_only_enabled()
    torch.use_deterministic_algorithms(True, warn_only=True)
    try:
        yield
    finally:
        torch.use_deterministic_algorithms(prev, warn_only=prev_warn)


def gpu_device(device: str | None, versions: str) -> str:
    """The device for a GPU version (D52): cuda, or the CPU only on the debug path (R56); never a silent fallback."""
    import torch
    device = device or ("cuda" if torch.cuda.is_available() else "cpu")
    if not str(device).startswith("cuda") and os.environ.get(ALLOW_CPU_ENV) != "1":
        raise RuntimeError(f"{versions} must run on a CUDA GPU (decided, D52), got device {device!r}; for "
                           f"debugging use runner --allow-cpu-for-gpu-versions (sets {ALLOW_CPU_ENV}=1)")
    return device


class _MLP:
    """Small fully connected network; scaling constants come from training rows only (T4)."""

    def __init__(self, X, target, goal, device=None):
        with _deterministic():
            self._fit(X, target, goal, device)

    def _fit(self, X, target, goal, device):
        import torch
        self.device = gpu_device(device, "nn/nn_q99")                    # R56: no silent CPU fallback
        torch.manual_seed(SEED)
        self.mu, self.sd = X.mean(axis=0), X.std(axis=0)
        self.sd[self.sd == 0] = 1.0
        self.t_sd = float(target.std()) or 1.0
        x = torch.tensor((X - self.mu) / self.sd, dtype=torch.float32, device=self.device)
        t = torch.tensor(target / self.t_sd, dtype=torch.float32, device=self.device)[:, None]
        self.net = torch.nn.Sequential(torch.nn.Linear(X.shape[1], NN_HIDDEN), torch.nn.ReLU(),
                                       torch.nn.Linear(NN_HIDDEN, NN_HIDDEN), torch.nn.ReLU(),
                                       torch.nn.Linear(NN_HIDDEN, 1)).to(self.device)
        opt = torch.optim.Adam(self.net.parameters(), lr=NN_LR)
        for _ in range(NN_EPOCHS):
            opt.zero_grad()
            err = t - self.net(x)
            loss = torch.maximum(QUANTILE * err, (QUANTILE - 1) * err).mean() if goal == "q99" else (err ** 2).mean()
            loss.backward()
            opt.step()
        self.net.eval()

    def predict(self, X):
        import torch
        with _deterministic(), torch.no_grad():
            x = torch.tensor((X - self.mu) / self.sd, dtype=torch.float32, device=self.device)
            return self.net(x).cpu().numpy()[:, 0] * self.t_sd


def fit(series: str, fold: int, lead_min: int = 10, goal: str = "exact", model: str = "lgbm",
        device: str | None = None, y: pd.Series | None = None):
    """Fit the `goal` model once on the training days (cached). A `*_q99` call fits only the 99% model (D52)."""
    if model not in ("lgbm", "nn") or goal not in ("exact", "q99"):
        raise ValueError("model must be lgbm or nn, goal exact or q99")
    key = (model, goal, series, fold, lead_min)
    if key not in _FITTED:
        X, target = training_rows(series, fold, lead_min, y)
        _FITTED[key] = _fit_lgbm(X, target, goal) if model == "lgbm" else _MLP(X, target, goal, device)
    return _FITTED[key]


def twin_points(twin_version: str, series: str, fold: int, lead_min: int, targets: pd.DatetimeIndex,
                twin_file=None) -> np.ndarray:
    """`point_tokens` for `targets` from the exact twin's saved forecast file (D52, R40); never fits anything.

    `twin_file` defaults to runner.forecast_path(simulator.ROOT, twin_version, ...). A missing file, a missing
    target, a different decision time or horizon, or a non-finite point raises, never a silent fallback.
    Provenance (which code commit wrote the file) is checked by the runner before the call, runner.check_twin
    (R68); called directly (tests), this function does not check it."""
    from pathlib import Path
    if twin_file is None:
        from .. import simulator
        from ..runner import forecast_path
        twin_file = forecast_path(Path(simulator.ROOT), twin_version, series, fold, lead_min)
    twin_file = Path(twin_file)
    if not twin_file.exists():
        raise FileNotFoundError(f"{twin_version}_q99 needs its exact twin's forecasts {twin_file} (D52: point "
                                f"forecast from the twin's saved file); run {twin_version} first or with it")
    tw = pd.read_csv(twin_file).set_index("target_start_utc")
    keys = targets.strftime("%Y-%m-%dT%H:%M:%SZ")
    missing = keys.difference(tw.index)
    if len(missing):
        raise ValueError(f"{twin_file} has no row for {len(missing)} target(s), first {missing[0]}")
    rows = tw.loc[keys]
    decisions = (targets - pd.Timedelta(minutes=lead_min)).strftime("%Y-%m-%dT%H:%M:%SZ")
    if (rows["decision_time_utc"].to_numpy() != decisions.to_numpy()).any() or \
            (rows["horizon_steps"] != horizon_steps(lead_min)).any():
        raise ValueError(f"{twin_file} has other decision times or horizon than lead {lead_min} min")
    point = rows["point_tokens"].to_numpy(dtype=float)
    if not np.isfinite(point).all():
        raise ValueError(f"{twin_file} has missing point_tokens")
    return point


def forecast(series: str, fold: int, lead_min: int = 10, goal: str = "exact", days=("tune", "test"),
             model: str = "lgbm", device: str | None = None, y: pd.Series | None = None,
             twin_file=None) -> pd.DataFrame:
    """Forecast every 5-minute interval of the named days (interfaces section 4). Never refits.

    goal "q99": `q99_tokens` from the 99% model, `point_tokens` from the twin's saved file (twin_points)."""
    y = load_demand(series) if y is None else y
    targets = target_intervals(series, fold, days)
    point = twin_points(model, series, fold, lead_min, targets, twin_file) if goal == "q99" else None
    fitted = fit(series, fold, lead_min, goal, model, device, y)
    X, last = features(y, targets, lead_min)
    if not np.isfinite(X).all():
        bad = targets[~np.isfinite(X).all(axis=1)][0]
        raise ValueError(f"Missing observed demand before the decision time for target {bad}")
    pred = fitted.predict(X) + last
    out = pd.DataFrame({"decision_time_utc": targets - pd.Timedelta(minutes=lead_min),
                        "target_start_utc": targets})
    out["horizon_steps"] = horizon_steps(lead_min)
    out["point_tokens"] = point if goal == "q99" else pred
    out["q99_tokens"] = pred if goal == "q99" else np.nan
    for c in ("decision_time_utc", "target_start_utc"):
        out[c] = out[c].dt.strftime("%Y-%m-%dT%H:%M:%SZ")
    return out


VERSIONS = {
    "lgbm": lambda series, fold, lead_min=10, **kw: forecast(series, fold, lead_min, "exact", model="lgbm", **kw),
    "lgbm_q99": lambda series, fold, lead_min=10, **kw: forecast(series, fold, lead_min, "q99", model="lgbm", **kw),
    "nn": lambda series, fold, lead_min=10, **kw: forecast(series, fold, lead_min, "exact", model="nn", **kw),
    "nn_q99": lambda series, fold, lead_min=10, **kw: forecast(series, fold, lead_min, "q99", model="nn", **kw),
}
FIT = {
    "lgbm": lambda series, fold, lead_min=10, **kw: fit(series, fold, lead_min, "exact", "lgbm", **kw),
    "lgbm_q99": lambda series, fold, lead_min=10, **kw: fit(series, fold, lead_min, "q99", "lgbm", **kw),
    "nn": lambda series, fold, lead_min=10, **kw: fit(series, fold, lead_min, "exact", "nn", **kw),
    "nn_q99": lambda series, fold, lead_min=10, **kw: fit(series, fold, lead_min, "q99", "nn", **kw),
}
