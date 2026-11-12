> **What this file is for:** which existing open-source libraries and pre-trained models can supply each rung of our forecasting ladder, so we reuse tested code instead of writing models from scratch. **New finding:** Amazon's **Chronos-2** outputs a 0.99 quantile (its config lists 0.01 … 0.99), which would fix the Chronos-Bolt problem (checklist item 1, max 0.9) without adding a margin. **Decided 6 Nov (D34):** Chronos-2 replaces Chronos-Bolt as the large model, and ARIMA is added as an industry-reference rung. Also recorded: the principle that every dataset gets the *same* ladder, with a company's reported practice added as one extra rung rather than a replacement.

# Forecasting tools for the model ladder

Checked 6 Nov 2026 by Claude. Library capabilities marked "docs" are from general knowledge and must be confirmed in the official documentation before the protocol is written. **Not independently verified.**

## Ladder rung → existing tool

| Rung | Tool | Quantile ("smarter goal") support | Status |
| --- | --- | --- | --- |
| Copy last week (seasonal naive) | Nixtla `statsforecast` `SeasonalNaive`, or 3 lines of pandas | Via conformal or empirical intervals | docs |
| Exponential smoothing | `statsforecast` `AutoETS` | Prediction intervals at chosen levels | docs |
| ARIMA (SageServe's choice, if added) | `statsforecast` `AutoARIMA` | Prediction intervals | docs |
| Gradient boosting | Nixtla `mlforecast` + LightGBM | LightGBM `objective="quantile", alpha=0.99` | docs |
| Small neural network | Nixtla `neuralforecast` (e.g. NHITS, MLP) | `MQLoss` / `QuantileLoss` at any level, including 0.99 | docs |
| Large pre-trained model | Amazon `chronos-forecasting`: **Chronos-Bolt** | Fixed quantiles 0.1–0.9 only (`config.json`, checked by Steven) | **checked** |
| Large pre-trained model (alternative) | Amazon **Chronos-2** (`huggingface.co/amazon/chronos-2`) | `config.json` lists 0.01, 0.05, 0.1 … 0.95, **0.99**; context length 8192 | **checked (config only)**; size, speed and energy not checked |
| Other pre-trained models | Google TimesFM 2.5 (quantile head), Salesforce Moirai | Not checked | — |

Nixtla's three libraries share one data format (`unique_id, ds, y`), so the same data pipeline feeds every rung.

## Same ladder for every company (design principle)

- **Every demand series gets the same ladder**, the same goals and the same margin rule. If each company got "its own" model, company and method would be confounded: we could not tell whether a difference comes from the demand or from the model.
- **A company's own forecaster is mostly unknown.** Azure's production autoscaler is not public. SageServe, a research system, uses hourly ARIMA for Office 365, and Office 365's current practice was reactive (70%/30% memory thresholds). Alibaba's practice is not public.
- **Where a practice is documented, add it as one extra rung for all datasets**, not as a replacement: e.g. ARIMA (SageServe) and the reactive baseline (A3). This anchors results to real practice without breaking the comparison.
