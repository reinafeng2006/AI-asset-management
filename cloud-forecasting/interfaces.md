> **What this file is for:** the exact file formats and function signatures that let David, Steven and Reina work independently and still plug together: demand data, folds, parameters, forecasts, energy logs, simulator calls and run results. **New:** draft v0.3 (10 Nov 2026, Reina's role M3). v0.3 fixes three gaps found by the independent H1 walkthrough: the margin search and the hour-of-day control are now fully specified (§6), the rule on using new observations without refitting is explicit (§4), and `params_status` has the same three values everywhere (§3, §7). v0.2 corrected `horizon_steps` to lead/5 + 1. This file supersedes the old "Interfaces" list in schedule.md. It is frozen at H1 (10 Nov) and from then on changes only if all three agree.

# Interfaces (draft v0.3)

All paths are relative to `cloud-forecasting/`. CSV files are UTF-8, comma-separated, with a header row. Owners are listed in `schedule.md`, "Code and file owners".

## 0. Conventions

| Item | Convention |
| --- | --- |
| Time | UTC, ISO 8601 with `Z`, e.g. `2024-05-15T00:05:00Z`. An interval is labelled by its **start** and is half-open: `[start, start + length)` |
| Days | A UTC calendar day `YYYY-MM-DD`. A "test day" is 00:00:00Z–23:59:59Z |
| Demand unit | Tokens (integer). Which tokens count is set by `demand_measure` (see §1) |
| Decision step | 5 minutes. Shortage is checked every 1 minute |
| Lead time | `lead_min` ∈ {5, 10, 15}; the main analysis uses 10 |
| Energy | kWh (float); time in seconds (float) |
| Series IDs | `chat`, `coding`, `pool` (chat + coding, 12–16 May only). Later: `chat_sub<frac>_s<seed>` (subsampled, e.g. `chat_sub0.01_s1`), `burstgpt`, `alibaba_mlarge` |
| Version IDs | Exact goal: `naive_yday`, `ets`, `arima`, `lgbm`, `nn`, `chronos2`. 99% goal: `lgbm_q99`, `nn_q99`, `chronos2_q99`. No-AI control: `control_hod` |
| Missing values | Empty cell. Never 0 as a stand-in |

## 1. Demand series — owner: David

**Files:** `data/processed/<series>_1min.csv` and `data/processed/<series>_5min.csv`.

| Column | Type | Meaning |
| --- | --- | --- |
| `interval_start_utc` | string (time) | Start of the interval |
| `requests` | int | Requests arriving in the interval |
| `input_tokens` | int | Sum of input (context) tokens |
| `output_tokens` | int | Sum of generated tokens |
| `demand_tokens` | int | The demand used by every model and the simulator |

- `demand_tokens` is computed according to `demand_measure` in `params.yaml`: `input` (default until A1 is decided), `output`, or `weighted` (= w × input + output, rounded).
- Rows are continuous, with no gaps; an interval with no requests has 0s.
- The pool series sums chat and coding row by row over 12–16 May only.

## 2. Fold calendar — owner: David

**File:** `data/processed/folds.csv`

| Column | Type | Meaning |
| --- | --- | --- |
| `series` | string | Series ID |
| `fold` | int | 1, 2, … |
| `train_start` | date | First training day |
| `train_end` | date | Last training day (inclusive) |
| `tune_day` | date | Day used to tune the margin |
| `test_day` | date | Day used for results |

Test days: chat 15–18 May (folds 1–4), coding 13–16 May (folds 1–4), pool 15–16 May (folds 1–2). Fold 1 always has 2 training days; it is the fold that the pre-declared check drops (D36).

## 3. Parameters — owner: Steven

**File:** `params.yaml`. One entry per parameter:

```yaml
capacity_tps_input:      # input tokens/s one server can process
  value: null            # number; null until sourced
  unit: tokens/s
  source: ""             # citation + table/section
  range: [null, null]    # [low, high] used in sensitivity
  status: placeholder    # verified | estimate | placeholder
capacity_tps_output: {...}
w: {...}                 # input-token cost relative to output token
idle_kw: {...}           # idle power of one 8xH100 server, kW
demand_measure: input    # input | output | weighted (A1)
lead_min_main: 10
shortage_target: 0.01    # max share of short minutes, tuned on tune day
```

- The simulator reads the capacity that matches `demand_measure`: `capacity_tps_input` for `input` and `weighted`, `capacity_tps_output` for `output`.
- **Row status:** each `runs.csv` row gets the *weakest* status of the parameters it uses, in the order `verified` > `estimate` > `placeholder`. `verified` and `estimate` rows are results; an `estimate` row is reported with its source and range. A `placeholder` row is not a result and is re-simulated once the value is sourced.

## 4. Forecast function — owners: Steven (`stat.py`), David (`ml.py`), Reina (`chronos.py`)

Each model module in `src/models/` exposes a registry and one function per version:

```python
VERSIONS: dict[str, Callable]   # e.g. {"ets": forecast_ets, ...}

def forecast(series: str, fold: int, lead_min: int, goal: str = "exact") -> pandas.DataFrame:
    """Train on the fold's training days, then forecast every 5-minute
    interval of the fold's tune day AND test day."""
```

**Returned columns:**

| Column | Type | Meaning |
| --- | --- | --- |
| `decision_time_utc` | time | When the forecast is made = `target_start_utc − lead_min` |
| `target_start_utc` | time | Start of the 5-minute interval being forecast |
| `horizon_steps` | int | `lead_min / 5 + 1`: steps from the last complete interval `[t−5, t)` to the target (3 in the main analysis) |
| `point_tokens` | float | Forecast of `demand_tokens` for that interval |
| `q99_tokens` | float | 99% level; filled only for `*_q99` versions, empty otherwise |

**Rules every model must follow** (`protocol.md` time rules T1–T4):
- Only data with `interval_start_utc < decision_time_utc` may be used as input.
- **Fit once, then filter forward.** Parameters (coefficients, weights, tree splits, smoothing constants) are estimated once on the training days and never re-estimated. At each decision time the model *may* take in all observations before that time as inputs, without changing parameters: ETS and ARIMA update their state by filtering with fixed parameters (e.g. statsmodels `append(..., refit=False)` or `apply`); LightGBM and the NN build lag features from observed values; Chronos-2 uses them as context. So every model forecasts `horizon_steps` ahead of its latest observation, never "2 days ahead of the end of training".
- Hyperparameters are fixed in the code, not tuned on the tune day or the test day.
- Scaling or normalisation constants that are part of a fitted model are fitted on training days only. Normalisation computed only from the input window itself (data before the decision time), as Chronos-2 does internally, is allowed.

The forecast is saved by the caller to `results/forecasts/<version>_<series>_fold<k>_lead<L>.csv` with the same columns. `control_hod` reuses the `naive_yday` forecasts; the hour-of-day margin is applied by the simulator.

## 5. Energy logs — every model owner; rules by Steven

**File:** `results/energy/<version>_<series>_fold<k>.csv`

| Column | Type | Meaning |
| --- | --- | --- |
| `version`, `series`, `fold` | — | As above |
| `phase` | string | `train` (fitting on the training days) or `forecast` (all forecasts for the tune day and the test day) |
| `repeat` | int | 1, 2, 3 … (repeat runs; the median is used) |
| `seconds` | float | Wall-clock time |
| `kwh` | float | Energy |
| `method` | string | `measured` or `estimated` |
| `tool` | string | e.g. `codecarbon`, `nvml` |
| `hardware` | string | e.g. `MacBook M2 CPU`, `A100 40GB` |
| `timestamp_utc` | time | When the run happened |

What counts (training yes, tuning no, Chronos-2 pre-training no) is set in `notes/energy-accounting.md`.

## 6. Simulator — owner: David

```python
def tune_margin(series, fold, version, lead_min, mode) -> Margin:
    """mode: 'constant' | 'hour_of_day' | 'q99_correction'.
    Searches one scalar c (tokens per 5-min interval) on the tune day only,
    as specified in 'Margin search' below. Constant and q99_correction -> float c;
    hour_of_day -> list of 24 floats (c + e_h)."""

def simulate(series, fold, version, lead_min, margin, capacity_scale=1.0) -> dict:
    """Apply the tuned margin to the test day and return one runs.csv row."""
```

| Version type | `mode` | Planned demand per interval |
| --- | --- | --- |
| Exact-goal versions | `constant` | `point_tokens + margin` |
| `control_hod` | `hour_of_day` | `naive_yday` point forecast + `margin[hour]` |
| `*_q99` | `q99_correction` | `q99_tokens + margin` |

`planned` is floored at 0 before computing `servers_on`.

**Margin search (all modes; T5: tune day only).**
1. **Target.** Allowed short minutes on the tune day: `K = floor(shortage_target × minutes_in_day) = floor(0.01 × 1440) = 14`.
2. **One scalar.** Every mode searches a single scalar `c` (tokens per 5-min interval). Constant and q99 modes use `margin = c`. `control_hod` uses `margin[h] = c + e_h` (step 3).
3. **Hour-of-day shape for `control_hod`.** `e_h` = the 99th percentile of the `naive_yday` error (`actual − forecast`) over the 5-min intervals in UTC hour h of the **training days** for which a previous day exists. In fold 1 only the second training day has a previous day, so each `e_h` rests on 12 errors; this is reported as a limitation of the control in fold 1. The shape is fixed from training data, and only the level `c` is tuned. This replaces "24 separately smallest margins", which has no single answer and per hour would force zero short minutes.
4. **Domain and sign.** `c` may be negative in every mode, since a forecaster may over-predict. The search interval is `[−U, U]` with `U = max tune-day 5-min actual demand_tokens`.
5. **Method.** The number of short minutes cannot increase as `c` grows, because `servers_on` cannot decrease. So use bisection on `c` to a resolution of `0.01 × capacity_tps × capacity_scale × 300` tokens, which is 1/100 of one server-interval, and return the **smallest grid value** with at most K short minutes. Ties go to the smallest `c`.
6. **Edge cases.** If even `c = U` gives more than K short minutes, stop that run and report it. It should not happen, and it is a pause trigger (protocol §9).
7. **Same fit.** The tune-day forecasts come from the same fitted model as the test-day forecasts (T2). The margin is then applied unchanged to the test day.

**Formulas:**
- `servers_on = ceil(planned / (capacity_tps × capacity_scale × 300))`
- A minute is **short** if `demand_tokens_1min > 60 × capacity_tps × capacity_scale × servers_on`.
- `spare = servers_on − ceil(actual_5min / (capacity_tps × capacity_scale × 300))`, floored at 0.
- `spare_server_hours = Σ spare × 5/60`
- `idle_kwh = spare_server_hours × idle_kw`, valid only under the switch-off assumption.

## 7. Run results — written by `simulate()`; append-only

**File:** `results/runs.csv`. One row per (series, version, fold, lead time, variation).

| Column | Type | Meaning |
| --- | --- | --- |
| `run_id` | string | `<version>_<series>_f<k>_L<lead>_c<capacity_scale>` |
| `series`, `version`, `fold`, `test_day`, `lead_min` | — | As above |
| `goal` | string | `exact`, `q99` or `control` |
| `capacity_scale` | float | 1.0 main; 0.5 and 2.0 for the variations |
| `demand_measure` | string | `input`, `output` or `weighted` |
| `margin` | string | JSON: a number, or a list of 24 numbers |
| `short_minute_pct` | float | Share of test-day minutes that were short (target ≤ 1%) |
| `spare_server_hours` | float | Over the test day |
| `idle_kwh` | float | Over the test day, switch-off assumption |
| `forecast_wape` | float | Σ\|point − actual\| ÷ Σ actual over the test day's 5-min intervals |
| `params_status` | string | `verified`, `estimate` or `placeholder`: the weakest status among the parameters used (§3) |
| `code_commit` | string | Git hash of the code that produced the row |
| `run_timestamp_utc` | time | When the row was written |

Energy columns are not in `runs.csv`; headroom joins `runs.csv` with the energy logs.

## 8. Headroom — owner: Reina

**File:** `results/headroom.csv`, built by `src/headroom.py` from `runs.csv` and `results/energy/`.

| Column | Meaning |
| --- | --- |
| `series`, `version`, `fold`, `lead_min` | Keys |
| `saved_kwh` | `idle_kwh(naive_yday) − idle_kwh(version)`, same fold and settings |
| `extra_model_kwh` | Median (train + forecast) kWh of the version − the same for `naive_yday`, per test day |
| `headroom` | `saved_kwh ÷ extra_model_kwh`; empty if the denominator ≤ 0 |
| `energy_method` | `measured` if both energies were measured, else `estimated` |

## 9. Changing this file

- **Before H1:** post the change in the team chat and update the version line.
- **After H1:** all three must agree; record the change in `project/decisions.md`; anyone whose code depends on the changed part re-runs their tests.
