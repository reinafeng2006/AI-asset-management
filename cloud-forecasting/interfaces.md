> **What this file is for:** the exact file formats and function signatures that let David, Steven and Reina work independently and still plug together: demand data, folds, parameters, forecasts, energy logs, simulator calls and run results. **New:** draft v0.7 (12 Nov 2026): D52 decisions written in; ready for approval (D-AP4). New (18 Nov, relay leg 15; no version change): §5 and §8 charge each test day training kWh ÷ 28 + forecasting kWh (`RETRAIN_INTERVAL_DAYS` in `src/headroom.py`), replacing "in full"; `measured_kwh_share` weights `train` rows the same way (follows D87's charged energy; level-2 choice, R124). New (14 Nov, relay leg 13; no version change): in §8's matched comparison, `net_saved_kwh` at s* uses one fixed copy-yesterday baseline for every version, its idle kWh at its own 1% target, minus the version's interpolated idle kWh and its extra model energy (decided, D74, D75; R114), and a point with no achieved share is not counted (R116). New (13 Nov, relay leg 12; no version change): §8 adds the matched comparison `results/matched.csv` (`src/matched.py`): each version's spare server-hours, idle kWh and net saving read at achieved shortage s* = 1% (main) and 0.5% by interpolation, "not comparable at s*" when not bracketed, non-monotone brackets flagged (implements D72; R109). Also in leg 12: §6 adds the re-simulate command (`src/resimulate.py`): it re-tunes and re-simulates from saved forecasts at another shortage target with no refit and no forecast or energy files, checks forecast provenance (record, SHA-256, no debug, and no change since the forecast's commit in `data/processed/`, `params.yaml` or `src/simulator.py`; other changes are allowed and logged), and refuses a `run_id` already written; §7 adds its log `results/resimulations.csv` (approval, both commits, changed paths) (implements D67, D72; R103). New (13 Nov, relay leg 10; no version change): §8 keys and output include `shortage_target`, so a run is compared only with copy-yesterday at the same target (implements D67; R94). New (13 Nov, relay leg 9; no version change): §8 `energy_basis` gross as main is decided (D66; R72), no longer proposed. §6–§7: `tune_margin` and `simulate` take `shortage_target` and `runs.csv` records it (decided, D67; R85), and `simulate` also writes per-block results to `results/runs_blocks.csv` (D65 item 1; R80; the file format is a level-2 choice reported to David). Relay leg 6 (12 Nov; no version change): §8 adds `net_saved_kwh` and the reading order net saving → headroom and break-even → spare server-hours (decided, D56; R53), `measured_kwh_share` (R17), and one idle baseline per repeat for the net basis (R16). Relay leg 5 note (no version change): §6–§7 now match `simulator.py`: `tune_margin` takes `capacity_scale` (R45), `runs.csv` gets the `fractional_spare_server_hours` check column (R46), and assume-unchanged/skip-worktree files count as dirty (R31). Parts D52 decided are marked "(decided, D52)": D-IN5 accepted (component column, separate `tune` phase, weighted capacity), `demand_measure` = weighted (input-only and output-only are checks), the device per version, "fit once, then filter forward", the margin search, re-tuning the margin at each capacity scale (5-point grid), and C3 scaling. Parts it did not decide keep their "proposed" marker. v0.6 (12 Nov 2026, Reina's role M3): fixes needed before Block 2, each marked "v0.6, proposed" and pending agreement of all three (§9). They are: the demand measure is fixed before any forecast and the data rebuilt for it (§1); `w` and all capacity values change together (§3); `forecast()` gets a `days` argument so tune and test passes are timed separately (§4); the statsforecast calls that update ETS and ARIMA without refitting, checked in the 2.0.3 source (§4); a `FIT`/`clear()` rule so training is timed separately (§4); fixed random seeds (§4); a device for each version (§5, team decision T34); results only from a clean working tree, with the forecast commit kept in the energy `note` (§7, simulator change pending, David); the CodeCarbon CPU formula corrected (§5); and headroom carries the shortage rates and a meaning for negative values (§8). Open items for Block 3 stay on the board (T40–T46). If rejected, those parts revert to v0.5. v0.5 (11 Nov 2026, David): fixes found in a review of v0.4, each marked "v0.5, proposed" and pending agreement of all three (§9): a margin-search bound that is always feasible and a grid anchored at 0 (§6), lead time in energy file names (§5), one `demand_measure` per results tree (§1), and clarifications of test-day bounds, empty vs 0, `short_minute_pct`, WAPE for q99 versions, net energy and `control_hod` headroom. One open question is listed in §6 (margin under capacity variations). If rejected, those parts revert to v0.4. v0.4 (10 Nov 2026, Reina's role M3) adds Steven's three requested changes as **proposals pending H1 decision D-IN5**, each marked "v0.4, pending D-IN5": energy logs get a `component` column and a separate `tune` phase (§5), weighted demand gets its own capacity (§3), and headroom is specified to match `src/headroom.py` (§8). If D-IN5 is rejected, those marked parts revert to v0.3. v0.3 specified the margin search, the "fit once, then filter forward" rule and the `params_status` values; v0.2 corrected `horizon_steps`. This file supersedes the old "Interfaces" list in schedule.md. It is frozen when the team approves it at the H1 meeting (planned for 10 Nov, not yet held on 12 Nov), and from then on changes only if all three agree.

# Interfaces (draft v0.7)

**Status:** draft v0.7 (12 Nov 2026): D52 decisions written in; ready for approval (D-AP4).

All paths are relative to `cloud-forecasting/`. CSV files are UTF-8, comma-separated, with a header row. Owners are listed in `schedule.md`, "Code and file owners".

## 0. Conventions

| Item | Convention |
| --- | --- |
| Time | UTC, ISO 8601 with `Z`, e.g. `2024-05-15T00:05:00Z`. An interval is labelled by its **start** and is half-open: `[start, start + length)` |
| Days | A UTC calendar day `YYYY-MM-DD`. A "test day" is the half-open interval `[YYYY-MM-DDT00:00:00Z, next day T00:00:00Z)`, i.e. 1440 minutes or 288 five-minute intervals (v0.5, proposed; v0.4 wrote 23:59:59Z) |
| Demand unit | Tokens (integer). Which tokens count is set by `demand_measure` (see §1) |
| Decision step | 5 minutes. Shortage is checked every 1 minute |
| Lead time | `lead_min` ∈ {5, 10, 15}; the main analysis uses 10 |
| Energy | kWh (float); time in seconds (float) |
| Series IDs | `chat`, `coding`, `pool` (chat + coding, 12–16 May only). Later: `chat_sub<frac>_s<seed>` (subsampled, e.g. `chat_sub0.01_s1`), `burstgpt`, `alibaba_mlarge` |
| Version IDs | Exact goal: `naive_yday`, `ets`, `arima`, `lgbm`, `nn`, `chronos2`. 99% goal: `lgbm_q99`, `nn_q99`, `chronos2_q99`. No-AI control: `control_hod` |
| Missing values | Empty cell. Never 0 as a stand-in. In the demand series (§1) 0 is a real value: no requests were recorded in that interval (v0.5, proposed) |

## 1. Demand series — owner: David

**Files:** `data/processed/<series>_1min.csv` and `data/processed/<series>_5min.csv`.

| Column | Type | Meaning |
| --- | --- | --- |
| `interval_start_utc` | string (time) | Start of the interval |
| `requests` | int | Requests arriving in the interval |
| `input_tokens` | int | Sum of input (context) tokens |
| `output_tokens` | int | Sum of generated tokens |
| `demand_tokens` | int | The demand used by every model and the simulator |

- `demand_tokens` is computed according to `demand_measure` in `params.yaml`: `weighted` (= w × input + output, rounded; decided, D52, A1), with `input` and `output` as checks.
- Rows are continuous, with no gaps; an interval with no requests has 0s.
- The pool series sums chat and coding row by row over 12–16 May only.
- A 0 means the trace records no requests in that interval. The processed series cannot tell an outage in the source logs from real zero demand; this is a limitation of the source data, not a missing value (v0.5, proposed).
- **One `demand_measure` per results tree** (v0.5, proposed). The processed data, `data/processed/manifest.json`, every forecast, energy log and `runs.csv` row use the measure in `params.yaml`; the simulator refuses to run if the manifest and `params.yaml` differ. File names and `run_id` do not carry the measure, so a run with another measure goes into a separate copy of `results/`, never the same one.
- **Order** (decided, D52). The team decided `demand_measure` (A1: weighted) before any forecast is run. If it differs from the measure in `manifest.json`, David rebuilds `data/processed/` with `prepare_demand.py` (for `weighted`, with `w` from `params.yaml`) and records the commit. Every forecast is made from that commit. Forecasts made from another measure are discarded, never rescaled.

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
capacity_tps_weighted: {...}   # decided, D52 (D-IN5): output-equivalent tokens/s, for demand_measure: weighted
w: {...}                 # input-token cost relative to output token
idle_kw: {...}           # idle power of one 8xH100 server, kW
demand_measure: weighted   # input | output | weighted; decided weighted (D52, A1); the others are checks
lead_min_main: 10
shortage_target: 0.01    # max share of short minutes, tuned on tune day
```

- The simulator reads the capacity that matches `demand_measure`: `capacity_tps_input` for `input`, `capacity_tps_output` for `output`, and **`capacity_tps_weighted` for `weighted`** (decided, D52; v0.3 wrongly used `capacity_tps_input`, whose unit does not match weighted demand, walkthrough M2).
- **`w` and capacity change together** (v0.6, proposed). `w` and all three capacity values (`capacity_tps_input`, `capacity_tps_output`, `capacity_tps_weighted`) come from one fit of one serving setup; input and output capacities also use the chat token mix (relay leg 1, proposed) (Steven's `params.yaml`: capacity_tps_weighted = latency_factor ÷ decode seconds per output token, w = prefill ÷ decode seconds per token). A sensitivity run changes them together, never `w` or one capacity alone. `simulator.py` already reads `capacity_tps_weighted` for `weighted` (R02, verified).
- **Other keys** (v0.6, proposed). `params.yaml` may hold further keys (Steven's fit inputs, `latency_factor`, `pue`, `ai_efficiency_scale`). Readers ignore keys they do not use, and the simulator reads only the keys listed above.
- **Row status:** each `runs.csv` row gets the *weakest* status of the parameters it uses, in the order `verified` > `estimate` > `placeholder`. `verified` and `estimate` rows are results; an `estimate` row is reported with its source and range. A `placeholder` row is not a result and is re-simulated once the value is sourced.

## 4. Forecast function — owners: Steven (`stat.py`), David (`ml.py`), Reina (`chronos.py`)

Each model module in `src/models/` exposes a registry and one function per version. The runner calls `VERSIONS[version](series, fold, lead_min, days=...)`. Extra keyword arguments (e.g. `batch_size`) are optional and have defaults (v0.6, proposed):

```python
VERSIONS: dict[str, Callable]   # e.g. {"ets": forecast_ets, ...}

def forecast(series: str, fold: int, lead_min: int, goal: str = "exact",
             days: tuple = ("tune", "test")) -> pandas.DataFrame:
    """Train on the fold's training days, then forecast every 5-minute
    interval of the named days (default: the tune day, then the test day).
    `days` (v0.6, proposed) lets the caller run and time the tune pass and the
    test pass separately after one fit (§5). A module that keeps its fitted
    model between the two calls must not refit it."""
```

**Returned columns:**

| Column | Type | Meaning |
| --- | --- | --- |
| `decision_time_utc` | time | When the forecast is made = `target_start_utc − lead_min` |
| `target_start_utc` | time | Start of the 5-minute interval being forecast |
| `horizon_steps` | int | `lead_min / 5 + 1`: steps from the last complete interval `[t−5, t)` to the target (3 in the main analysis) |
| `point_tokens` | float | Forecast of `demand_tokens` for that interval |
| `q99_tokens` | float | 99% level; filled only for `*_q99` versions, empty otherwise. `*_q99` versions also fill `point_tokens` (v0.5, proposed: needed for `forecast_wape`) |

**Rules every model must follow** (`protocol.md` time rules T1–T4):
- Only data with `interval_start_utc < decision_time_utc` may be used as input.
- **Fit once, then filter forward** (decided, D52, D-M6). Parameters (coefficients, weights, tree splits, smoothing constants) are estimated once on the training days and never re-estimated. At each decision time the model *may* take in all observations before that time as inputs, without changing parameters: ETS and ARIMA update their state by filtering with fixed parameters. With the pinned statsforecast 2.0.3 this is `AutoETS.forward()` and `AutoARIMA.forward()`: the 2.0.3 source passes the fitted ARIMA coefficients as fixed values and reuses the fitted ETS smoothing parameters and initial state. Pass the series from `train_start` up to the decision time (v0.6, proposed; replaces a statsmodels example, a library that is not installed; Steven confirms in `stat.py`); LightGBM and the NN build lag features from observed values; Chronos-2 uses them as context. So every model forecasts `horizon_steps` ahead of its latest observation, never "2 days ahead of the end of training".
- **Season for ETS and ARIMA** (decided, D52, R21). Subtract an hour-of-day profile computed from the training days, fit non-seasonal ETS/ARIMA to the rest, then add the profile back. The same in every fold.
- **`*_q99` versions** (decided, D52, R23). A 99% version takes its point forecast from its exact twin's saved file, so no model is fitted twice.
- Hyperparameters are fixed in the code, not tuned on the tune day or the test day.
- **`FIT` and `clear()`** (v0.6, proposed; relay leg 1). A module whose versions fit parameters also exposes `FIT: dict[str, Callable]` with the same arguments as `VERSIONS` (it fits and caches, never refits) and `clear()` (it forgets the fit, so each energy repeat measures training). The runner then times a separate `train` phase; without them, fitting falls into the first forecast call, is logged as `tune`, and is left out of headroom. `ml.py` already does this; `stat.py` must follow it (`naive_yday` needs neither).
- **Fixed random seeds** (v0.6, proposed). Every source of randomness (LightGBM, the NN's initial weights and data order, Chronos-2 sampling if any) uses a seed fixed in the code and written in the module docstring. GPU kernels that are not deterministic are allowed, within contract check C7's tolerance (1% for the NN).
- Scaling or normalisation constants that are part of a fitted model are fitted on training days only. Normalisation computed only from the input window itself (data before the decision time), as Chronos-2 does internally, is allowed.

The forecast is saved by the caller to `results/forecasts/<version>_<series>_fold<k>_lead<L>.csv` with the same columns. `control_hod` reuses the `naive_yday` forecasts; the hour-of-day margin is applied by the simulator.

## 5. Energy logs — every model owner; rules by Steven

**File:** `results/energy/<version>_<series>_fold<k>_lead<L>.csv` (v0.5, proposed: v0.4 had no lead time, so runs at 5, 10 and 15 minutes overwrote one file). Trial and check output goes to `results/trials/` instead.

**One row per component** (decided, D52, D-IN5). A measured number and an estimated number are never added together in one row.

| Column | Type | Meaning |
| --- | --- | --- |
| `version`, `series`, `fold`, `lead_min` | — | As above (`lead_min` v0.5, proposed). Versions computed by the same call (e.g. `chronos2` and `chronos2_q99`) each get their own rows with the same values |
| `phase` | string | `train`: fitting on the training days, once per fold, logged in full; headroom charges each test day 1/28 of it (decided, D87). `forecast`: all forecasts for the **test day**. `tune`: all forecasts for the tune day (decided, D52, D-IN5: logged, but not in the main headroom). `idle_baseline`: GPU idle draw measured for 60 s right before a repeat, after a 30 s pause. To log `tune` and `forecast` separately, a model forecasts the tune day and the test day in two separately timed passes after its single fit (v0.5, proposed); a model that cannot separate them logs one `forecast` row and says so in `note` |
| `repeat` | int | 1, 2, 3 … (the median over repeats is used) |
| `seconds` | float | Wall-clock time |
| `kwh` | float | Energy of this component, **gross** (including idle draw) |
| `method` | string | `measured` or `estimated` |
| `tool` | string | e.g. `nvml`, `codecarbon` |
| `hardware` | string | Exact device name, e.g. `Tesla T4` |
| `component` | string | `gpu`, `cpu` or `ram` (decided, D52, D-IN5) |
| `timestamp_utc` | time | When the row was written, from the machine clock |
| `note` | string | Optional free text, e.g. the idle draw in W |

**Device per version** (decided, D52, R06/T34). Each version runs on one fixed device, because the device changes energy several-fold, and all run on the same Colab T4 runtime:

| Versions | Device | Energy rows |
| --- | --- | --- |
| `naive_yday`, `control_hod`, `ets`, `arima`, `lgbm`, `lgbm_q99` | CPU on the Colab machine | `cpu` and `ram`, both estimated |
| `nn`, `nn_q99`, `chronos2`, `chronos2_q99` | Colab GPU (T4) | `gpu` measured; `cpu` and `ram` estimated |

CodeCarbon's CPU and RAM figures on Colab are estimates from models, not sensors (v0.6, proposed; relay leg 1). In `cpu_load` mode the CPU power is 8 W × (0.1 + 0.9 × load³), i.e. between 0.8 W and 8 W, and the RAM is a fixed 10 W model (review round 2, checked in CodeCarbon 3.0.7 and 3.3.2). So CPU-only energy is run time × (10 W + 0.8 to 8 W, depending on load), labelled estimated. A version moved to another device is a protocol amendment.

What counts and how each component is labelled is set in `notes/energy-accounting.md`: training and test-day forecasting count; hyperparameter search and Chronos-2 pre-training do not; GPU is measured with NVML, CPU and RAM are estimated with CodeCarbon. Zero-shot or trivial models (`naive_yday`, `control_hod`, `chronos2`, `chronos2_q99`) have no `train` rows. `control_hod` uses `naive_yday`'s energy.

## 6. Simulator — owner: David

```python
def tune_margin(series, fold, version, lead_min, mode, capacity_scale=1.0, shortage_target=None) -> Margin:
    """mode: 'constant' | 'hour_of_day' | 'q99_correction'.
    Searches one scalar c (tokens per 5-min interval) on the tune day only,
    at the given capacity_scale (decided D52) and shortage_target (None = params.yaml, 0.01; decided D67),
    as specified in 'Margin search' below. Constant and q99_correction -> float c;
    hour_of_day -> list of 24 floats (c + e_h)."""

def simulate(series, fold, version, lead_min, margin, capacity_scale=1.0, shortage_target=None) -> dict:
    """Apply the tuned margin to the test day; append one runs.csv row and four runs_blocks.csv rows.
    shortage_target is the target the margin was tuned at (None = params.yaml); it is recorded, not re-checked."""
```

**Re-simulate command** (new, 13 Nov, relay leg 12; implements D67 and D72; R103). From saved forecasts only:

    python -m src.resimulate --series chat --fold 1 --lead 10 --versions naive_yday,lgbm --shortage-target 0.02 [--capacity-scale 1] --approval D72

For each version it runs `tune_margin` (tune day) and `simulate` (test day) at the given target and scale. Guarantees, all checked before anything is written:
- **No refit, no forecast or energy files.** `src/resimulate.py` imports no model module and no energy meter; it writes only `simulate()`'s `runs.csv` and `runs_blocks.csv` rows and one row per `run_id` in `results/resimulations.csv` (§7).
- **Provenance, narrowed for re-simulation** (`resimulate.check_forecast`; the AI's level-2 choice in the leg 12 repair round, David may veto). Every forecast file read (`naive_yday`'s for `control_hod`) needs its `.meta.json` record (R68), an unchanged SHA-256 and no debug flag. Between its recorded commit and the current commit, nothing may change in `data/processed/`, `params.yaml` or `src/simulator.py` (the simulation inputs). Other paths may differ; they are listed in the log's `changed_paths` (§7). The working tree must be clean outside `results/` (R07). The runner's own twin rule (`runner.check_twin`, whole tree outside `results/`) is unchanged.
- **No duplicate target.** A `run_id` already in `runs.csv`, `runs_blocks.csv` or `resimulations.csv` is refused for all requested versions before any row is written. So the 1% rows written by the runner are never re-simulated at 1%.
- `--shortage-target` is required and must be in (0, 1). `--capacity-scale` must be positive.
- **Partial failure.** Versions are written one at a time. If a later version fails, the earlier versions' rows stay written, and rerunning the same `--versions` list is refused as a duplicate: rerun only the remaining versions.

| Version type | `mode` | Planned demand per interval |
| --- | --- | --- |
| Exact-goal versions | `constant` | `point_tokens + margin` |
| `control_hod` | `hour_of_day` | `naive_yday` point forecast + `margin[hour]` |
| `*_q99` | `q99_correction` | `q99_tokens + margin` |

`planned` is floored at 0 before computing `servers_on`.

**Margin search (all modes; T5: tune day only).**
1. **Target.** Allowed short minutes on the tune day: `K = floor(shortage_target × minutes_in_day) = floor(0.01 × 1440) = 14` for the main target. For the trade-off curve the same search runs at `shortage_target` 0.005 (`K = 7`) and 0.02 (`K = 28`) and the test day is re-simulated at each, from the same saved forecasts; winners are decided only at 0.01 (decided, D67; `tune_margin`, `simulate` and the runner's `--shortage-target` take it, R85). `shortage_target` must be in (0, 1).
2. **One scalar.** Every mode searches a single scalar `c` (tokens per 5-min interval). Constant and q99 modes use `margin = c`. `control_hod` uses `margin[h] = c + e_h` (step 3).
3. **Hour-of-day shape for `control_hod`.** `e_h` = the 99th percentile of the `naive_yday` error (`actual − forecast`) over the 5-min intervals in UTC hour h of the **training days** for which a previous day exists. In fold 1 only the second training day has a previous day, so each `e_h` rests on 12 errors; this is reported as a limitation of the control in fold 1. The shape is fixed from training data, and only the level `c` is tuned. This replaces "24 separately smallest margins", which has no single answer and per hour would force zero short minutes.
4. **Domain and sign.** `c` may be negative in every mode, since a forecaster may over-predict. The search interval is `[−U, U]` with `U = 5 × max tune-day 1-min demand_tokens + max(0, −min base)`, where `base` is the planned demand before `c` (point forecast, `q99_tokens`, or `naive_yday` point + `e_h`) (decided, D52, D-M7). Why: shortage is checked per minute, and each minute gets 1/5 of an interval's capacity. v0.4 used the max 5-min total, which a one-minute burst or a negative forecast can leave short, so step 6 could fire on valid data. With the new `U`, every interval at `c = U` plans at least 5 × the busiest minute, so no minute is short.
5. **Method.** The number of short minutes cannot increase as `c` grows, because `servers_on` cannot decrease. So use bisection on `c` over the grid `c = n × step`, `step = 0.01 × capacity_tps × capacity_scale × 300` tokens (1/100 of one server-interval), **anchored at 0** so the result does not depend on `U` (decided, D52, D-M7), from the smallest grid value ≥ −U to the smallest grid value ≥ U. Return the **smallest grid value** with at most K short minutes. Ties go to the smallest `c`.
6. **Edge cases.** By construction `c = U` has no short minutes (step 4). The check stays as a guard: if it ever fails, stop that run and report it as a pause trigger (protocol §9).
7. **Same fit.** The tune-day forecasts come from the same fitted model as the test-day forecasts (T2). The margin is then applied unchanged to the test day.
8. **Margin under capacity variations** (decided, D52, T40). The margin is re-tuned at each `capacity_scale` of the 5-point grid ×2, ×1, ½, ¼, 1/10, so the short-minute rate is held near 1% at each (`tune_margin` takes `capacity_scale` (decided, D52; in `simulator.py` since R45); the search and the grid step in step 5 use the scaled capacity).

**Formulas:**
- `servers_on = ceil(planned / (capacity_tps × capacity_scale × 300))`
- A minute is **short** if `demand_tokens_1min > 60 × capacity_tps × capacity_scale × servers_on`.
- `spare = servers_on − ceil(actual_5min / (capacity_tps × capacity_scale × 300))`, floored at 0.
- `spare_server_hours = Σ spare × 5/60`
- `idle_kwh = spare_server_hours × idle_kw`, valid only under the switch-off assumption.
- **Counting waste** (decided, D52, D-M10). Whole spare servers (`spare` above) are the headline. Fractional unused capacity (`servers_on − actual_5min / (capacity_tps × capacity_scale × 300)`, floored at 0) is reported as a check, in the `runs.csv` column `fractional_spare_server_hours` = Σ fractional unused capacity × 5/60: spare capacity in server-hours without rounding the need up to whole servers (§7; R46).

## 7. Run results — written by `simulate()`; append-only

**File:** `results/runs.csv`. One row per (series, version, fold, lead time, variation).

| Column | Type | Meaning |
| --- | --- | --- |
| `run_id` | string | `<version>_<series>_f<k>_L<lead>_c<capacity_scale>_t<shortage_target>`, e.g. `naive_yday_chat_f1_L10_c1.0_t0.01` (the `_t` part since R85) |
| `series`, `version`, `fold`, `test_day`, `lead_min` | — | As above |
| `goal` | string | `exact`, `q99` or `control` |
| `capacity_scale` | float | 1.0 main; 2.0, 0.5, 0.25 and 0.1 for the variations (5-point grid, decided, D52) |
| `shortage_target` | float | Target the margin was tuned at: 0.01 main; 0.005 and 0.02 for the trade-off curve (decided, D67; R85) |
| `demand_measure` | string | `input`, `output` or `weighted` |
| `margin` | string | JSON: a number, or a list of 24 numbers |
| `short_minute_pct` | float | Share of test-day minutes that were short, as a **fraction** 0–1, despite the name (target ≤ 0.01) (v0.5, proposed: matches `simulator.py`) |
| `spare_server_hours` | float | Over the test day |
| `fractional_spare_server_hours` | float | Over the test day: spare capacity in server-hours without rounding the need up to whole servers, Σ max(0, `servers_on` − `actual_5min` / (`capacity_tps` × `capacity_scale` × 300)) × 5/60 (§6). A check on `spare_server_hours`, which is the headline (decided, D52, D-M10; R46) |
| `idle_kwh` | float | Over the test day, switch-off assumption |
| `forecast_wape` | float | Σ\|point − actual\| ÷ Σ actual over the test day's 5-min intervals. Always the point forecast, also for `*_q99` versions; empty if Σ actual = 0 (v0.5, proposed: matches `simulator.py`) |
| `params_status` | string | `verified`, `estimate` or `placeholder`: the weakest status among the parameters used (§3) |
| `code_commit` | string | Git hash of the code that produced the row. Rows are written only from a clean working tree, so the hash fully describes code, data and `params.yaml`. `simulate()` refuses to write otherwise (implemented in `simulator.py:388`, `:428`; R07, verified; files flagged assume-unchanged or skip-worktree outside `results/` are refused too, R31). `code_commit` is the commit at simulation time; the commit that produced the forecasts is recorded in the version's energy-log `note` (the runner already writes it there). A later re-simulation from saved forecasts (e.g. Block 3 capacity variations) lists both commits in `project/decisions.md` (v0.6, proposed; relay leg 1). The re-simulate command (§6) also writes both commits to `results/resimulations.csv` (R103) |
| `run_timestamp_utc` | time | When the row was written |

Energy columns are not in `runs.csv`; headroom joins `runs.csv` with the energy logs.

**Per-block file** (D65 item 1; R80; format chosen in relay leg 9, reported to David for veto): `results/runs_blocks.csv`, append-only, written by `simulate()` with its `runs.csv` row (a `run_id` already in either file is refused before either is written). Four rows per `run_id`, one per fixed 6-hour UTC block of the test day: 00–06, 06–12, 12–18, 18–24 (the trace's local time zone is not known). Each block uses the same per-interval values as the daily row, so over the four blocks `short_minutes` sums to `short_minute_pct` × 1440 and `spare_server_hours`, `fractional_spare_server_hours` and `idle_kwh` sum to the daily values. Forecaster energy is not split by block here; how a per-block net saving counts it is not specified yet (open, §8 owner).

| Column | Type | Meaning |
| --- | --- | --- |
| `run_id`, `series`, `version`, `fold`, `test_day`, `lead_min`, `goal`, `capacity_scale`, `shortage_target`, `demand_measure` | — | Copied from the `runs.csv` row |
| `block_utc` | string | `00-06`, `06-12`, `12-18` or `18-24` |
| `block_start_utc` | time | Start of the block, e.g. `2024-05-15T12:00:00Z` |
| `block_minutes` | int | Minutes in the block (360) |
| `short_minutes` | int | Short minutes in the block (§6 formula) |
| `short_minute_share` | float | `short_minutes ÷ block_minutes`, a fraction 0–1; a block-level comparison needs both versions inside the reliability band within the block (D65 item 1) |
| `spare_server_hours` | float | Whole spare servers × 5/60 over the block's intervals |
| `fractional_spare_server_hours` | float | As in `runs.csv`, over the block (check) |
| `idle_kwh` | float | `spare_server_hours × idle_kw`, switch-off assumption |
| `params_status`, `code_commit`, `run_timestamp_utc` | — | Copied from the `runs.csv` row |

**Re-simulation log** (new, 13 Nov, relay leg 12; R103; format chosen by the fixer, reported to David for veto): `results/resimulations.csv`, append-only, one row per `run_id` written by the re-simulate command (§6), appended just before its `simulate()` call and removed again if that call fails. `runs.csv` rows from the runner have no row here.

| Column | Type | Meaning |
| --- | --- | --- |
| `run_id` | string | As in `runs.csv` |
| `approval` | string | `--approval` decision ID of the re-simulation |
| `forecast_file` | string | Forecast file read, relative to `cloud-forecasting/` (`naive_yday`'s for `control_hod`) |
| `forecast_sha256`, `forecast_commit`, `forecast_approval` | string | From that file's `.meta.json` record (R68) |
| `simulate_commit` | string | Current commit, as in `runs.csv` `code_commit` |
| `changed_paths` | string | Paths (from the git repository root) outside `results/` that differ between `forecast_commit` and `simulate_commit`, separated by `;`; empty if the commits are equal. Never includes the guarded simulation inputs (§6) |
| `timestamp_utc` | time | When the log row was written |

## 8. Headroom — owner: Reina

**File:** `results/headroom.csv`, built by `src/headroom.py` from `runs.csv` and the energy logs (v0.4: this section now matches the code).

**Per model and fold:** for each phase, sum the components of each repeat, take the median over repeats, then add `train` ÷ 28 + `forecast` (decided, D87; `RETRAIN_INTERVAL_DAYS` = 28 in `src/headroom.py`; it replaces D52's "train counted in full"). This is the model energy charged to the test day, for every trained version; versions with no `train` rows (`naive_yday`, `control_hod`, Chronos-2) are charged their forecast only. `tune` is left out of the main figure. `extra_model_kwh`, `net_saved_kwh`, `headroom` and the matched comparison's X all use this model energy.

| Column | Meaning |
| --- | --- |
| `series`, `version`, `fold`, `lead_min`, `capacity_scale`, `shortage_target`, `demand_measure` | Keys. A run is compared only with the `naive_yday` run with the same keys; `shortage_target` comes from `runs.csv`, so rows at 0.005, 0.01 and 0.02 are kept apart and the main figures use 0.01 (implements D67; R94, relay leg 10) |
| `energy_basis` | `gross` (main) or `net` (check: GPU energy minus the idle floor measured just before each repeat, floored at 0; CPU and RAM rows stay in unchanged). Gross at `ai_efficiency_scale` 1 decides the winner rule and headroom; net and C3 are checks; if gross and net conclusions differ, both are reported and gross stays main (decided, D66; R72; matches `src/headroom.py`). Each GPU row needs exactly one `idle_baseline` row with the same `version`, `series`, `fold`, `lead_min` and `repeat` (the runner writes one per repeat, before all its phases); none or several stops the computation (R16) |
| `ai_efficiency_scale` | 1 (main), 2 or 10. Forecaster energy only is divided by this (decided, D52, C3; Steven's P-M2-4); idle power is unchanged, because scaling idle power too cancels out of the headroom ratio |
| `saved_kwh` | `idle_kwh(naive_yday) − idle_kwh(version)` on the test day |
| `extra_model_kwh` | (model energy of the version − model energy of `naive_yday`) ÷ `ai_efficiency_scale` |
| `net_saved_kwh` | `saved_kwh − extra_model_kwh`: the net energy saving under the switch-off assumption, for the row's efficiency scale and energy basis; empty if `energy_method` is `pending` (decided, D56; R53) |
| `headroom` | `saved_kwh ÷ extra_model_kwh`; empty if the denominator ≤ 0. Always empty for `control_hod`, which uses `naive_yday`'s energy (denominator 0); its `saved_kwh` is still reported (v0.5, proposed) |
| `energy_method` | `measured` (every row used was measured), `estimated` (none was), `mixed` (both), `pending` (an energy log is missing) |
| `measured_kwh_share` | Measured kWh ÷ all kWh of the version's own counted energy (`train` and `forecast` rows, all repeats, same energy basis), with `train` rows weighted by 1/28 as in the charged model energy (level-2 choice following D87, R124). Shows how much of a `mixed` figure is measured; 0 for CPU versions and `control_hod`; empty if pending (R17) |
| `params_status` | The weaker of the two runs' statuses |
| `short_minute_pct` | The version's test-day shortage share, copied from `runs.csv`. The reliability band (protocol §5) is applied when results are read, so headroom of a version outside the band is never read as valid (v0.6, proposed) |
| `baseline_short_minute_pct` | The same for `naive_yday` (v0.6, proposed) |

**Reading order** (decided, D56; R53). Every comparison is read in this order: (1) `net_saved_kwh`; (2) `headroom`, with the break-even point across the capacity grid (where headroom crosses 1, i.e. where `net_saved_kwh` crosses 0; read from the rows, not computed by the code); (3) spare server-hours from `runs.csv`, which do not depend on the switch-off assumption. The winner rule (protocol §5 rule 3) is applied to the net saving.

**Matched comparison** (new, 13 Nov, relay leg 12; implements D72; R109; format chosen by the fixer, reported to Reina for veto). **File:** `results/matched.csv`, built by `src/matched.py` (`python -m src.matched [--runs …] [--energy …] [--out …] [--main-only]`, run from `cloud-forecasting/`; prints only the row count). A curve is one version on one test day with the other keys fixed; its points are its `runs.csv` rows at the different `shortage_target` values. Points are sorted by achieved `short_minute_pct` (ties by `shortage_target`); values at s* are linearly interpolated between the last point with share ≤ s* and the first with share ≥ s*. No point on one side: `not comparable at s*`, values empty, never extrapolated. A point with an empty `short_minute_pct` is left out (R116). **Net saving at s*** (decided, D74, D75; R114; 14 Nov, relay leg 13) = B − the version's `idle_kwh` interpolated at s* − X. B is copy-yesterday's (`naive_yday`) `idle_kwh` in the `runs.csv` row at its own 1% target (`shortage_target` 0.01) with the curve's series, fold, test day, lead, capacity scale and demand measure: one B for every version and both s*. X is the version's `extra_model_kwh` from `src/headroom.py` for the row's basis and scale, (e_v − e_b)/k (D56; protocol §5 item 4; reading pending Reina's confirmation, decisions-waiting #32); it does not depend on the target (differing values stop the run); X = 0 for `naive_yday`. Net saving is not interpolated from `headroom.csv`'s per-target `net_saved_kwh`, whose baseline changes with the target; that per-target view stays for the fixed-target results. The baseline point may be changed only before any matched value is viewed (D75).

| Column | Meaning |
| --- | --- |
| `series`, `version`, `fold`, `test_day`, `lead_min`, `capacity_scale`, `demand_measure` | Curve keys |
| `energy_basis`, `ai_efficiency_scale`, `main_basis` | As above; `main_basis` is true only for gross at scale 1 (D66), the rows the winner and headroom rules use (D72 item 4) |
| `s_star`, `s_star_role` | 0.01 `main` or 0.005 `secondary` (D72 item 3) |
| `status` | `interpolated`, `exact` (a point at s*), `exact (tie_at_s_star, mean)` (several points at s*, averaged) or `not comparable at s*` |
| `n_points` | Points on the curve with a non-empty `short_minute_pct` (R116) |
| `lower_short_minute_pct`, `lower_shortage_target`, `upper_short_minute_pct`, `upper_shortage_target` | The bracketing points; empty if not comparable |
| `spare_server_hours`, `idle_kwh`, `net_saved_kwh` | Values at s*; `net_saved_kwh` = B − `idle_kwh` − X (see above; D74, D75); empty if not comparable, if copy-yesterday has no 1% row for the curve's keys, or if X is pending or missing. `naive_yday` gets a value (X = 0) when its own curve brackets s* |
| `non_monotone` | `spare_server_hours` and/or `idle_kwh` (`;`-separated) if that value rises with achieved shortage anywhere from the lower to the upper bracketing point; empty otherwise. A flagged row is a flagged comparison (D72 item 3) |
| `energy_method` | Over the curve's points: `pending` if any is pending, `mixed` if they differ, else the common value |
| `params_status` | Weakest over the curve's points |

**Negative values** (v0.6, proposed). `saved_kwh < 0` means the version kept more spare servers than copy-yesterday on that day. Its `headroom` is then negative and is reported as "no saving"; it is not averaged with positive values as if it were a smaller saving.

## 9. Changing this file

- **Before H1:** post the change in the team chat and update the version line.
- **After H1:** all three must agree; record the change in `project/decisions.md`; anyone whose code depends on the changed part re-runs their tests.
