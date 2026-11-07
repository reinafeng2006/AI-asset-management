> **What this file is for:** the exact file formats and function signatures that let David, Steven and Reina work independently and still plug together: demand data, folds, parameters, forecasts, energy logs, simulator calls and run results. **New:** draft v0.2 (7 Nov 2026, Reina's role M3); v0.2 corrects `horizon_steps` to lead/5 + 1. It expands the "Interfaces" section of schedule.md, is frozen at H1 (10 Nov), and from then on changes only if all three agree.

# Interfaces (draft v0.2)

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
- A run whose parameters have `status: placeholder` is marked `params_status = placeholder` in `runs.csv` and is not a result.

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

**Rules every model must follow** (`protocol.md` time rules):
- Only data with `interval_start_utc < decision_time_utc` may be used as input.
- The model is fitted once on the training days and not refitted between the tune day and the test day.
- Hyperparameters are fixed in the code, not tuned on the tune day or the test day.
- Any scaling is fitted on training days only.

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
    Returns the smallest margin (tokens) such that at most shortage_target
    of the tune day's minutes are short. Constant -> float;
    hour_of_day -> list of 24 floats; q99_correction -> float added to q99_tokens."""

def simulate(series, fold, version, lead_min, margin, capacity_scale=1.0) -> dict:
    """Apply the tuned margin to the test day and return one runs.csv row."""
```

| Version type | `mode` | Planned demand per interval |
| --- | --- | --- |
| Exact-goal versions | `constant` | `point_tokens + margin` |
| `control_hod` | `hour_of_day` | `naive_yday` point forecast + `margin[hour]` |
| `*_q99` | `q99_correction` | `q99_tokens + margin` (the margin may be 0 or negative) |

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
| `params_status` | string | `verified` or `placeholder` (from `params.yaml`) |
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
