> **What this file is for:** the result of the exploratory check approved in D100 (first-look #4): LightGBM's forecast misses on Azure chat **grow much less than demand** (wording after David's check, 3 Dec; his rerun is identical) (they grow 1.04–1.08× while demand grows 1.44×), which explains why one margin all day was slightly cheaper than a share-of-forecast margin. Exploration only, reported apart from the main result; run by Reina's AI, 2 Dec 2026 ~20:30 CST; not yet checked by David or Steven.

# Do LightGBM's misses grow with demand? (D100, exploration)

**Data:** LightGBM's saved forecasts (`results/forecasts/lgbm_chat_fold{1,2}_lead10.csv`), tune days only: 14 May (fold 1) and 15 May (fold 2; also fold 1's test day, already viewed). Observed minute demand from `data/processed/chat_1min.csv`. No re-simulation, no model run. Script: `checks/miss_vs_demand.py`.

**Miss measured:** the busiest minute in each 5-minute interval × 5, minus the forecast. This is what decides a short minute in the simulator. Each tune day's 288 intervals are split into three equal groups by forecast level.

| Tune day | Forecast group | Mean forecast (M tokens) | Miss, 90th pct (M) | Miss, 99th pct (M) | Miss as % of forecast, 90th pct | 99th pct |
| --- | --- | --- | --- | --- | --- | --- |
| 14 May | low | 12.2 | 1.79 | 2.49 | 15.2% | 21.7% |
| | middle | 15.1 | 1.56 | 2.75 | 10.8% | 18.3% |
| | high | 17.5 | 1.92 | 3.06 | 11.0% | 16.5% |
| 15 May | low | 11.2 | 1.40 | 2.39 | 13.2% | 19.0% |
| | middle | 14.1 | 1.24 | 2.06 | 8.9% | 15.4% |
| | high | 16.2 | 1.45 | 2.14 | 8.7% | 13.6% |

**Summary:** from the low to the high group, the forecast level (about demand) rises about 1.44×, but the 90th-percentile miss rises only 1.08× (14 May) and 1.04× (15 May). As a share of the forecast, the miss falls from 13–15% to 9–11%.

**Verdict: not proportional; the misses grow much less than demand** (wording changed 3 Dec after David's check, which reran the script with identical results and found "close to constant" a little strong at about 10–15% noise). A share-of-forecast buffer therefore has to be sized for the quiet hours, where the same miss is a larger share, and is then more than needed at the busy hours. One margin all day fits misses of constant size better. That is consistent with one margin costing about 4% less at 99% (391 vs 407 kWh a day).

**Limits:**
- Two tune days, 96 intervals per group. The 99th percentile rests on about one interval per group, so read the 90th.
- LightGBM on Azure chat only. BurstGPT uses a different form (the hour-of-day shape), and Chronos-2 was not checked.
- This explains the check; it does not change the method. D96's margin that follows the day stays the main rule, as decided before any results were seen.

**Talk sentence (proposed):** "Why was a fixed margin slightly cheaper? LightGBM's misses are about the same size whether demand is high or low, so a buffer that scales with demand is too big at the peak."
