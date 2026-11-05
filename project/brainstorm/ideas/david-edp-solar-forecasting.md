# Idea: When is a more complex solar forecaster worth its computing cost?

Author: David · Date: 2026-11-05 · Builds on: proposal v2's accuracy-versus-computing-cost question (assessment row 0).

## The question
For EDP's publicly released solar-production data, how much must a more complex forecast reduce scheduling errors to justify its additional financial cost and computing emissions?

## Why it's interesting
More accurate forecasts do not necessarily have greater net value: small improvements may not cover extra computing, and the financial and environmental break-even points may differ. This proposes an alternative company case for team consideration, not an adopted replacement or an automatic third case alongside bread and cloud.

## Key variables

| Variable | Role | Where its value comes from |
| --- | --- | --- |
| Forecasting method: persistence, a simple statistical method, and a more complex ML method | We vary it | we measure it: proposed matched runs on the same chronological split |
| Actual solar output time series | Fixed | external source: [EDP data portal](https://edp.com/en/innovation/data), Sunlab Faro PV; raw files not yet downloaded or checked |
| Forecast horizon | Fixed | pure guess: proposed one-hour-ahead design choice, subject to timestamp resolution and the intended scheduling decision |
| Training-window length | Fixed | pure guess: design choice to freeze before testing, based on usable history rather than test performance |
| Retraining interval | Fixed | pure guess: proposed monthly design choice, held equal across trainable methods; persistence needs no training |
| Effective financial cost per MWh of absolute scheduling error, p | We vary it | pure guess: break-even axis, not an assumed EDP contract price; actual settlement evidence could later bound it |
| Effective avoided emissions per MWh of reduced scheduling error, g | We vary it | pure guess: break-even axis, not a claim that every forecast error causes fossil generation |
| Computing price per billed hour, r | Fixed | external source: [Google Cloud VM pricing](https://cloud.google.com/compute/vm-instance-pricing); choose the exact hardware, region and tariff before any runs |
| Computing electricity emissions factor, f | Fixed | external source: [European Environment Agency electricity-generation intensity indicator](https://www.eea.europa.eu/en/analysis/indicators/greenhouse-gas-emission-intensity-of-1); select a geographically and temporally appropriate factor; this is an average-grid approximation, not provider-specific or marginal emissions |
| Computing hardware configuration | Fixed | we measure it: record the same machine configuration for all runs |
| Forecast error and reduction in absolute scheduling error, delta Q (MWh) | Result | we measure it: aggregate forecast-versus-actual output at the fixed horizon; convert power to interval energy using documented units |
| Training plus inference runtime and electricity over the test period, T and E | Result | we measure it: include all scheduled retraining and predictions; retain runtime and electricity separately |
| Financial break-even error cost, p*, and environmental break-even intensity, g* | Result | we measure it: calculated from paired model runs using the formulas below |

**Count:** we vary 3 · fixed 7 · from external sources or guesses 8

The last count is three external-source rows (output, r, f) plus five pure-guess rows (horizon, training window, retraining interval, p, g) = eight. The three protocol choices are declared assumptions, not estimated company facts. Pricing and emissions-factor links are candidate sources; no numerical values have been extracted or verified. Results do not count toward the ten input variables. This idea prioritizes real company data; it does not claim the assessment's low-assumption score.

## What the answer would look like
One break-even chart with effective scheduling-error cost p on one axis and effective avoided-emissions intensity g on the other, showing where a complex model beats the simple baseline financially, environmentally, both, or neither.

For a complex model minus its simpler comparator over the same period:

- delta Q = baseline absolute scheduling error minus complex-model absolute scheduling error, in MWh.
- delta C = r times additional billed computing hours (including retraining and inference).
- delta G = f times additional computing electricity, in kgCO2e.
- Conditional net financial benefit = p times delta Q minus delta C.
- Conditional net emissions benefit = g times delta Q minus delta G.
- If delta Q > 0, p* = delta C / delta Q and g* = delta G / delta Q. Retain signed results; if delta Q <= 0, do not report these ratios as a positive improvement threshold. A cheaper but less accurate model can still be evaluated using the net-benefit expressions.

This avoids inventing a precise EDP profit gain or grid response. A symmetric cost per absolute error is a deliberately simplified scenario, not a reconstruction of market settlement. Distinct over- and underprediction costs would add parameters and need team agreement.

### Public data and what is actually checked

- [EDP's first-party portal](https://edp.com/en/innovation/data) was inspected on 2026-11-05. It lists Sunlab Faro PV and weather files for 2014–2017, weather for 2018, and a separate PV installation dataset for 2019. This establishes that the portal lists datasets, not that their raw files are usable, licensed for this purpose, complete, or mutually aligned. Start with one overlapping Sunlab Faro PV period. Do not splice the separate installation into the same series.
- [Open Power System Data](https://www.data.open-power-system-data.org/time_series/) documents European load, generation and price series for 2015–mid-2020, with country-dependent coverage. These are optional market context, not company settlement data, and are not required for the threshold calculation. Portuguese coverage must be checked before promising a price-weighted extension.
- Start with past output and calendar features. Future realized weather would leak information into a forecast; weather inputs require forecasts that were available at prediction time. Historical observed weather files alone do not establish that availability.
- Data preparation, model runs and energy measurements are proposed future work, not completed evidence. No dataset downloads, model training or metering are authorized by posting this idea.

## Biggest risk
The portal's raw files may be unavailable or lack sufficient aligned history, clear units, usable resolution or licensing; inspect a small sample under the applicable approval before selecting this case. Sunlab Faro may represent a research installation rather than EDP's commercial portfolio, so verify provenance and limit generalization accordingly.

Lower scheduling error does not itself increase solar generation or prove avoided emissions. The g axis is a conditional question; if no defensible correction mechanism can be established, report forecasting quality and computing emissions separately and leave operational emissions benefits unresolved. EDP's actual financial outcomes cannot be inferred from a generic p.

Computing energy may be too small to meter reliably, and local measurements may not represent cloud hardware. Disclose measurement boundaries and uncertainty; do not convert a cloud bill directly into kWh. The chart remains a proposed sensitivity analysis, not independently verified company savings. Assessment scores are for another team member.
