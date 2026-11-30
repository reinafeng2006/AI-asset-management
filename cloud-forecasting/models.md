> **What this file is for:** the single specification of every forecasting model in the study: what each version takes in, how it is built, how it is trained, what it outputs and which of the three options it stands for. Its machine-readable block (end of file) is checked against the code by `project/automation/check_all.py`; the prose is not checked automatically and is kept current by the rule below. **New (12 Nov 2026):** first version, written from `src/models/ml.py`, `src/models/chronos.py`, `src/simulator.py` and decisions D52–D56; the prose was then corrected after an independent check (12 Nov). In `stat.py`, copy-yesterday (naive_yday) is written and was verified by a non-author check on 13 Nov (Reina's AI session; R43 part 1); ETS and ARIMA are specified but still to be written (R43 part 2). **New (12 Nov, relay leg 6):** `src/headroom.py` now writes `net_saved_kwh` and protocol §5 applies the winner rule to it (R53); `ml.py`'s 99% versions now take the point forecast from the twin's saved file (R40), and the runner refuses a twin file not recorded as made by the current code commit (R68). **New (13 Nov, relay leg 9):** option C's counting is decided and written below the options table: one cell formula for all three options and five rules for option C, including coding re-run on the pool's calendar for 15–16 May (D64; R77). The margin can be tuned at shortage targets 0.005 and 0.02 besides 0.01 (D67; R85), and `simulator.py` also writes per-block results for four 6-hour UTC blocks to `results/runs_blocks.csv` (D65 item 1; R80). **New (13 Nov, relay leg 10):** naive_yday's status now records its non-author check (R82), and `stat.py` refuses `days` other than tune and test (R83); the Seeds row now says naive_yday needs no seed (R98); the option C text now says interactions come from the 2×2×2 table (D64, D63; R90). **New (18 Nov, relay leg 15):** the Device and energy row and E in the option formula charge training kWh ÷ 28 per test day (decided, D87; R124).

**Superseded in part (30 Nov 2026, protocol v0.6, D91):** the three-option comparison (A, B, C), the winner rule and headroom below are no longer used for new work. F1 uses LightGBM (main) and copy yesterday (reference) only; see `protocol.md`, "Amendment v0.6". Kept as the record.

# Model specification

**Rule:** whoever changes a model's code changes this file in the same commit. `check_all.py` compares the machine-readable block at the end with the code and fails on any difference. Every choice here is frozen once the first approved run starts (protocol rule T3); a later change is a protocol amendment.

## The three options and the versions that stand for them

| Option | What changes | Versions compared | Headline comparison |
| --- | --- | --- | --- |
| **A. Bigger forecaster** | The forecaster; everything else is the same | `naive_yday`, `ets`, `arima`, `lgbm`, `nn`, `chronos2` (all exact goal) | `chronos2` against `naive_yday` (declared in advance, protocol §5 rule 4) |
| **B. Smarter goal** | The forecast target: the 99th percentile instead of the expected value | `lgbm_q99`, `nn_q99`, `chronos2_q99`, each against its exact twin | Each `*_q99` against its twin |
| **C. Sharing servers** | The fleet: one shared fleet for chat and coding instead of two | The same version on `pool` against the sum of `chat` and `coding` | 15–16 May only: the pool's two test days (the pool series covers 12–16 May, when both services have data) |
| No-AI control | No forecaster beyond copy-yesterday; an hour-of-day margin | `control_hod` | The no-AI control (protocol §3 item 3). It uses `naive_yday`'s energy, so its headroom is always empty; its saving is still reported (interfaces §8). Where it is shown in results is not decided yet. |

**How the options are counted (decided, D64; protocol §5 rule 4).** Every run is a cell (forecaster, goal, fleet); the common baseline is copy-yesterday, exact goal, separate fleets. N(cell) = [I(baseline) − I(cell)] − [E(cell) − E(baseline)], with I = idle kWh and E = forecaster kWh charged to the test day (training kWh ÷ 28 + forecasting kWh, D87). A = N(Chronos-2, exact, separate); B = N(m, 99%, separate) − N(m, exact, separate); C = N(m, exact, pooled) − N(m, exact, separate). Interactions come from the 2×2×2 table (D63). Five rules for option C:
1. options are compared with each other on chat + coding, 15–16 May, the only days with a pooled run;
2. coding is re-run for 15–16 May on the pool's calendar (training from 12 May), because its main folds 3–4 train from 10 May (protocol §3 item 2);
3. separate arm = chat + coding spare server-hours and idle kWh, added day by day;
4. the separate arm pays for two forecasters, the pool for one;
5. separate-arm reliability = total short minutes ÷ total minutes of both fleets; each fleet's own share is also reported.

**How results are read (D52, D56).** For each option:
1. **net energy saving** (under the switch-off assumption) = idle electricity saved against copy-yesterday − the forecaster's extra electricity;
2. **headroom** = saved ÷ extra, with the break-even point across the capacity grid, kept so that a result in which the bigger forecaster "always wins" is still informative about by how much;
3. **spare server-hours**, which do not depend on the switch-off assumption.

`src/headroom.py` writes `net_saved_kwh` per efficiency scale and energy basis (R53); the break-even point is read from those rows across the capacity grid (where `net_saved_kwh` crosses 0), not computed by the code (interfaces §8).

**Winner rule** (D52, D-M5; protocol §5 rule 3): with both versions inside the reliability band, A beats B if it is better in total over the test days **and** on at least 3 of 4 days (2 of 2 for the pool); otherwise inconclusive. D56 applies this rule to the net saving (higher is better), as protocol §5 rule 3 now says (R53). The same rule applies to headroom > 1.

## What every model shares

| Item | Rule |
| --- | --- |
| Target | Weighted demand per 5-minute interval: 0.47 × input tokens + output tokens (D52) |
| Lead time | 10 minutes. The decision for interval T is made at t = T − 10 min; the last complete interval is [t − 5, t), so the target is **3 steps** ahead. 10 minutes in the main analysis; 5 and 15 minutes (2 and 4 steps) are Block 3 variations |
| Training | Parameters are fitted **once**, on the training days only. At each decision time a model may use every observation before t as input, without changing its parameters ("fit once, then filter forward", D52) |
| Days | The tune day sets the safety margin; the test day gives the result. Neither is used for fitting |
| Folds | The main result uses all folds; a pre-declared check drops fold 1 (2 training days) (protocol §3 item 2) |
| Margin | One tuned number c per version, series, fold, lead time and capacity scale (re-tuned at each point of the capacity grid, D52; `tune_margin` in `simulator.py` takes `capacity_scale` and tunes at the scaled capacity, R45). It is the smallest value on a grid of 1/100 server-interval with at most 14 of 1,440 short minutes on the tune day (shortage_target 0.01). For the trade-off curve it is also re-tuned at shortage_target 0.005 and 0.02 from the same forecasts, recorded in `runs.csv` `shortage_target` (decided, D67; R85). It may be negative. `control_hod` applies c + e_h (24 values) |
| Seeds | `ml.py`: seed 0 for LightGBM and torch. `chronos.py` sets no seed; whether Chronos-2 inference has any randomness has not been checked (interfaces §4 asks for a seed for "Chronos-2 sampling if any"). `stat.py`: naive_yday has no randomness, so no seed; ETS/ARIMA not written yet |
| Device and energy | CPU on the Colab T4 runtime: `naive_yday`, `control_hod`, `ets`, `arima`, `lgbm`, `lgbm_q99`. GPU (T4): `nn`, `nn_q99`, `chronos2`, `chronos2_q99` (D52). Training (only for versions that fit: `ml.py` now, `stat.py` once written), the tune-day pass and the test-day pass are timed separately; `tune` is logged but left out of headroom. Each test day is charged the version's training kWh ÷ 28 + that day's forecasting kWh (decided, D87; replaces D52's "in full"). `naive_yday`, `control_hod` and Chronos-2 have no `train` phase; `control_hod` uses `naive_yday`'s energy |

## Version by version

### `naive_yday`: copy yesterday (baseline)
- **Forecast:** the demand in the same interval one day earlier, ŷ(T) = y(T − 1 day).
- **Parameters:** none. **Code:** `src/models/stat.py` (`forecast_naive_yday`; written 12 Nov, Steven's AI, R43 part 1; tests in `src/tests/test_stat.py`; verified by a non-author check on 13 Nov, Reina's AI session, R43).

### `control_hod`: no-AI control
- **Forecast:** `naive_yday`'s forecast.
- **Margin instead of one number:** for each UTC hour h, e_h = the 99th percentile of copy-yesterday's errors (actual − forecast) in that hour on the training days that have a previous day (in fold 1 only the second training day, so each e_h rests on 12 errors, a reported limitation), plus one level c tuned on the tune day. The margin in hour h is c + e_h.
- **Code:** the shape is computed in `src/simulator.py` (`hour_of_day_shape`); it uses `naive_yday`'s forecast file.

### `ets` and `arima`: statistical models
- **Season method (D52):**
  1. subtract an hour-of-day profile computed from the training days;
  2. fit a non-seasonal model to the rest;
  3. add the profile back.

  This is the same in every fold (R21: on 576 points AutoETS with season 288 chose a non-seasonal model in a synthetic check; a seasonal ARIMA with m = 288 is impractical).
- **Library:** statsforecast 2.0.3, `AutoETS` and `AutoARIMA`, fitted on the training days only. Proposed (interfaces v0.6, Steven confirms in `stat.py`): at each decision time `forward()` is given the series from `train_start` up to the decision time and filters with the fitted parameters; the module provides `FIT` and `clear()` so training is timed separately. Still to specify in `stat.py`: the profile's statistic (mean or median), its resolution (24 hourly values or 288 slots), and that the profile is also removed from the observations given to `forward()`.
- **Code:** `src/models/stat.py` (**not written yet**; Steven, R43).

### `lgbm`: gradient-boosted trees
- **Inputs (14):** the 11 most recent complete intervals before the last one, each minus the last; the same interval one day earlier minus the last; the target interval's time of day (minute of day ÷ 1440) as sin and cos.
- **Output:** the change from the last value, Δ = y(T) − y(last). The forecast is ŷ(T) = y(last) + Δ. Working with changes is meant to let the model follow a level it never saw in training (a design rationale, not tested).
- **Status:** the design was approved in D52, although `ml.py`'s docstring still calls it a proposal.
- **Model:** LightGBM 4.6.0, squared-error regression, 200 rounds, learning rate 0.05, 15 leaves, at least 20 rows per leaf, no row or column sampling, one thread, deterministic.
- **Training rows:** fold 1 has 288, from the second training day only, because the first has no "yesterday".
- **Code:** `src/models/ml.py`.

### `nn`: small neural network
- **Inputs and output:** the same 14 inputs and the same Δ target as `lgbm`. Inputs are standardised with training-day mean and sd (a zero sd is set to 1); the target is divided by its training-day sd (not centred).
- **Model:** a multilayer perceptron, 14 → 64 → 64 → 1, ReLU activations, about 5,200 parameters. Adam, learning rate 0.001, 500 full-batch epochs, mean-squared error. Deterministic mode only while fitting and predicting.
- **Code:** `src/models/ml.py`.

### `chronos2`: pre-trained time-series model (the "bigger forecaster")
- **Model:** Amazon's Chronos-2, a pre-trained transformer used **zero-shot**: no training on our data. Pinned to Hugging Face revision `29ec3766…`, used with chronos-forecasting 2.3.2.
- **Context:** every complete interval from the first training day up to the decision time.
- **Output:** quantiles 0.5 and 0.99 for the step 3 ahead, from one call. The point forecast is the median (0.5).
- **Code:** `src/models/chronos.py`. Its size (parameter count) has not been checked here.

### `lgbm_q99`, `nn_q99`, `chronos2_q99`: the 99% goal (option B)
- **LightGBM:** quantile objective with α = 0.99. **NN:** pinball loss at 0.99. **Chronos-2:** the 0.99 quantile; `chronos2_q99` runs one call that returns both quantiles (interfaces §5 lets versions computed by the same call share energy rows).
- **Planned demand:** the 99% forecast plus a correction c, tuned the same way (mode `q99_correction`), which may be negative.
- **Point forecast (for accuracy only):** taken from the exact twin's saved forecast file, so no model is fitted twice (D52). **Code status:** `ml.py` copies `point_tokens` from the twin's saved file `results/forecasts/<twin>_<series>_fold<k>_lead<L>.csv` and fits only the 99% model; a missing twin file stops the call, and the runner runs the twin first (R40, relay leg 6). `chronos.py` takes `point_tokens` from the median of its own call, so nothing is fitted twice; it does not read the twin's file.

## Machine-readable block (checked against the code)

```yaml
# check_all.py compares these values with the code. Change both in the same commit.
lead_min: 10
horizon_steps: 3
ml:
  file: cloud-forecasting/src/models/ml.py
  versions: [lgbm, lgbm_q99, nn, nn_q99]
  SEED: 0
  N_LAGS: 12
  n_inputs: 14
  QUANTILE: 0.99
  LGBM_ROUNDS: 200
  lgbm: {learning_rate: 0.05, num_leaves: 15, min_data_in_leaf: 20, bagging_fraction: 1.0, feature_fraction: 1.0}
  NN_HIDDEN: 64
  NN_EPOCHS: 500
  NN_LR: 0.001
chronos:
  file: cloud-forecasting/src/models/chronos.py
  versions: [chronos2, chronos2_q99]
  MODEL_ID: amazon/chronos-2
  MODEL_REVISION: 29ec3766d36d6f73f0696f85560a422f50e8498c
  quantile_levels: [0.5, 0.99]
stat:
  file: cloud-forecasting/src/models/stat.py
  versions: [naive_yday]
  planned: [ets, arima]
  status: naive_yday written (R43 part 1); ets and arima not written yet
control:
  hod_shape_quantile: 0.99
```
