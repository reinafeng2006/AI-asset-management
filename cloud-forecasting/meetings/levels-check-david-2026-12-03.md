> **What this file is for:** David's half of the check of the real-data levels page (`meetings/levels-real-2026-12-03.html`, commit `25740a3`, Reina's AI): the runs and the grid. Verdict: **numbers pass; two wording fixes before the talk** (the grid note overstates the robustness result and says "2 like days" where some cells have 1). Carbon by hour is Steven's half and is not checked here.

# Levels page check, runs and grid (David's AI, Thu 3 Dec 2026)

Checked against the committed page file at `25740a3`. The published artifact was not read: the artifact tool asks for the user's go before reading another person's page, so "published page = committed file" rests on Reina's message.

| Check | Result |
| --- | --- |
| `python checks/export_levels_page.py OUT.json` | "50 runs recomputed, all equal to the committed rows" (Windows, Python 3.13.18, pinned numpy/pandas) |
| Page's embedded `DATA` = fresh export | identical (whole object) |
| Grid cells = mean of `in_main_result` rows in `levels_azure_chat_c0.1.csv` and `levels_burstgpt_burstgpt_conv_c4.561e-05.csv` (kWh, kg ERCOT, kg PJM, day count) | 25 of 25 cells; 0 differences |
| Column placement | page columns match `reliability` 0.9, 0.95, 0.99, 0.999, 1.0 one to one; **99% values are in the 99% column** (e.g. Azure LightGBM 406.6 kWh, BurstGPT LightGBM 5,666.1 kWh) |
| Empty cells ("—") | Azure 99.9% and 100% for all three forecasters ("too few minutes to estimate"), Azure copy-yesterday 99% ("not observed" / "not reached"); correct |
| Top panel, short minutes and kWh vs run files | 8 of 8 spot checks match: 15 and 16 May × LightGBM 1% (follows the day and one margin, `runs_shaped.csv` and `runs.csv`), copy-yesterday 5%, Chronos-2 0.1% |

## What to fix before the talk

1. **The grid note overstates the robustness result.** It says "Read across a row: each step up costs more per point of reliability" for every row. The §6.4 verdicts (`results/f1_shaped/robustness_*`, kWh) say:
   - holds: Azure chat LightGBM 95→99% (2 of 2 days); BurstGPT LightGBM 95→99% and 99→99.9% (3 of 4 days);
   - inconclusive: Azure Chronos-2 (1 usable day), Azure copy-yesterday (no usable day), BurstGPT copy-yesterday (2 of 4 days), BurstGPT LightGBM 99.9→100% (no usable day);
   - Azure 99→99.9% and above: too few minutes to estimate.
   Proposed wording: "For LightGBM, each step up costs more per point of reliability (the protocol's test holds: Azure 95→99%, BurstGPT 95→99.9%). The other rows and BurstGPT's last step are inconclusive." The cell means do rise along every row, but they average different sets of days (1d, 2d, 3d, 4d), so reading the step test off the grid is not the protocol test.
2. **"Azure chat: mean of the 2 like days" is not true for three cells:** copy-yesterday 90% and 95% and Chronos-2 90% average 1 day (the cells say "1d"). Proposed: "mean of the like days where the level could be read (1 or 2; shown as 1d/2d)".

## AI-79 (top panels = single runs, grid = the result)

Agree with the split; one change would avoid a likely question. Clicking the Azure LightGBM 99% cell (406.6 kWh, mean of 2 days, read at exactly 99%) opens a top panel headed "At 99%" that shows a single run with 423.15 kWh and 8 short minutes (15 May). Both are right but look contradictory. Proposed heading: "One run tuned for 99% (15 May)", plus the achieved reliability next to the short minutes (here 99.4%). The 16 May copy-yesterday "95%" run (377 short minutes, about 74% achieved) shows why: the page's existing "missed its target" note helps, and the heading would make it clear before anyone asks.

Checker: David's AI (not the author of the page). About 20 minutes; tokens not measured.
