> **What this file is for:** the single specification of every forecasting model in the study: what each version takes in, how it is built, how it is trained, what it outputs and which of the three options it stands for. It is checked against the code on every run of `project/automation/check_all.py`, so it cannot drift. **New (12 Nov 2026):** first version, written from `src/models/ml.py`, `src/models/chronos.py`, `src/simulator.py` and decisions D52–D56. `stat.py` (copy-yesterday, ETS, ARIMA) is specified but not written yet.

# Model specification

**Rule:** whoever changes a model's code changes this file in the same commit. `check_all.py` compares the machine-readable block at the end with the code and fails on any difference. Every choice here is frozen once the first approved run starts (protocol rule T3); a later change is a protocol amendment.

## The three options and the versions that stand for them

| Option | What changes | Versions compared | Headline comparison |
| --- | --- | --- | --- |
| **A. Bigger forecaster** | The forecaster; everything else is the same | `naive_yday`, `ets`, `arima`, `lgbm`, `nn`, `chronos2` (all exact goal) | `chronos2` against `naive_yday` (named in advance, D52) |
| **B. Smarter goal** | The forecast target: the 99th percentile instead of the expected value | `lgbm_q99`, `nn_q99`, `chronos2_q99`, each against its exact twin | Each `*_q99` against its twin |
| **C. Sharing servers** | The fleet: one shared fleet for chat and coding instead of two | The same version on `pool` against the sum of `chat` and `coding` | 15–16 May only (the days both services cover) |
| No-AI control | No forecaster beyond copy-yesterday; an hour-of-day margin | `control_hod` | Reported alongside A |

**How results are read (D52, D56).** For each option:
1. **net energy saving** (under the switch-off assumption) = idle electricity saved against copy-yesterday − the forecaster's extra electricity;
2. **headroom** = saved ÷ extra, kept so that a result in which the bigger forecaster "always wins" is still informative about by how much;
3. **spare server-hours**, which do not depend on the switch-off assumption.

The winner rule is: lower total and lower on at least 3 of 4 days, otherwise inconclusive.

## What every model shares

| Item | Rule |
| --- | --- |
| Target | Weighted demand per 5-minute interval: 0.47 × input tokens + output tokens (D52) |
| Lead time | 10 minutes. The decision for interval T is made at t = T − 10 min; the last complete interval is [t − 5, t), so the target is **3 steps** ahead |
| Training | Parameters are fitted **once**, on the training days only. At each decision time a model may use every observation before t as input, without changing its parameters ("fit once, then filter forward", D52) |
| Days | The tune day sets the safety margin; the test day gives the result. Neither is used for fitting |
| Margin | One number per model, tuned on the tune day: the smallest extra capacity with at most 14 of 1,440 short minutes. It may be negative |
| Seeds | Fixed in the code (seed 0) |
| Device and energy | CPU on the Colab T4 runtime: `naive_yday`, `control_hod`, `ets`, `arima`, `lgbm`, `lgbm_q99`. GPU (T4): `nn`, `nn_q99`, `chronos2`, `chronos2_q99` (D52). Training, tune-day and test-day forecasting are timed separately |

## Version by version

### `naive_yday`: copy yesterday (baseline)
- **Forecast:** the demand in the same interval one day earlier, ŷ(T) = y(T − 1 day).
- **Parameters:** none. **Code:** `src/models/stat.py` (**not written yet**; Steven, R43).

### `control_hod`: no-AI control
- **Forecast:** `naive_yday`'s forecast.
- **Margin instead of one number:** for each UTC hour h, e_h = the 99th percentile of copy-yesterday's errors (actual − forecast) in that hour on the training days, plus one level c tuned on the tune day. The margin in hour h is c + e_h.
- **Code:** the shape is computed in `src/simulator.py` (`hour_of_day_shape`); it uses `naive_yday`'s forecast file.

### `ets` and `arima`: statistical models
- **Season method (D52):**
  1. subtract an hour-of-day profile computed from the training days;
  2. fit a non-seasonal model to the rest;
  3. add the profile back.

  This is the same in every fold, because fold 1 has only 2 training days, too few for a 288-step daily season.
- **Library:** statsforecast 2.0.3, `AutoETS` and `AutoARIMA`. Parameters are chosen by the library's automatic search on the training days only. At each decision time `forward()` updates the state with new observations and keeps the fitted parameters.
- **Code:** `src/models/stat.py` (**not written yet**; Steven, R43). It must also provide `FIT` and `clear()`, so training is timed separately.

### `lgbm`: gradient-boosted trees
- **Inputs (14):** the 11 most recent complete intervals before the last one, each minus the last; the same interval one day earlier minus the last; the time of day as sin and cos.
- **Output:** the change from the last value, Δ = y(T) − y(last). The forecast is ŷ(T) = y(last) + Δ. Working with changes lets the model follow a level it never saw in 2 training days.
- **Model:** LightGBM 4.6.0, squared-error regression, 200 rounds, learning rate 0.05, 15 leaves, at least 20 rows per leaf, no row or column sampling, one thread, deterministic.
- **Training rows:** fold 1 has 288, from the second training day only, because the first has no "yesterday".
- **Code:** `src/models/ml.py`.

### `nn`: small neural network
- **Inputs and output:** the same 14 inputs and the same Δ target as `lgbm`. Inputs and target are standardised with training-day statistics only.
- **Model:** a multilayer perceptron, 14 → 64 → 64 → 1, ReLU activations, about 5,200 parameters. Adam, learning rate 0.001, 500 full-batch epochs, mean-squared error. Deterministic mode only while fitting and predicting.
- **Code:** `src/models/ml.py`.

### `chronos2`: pre-trained time-series model (the "bigger forecaster")
- **Model:** Amazon's Chronos-2, a pre-trained transformer used **zero-shot**: no training on our data. Pinned to Hugging Face revision `29ec3766…`, used with chronos-forecasting 2.3.2.
- **Context:** every complete interval from the first training day up to the decision time.
- **Output:** quantiles 0.5 and 0.99 for the step 3 ahead, from one call. The point forecast is the median (0.5).
- **Code:** `src/models/chronos.py`. Its size (parameter count) has not been checked here.

### `lgbm_q99`, `nn_q99`, `chronos2_q99`: the 99% goal (option B)
- **LightGBM:** quantile objective with α = 0.99. **NN:** pinball loss at 0.99. **Chronos-2:** the 0.99 quantile from the same call as `chronos2`.
- **Planned demand:** the 99% forecast plus a small correction margin, tuned the same way, which may be negative.
- **Point forecast (for accuracy only):** taken from the exact twin's saved forecast file, so no model is fitted twice (D52). **Code status:** `ml.py` still refits the twin inside the same call; changing this is R40.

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
  versions: [naive_yday, ets, arima]
  status: not written yet
control:
  hod_shape_quantile: 0.99
```
