# Assessing the ideas

One row per idea. The author adds the row; someone else fills in the scores.

## Scores

| Score | Doability: parameters | Doability: guesses | Value |
| --- | --- | --- | --- |
| **3** | We vary ≤ 3 things, ≤ 6 variables in total | ≤ 2 values from external sources or guesses | Surprising, and reusable beyond our two cases |
| **2** | We vary 4–5, or 7–10 in total | 3–4 | One clear new insight |
| **1** | More than that | 5 or more | Mostly confirms what people expect |

The counts come from the "Count" line in each idea file. Total = varied + fixed; results don't count.

## Ideas

| # | Idea | Author | Vary / total | Guesses | Parameters | Guesses score | Value | Connects to | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | Current v2: forecast accuracy → idle servers, kWh vs kWh ([proposal v2](../artifacts/proposal/proposal-v2.md)) | Steven | | | | | | | Baseline to compare against |
| 1 | [When does a bigger forecaster pay off, and how does better tech change that?](ideas/reina-efficiency-progress.md) | Reina | 3 / 7 | 3 | | | | 0 | |
| 2 | [When is a more complex solar forecaster worth its computing cost?](ideas/david-edp-solar-forecasting.md) | David | 3 / 10 | 8 | | | | 0 | Alternative EDP company case; public portal inspected, raw files not checked; financial and environmental break-even scenarios, not actual company savings |
| 3 | [Smarter forecasting or faster start-up?](ideas/steven-startup-delay.md) | Steven | 2 / 6 | 3 | | | | 0, 1 | Start-up delay is the reason forecasting is needed; finds the delay where a smart forecaster beats reacting to current load |
| 4 | [Is the most accurate forecast the least wasteful one?](ideas/steven-accurate-vs-cost-aware.md) | Steven | 3 / 6 | 2 | | | | 0, 1 | Cost-aware (quantile) training vs bigger models; costs no extra computing |
| 5 | [Share the servers or forecast smarter?](ideas/steven-pool-or-predict.md) | Steven | 2 / 6 | 2 | | | | 0, 1, 3 | Pooling two Azure services vs a smarter forecaster; quick check on real traces: ~8% less peak capacity when shared |

## Combinations

Two or more ideas joined into one study. Count the variables again: combining adds parameters.

| Ideas | What the combination adds | Vary / total | Guesses | Worth it? |
| --- | --- | --- | --- | --- |
| | | | | |
