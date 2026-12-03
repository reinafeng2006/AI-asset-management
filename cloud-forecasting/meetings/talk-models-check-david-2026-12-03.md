> **What this file is for:** David's AI's check of `talk-models-and-gaps-2026-12-03.md` (Reina's AI, slides A–C, at `57638f1`) against the code, the committed runs, the energy files and the protocol. Verdict: **mostly correct; one false statement and four wording fixes** before the talk (listed first).

# Check of the talk material on models and gaps (David's AI, Thu 3 Dec 2026)

## Fix before the talk

1. **False (slide B, item 1):** "even the '90%' run was better than 99.9%". Copy-yesterday's 90% run on 15 May had **2** short minutes = 99.86%, below 99.9% (which allows at most 1.44 a day). Proposed: "even the '90%' run missed only 2 minutes (99.86%)".
2. **One-sided (slide B, item 1):** "LightGBM and Chronos-2 land close to their targets (8 and 6 short minutes at the 99% target on 15 May)". On 16 May the same runs had **24 and 18** (target at most 14), so both also missed 99% that day, just by far less than copy-yesterday (159). Proposed: "LightGBM and Chronos-2 land near their targets (15 May: 8 and 6; 16 May: 24 and 18; at most 14 allowed), copy-yesterday does not (0 and 159)".
3. **"Finding" overstates (slide B, item 1):** "a forecaster whose error swings from day to day cannot hold a reliability level" rests on one forecaster and 2 like days; the §6.4 verdict for copy-yesterday is "inconclusive (no usable day)". Proposed: "On our 2 like days, copy-yesterday's error swung too much to hold a level."
4. **LightGBM's energy and the 160× ratio (slides A, C, backup):** LightGBM's energy per test day under D87 (forecasting + training ÷ 28), median of 3 repeats, is **0.00058 Wh (fold 1) and 0.00063 Wh (fold 2)**, i.e. about **0.0006 Wh**, not 0.0005 (forecasting alone is 0.00042). Chronos-2 is 0.075 and 0.078 Wh, so the ratio is about **125–130×**, not 160×. Its CO₂ on ERCOT is about 0.0002 g, not 0.0001 g. Proposed: "about 0.0006 Wh" and "over 100× LightGBM's energy".
5. **Small precision points (slide A):** LightGBM is fitted once per fold on that fold's training days (one model per fold), not once overall. Chronos-2 sees the raw history from the fold's first training day (12 May), not "the full raw history". The T4 idle draw was 27–32 W (fold 2 lower), so "about 0.7–0.8 kWh" for a day; "under 1% of the step" still holds.

## Checked and correct

| Claim | Source | Result |
| --- | --- | --- |
| LightGBM: 200 trees, learning rate 0.05, 15 leaves, seed 0; inputs = last interval, 11 before it, same interval yesterday, as differences from "last", plus time of day sin/cos; predicts the change from "last" | `src/models/ml.py` (LGBM_ROUNDS, LGBM_PARAMS, FEATURES, `features`) | correct |
| Chronos-2: pre-trained `amazon/chronos-2`, not trained by us, median used, 0.99 quantile available | `src/models/chronos.py` | correct |
| Copy-yesterday: the same interval one day earlier, no fitting | `src/models/stat.py` | correct |
| Copy-yesterday short minutes, 15 May 2/0/0/0/0, 16 May 508/377/159/30/16 | `results/runs_shaped.csv` (chat, scale 0.1, margin follows the day) | correct |
| 99% allows at most 14 short minutes; 2,880 minutes on 2 days; 99.9% about 3 in total | protocol v0.6 table, arithmetic | correct |
| 99%: Chronos-2 401 vs LightGBM 407 kWh | `results/f1_shaped/levels_azure_chat_c0.1.csv` (2 days each) | correct |
| No Azure claim at 99.9% or 100%, decided in advance | protocol v0.6 "Prohibited interpretations", levels table | correct |
| BurstGPT: 4 like days (5,760 minutes), all five levels, upper bound; 99.9→100% inconclusive | protocol v0.6 / v0.8, V20; `robustness_burstgpt_*` | correct |
| Azure trace 12–18 May 2024; chat like days 15 and 16 May; like-day rule (day type, r ≥ 0.9, total within 15%) | `data/processed/chat_5min.csv`, `folds.csv`, levels `like_day`, protocol §5.1.2 | correct |
| Never extrapolates; a level is read only between runs that bracket it | protocol §6.3, `f1_analysis.py` statuses | correct |
| Forecaster energy dropped from F1 because it is the same at every level (V6); net saving and headroom retired (V9); Chronos-2 pre-training not counted (D52, D87) | protocol, decisions | correct |
| Chronos-2 about 0.08 Wh per test day (7.7e-5 kWh), GPU by NVML gross, idle check not below 15 W (flagged) | `results/energy/chronos2_chat_fold{1,2}_lead10.csv` | correct (0.075 and 0.078 Wh; idle "NOT reached" note present) |
| Copy-yesterday about 0.0004 Wh | `results/energy/naive_yday_chat_fold{1,2}_lead10.csv` | correct (0.00042 and 0.00031 Wh) |
| 95→99% costs about 126 kWh a day (LightGBM, scale 0.1), over a million times Chronos-2's forecasting energy; tens of kg CO₂ | levels file: 406.6 − 280.8 = 125.8 kWh; ERCOT 127.1 − 87.6 = 39.5 kg; 125.8 / 7.7e-5 ≈ 1.6 million | correct |
| ERCOT about 310 kg/MWh; Chronos-2 about 0.02 g CO₂ a day | `data/carbon/profiles.csv` (ERCOT weekday mean 314.8) | correct (0.024 g) |

Checker: David's AI (not the author; the LightGBM notes are David's to present). About 15 minutes; tokens not measured.
