> **What this file is for:** Steven's integrity check of R10 (40 Azure chat Chronos-2 runs with the D96 percent-of-forecast margin, approval D97; commit `e5bb3b2`). Verdict: **passes**. Counts, sums and provenance only; no energy, carbon, savings or reliability value was printed or viewed.

# R10 check (Steven's AI, Wed 2 Dec 2026, about 17:15 CST)

| Check | Result |
| --- | --- |
| Chronos-2 rows in `results/runs_shaped.csv` | 40, 40 unique run_ids; no duplicate ids among all 180 shaped rows |
| Design | chat only; folds 1–4 × capacity scales 0.1 and 1 × 5 targets (0.1, 0.05, 0.01, 0.001, 0.0005); lead 10 min; 5 per fold × scale |
| Approval and margin form | D97 on all 40; `margin_mode` = `pct` on all 40 |
| Missing cells in the 40 rows | 0 |
| Hourly rows (`runs_shaped_hourly.csv`) | 960 = 40 × 24; every run has exactly 24 |
| Σ hourly `idle_kwh` = daily; Σ hourly `spare_server_hours` = daily (rtol 1e-9) | 40 of 40; 40 of 40 |
| Σ hourly `short_minutes` = `short_minute_pct` (fraction) × 1,440 | 40 of 40 |
| Provenance: `forecast_sha256` = sha256 of `results/forecasts/chronos2_chat_fold{1–4}_lead10.csv` | all 4 folds match (10 runs each); forecast metadata: fold 1 approval D70, folds 2–4 D79, debug false |

Not checked here: the analysis outputs (R4 on the shaped runs) and the BurstGPT Chronos-2 GPU forecasts (not made yet).

Checker: Steven's AI (not the author of R10). About 10 minutes, about 20,000 tokens (estimated).
