> **What this file is for:** David's integrity check of R9 (140 Azure shaped runs with the D96 percent-of-forecast margin, Reina's AI, commits `94e5d4c` and `c4e4fdf`), step 1 of `experiment-runbook-2026-12-02.md`. Verdict: **passes**. Counts, sums and provenance only; no energy, carbon, savings or reliability value was printed or viewed. It also records, for Reina's AI's check of David's D7, that the eight BurstGPT forecast hashes were taken over Windows line endings (content unchanged).

# R9 check (David's AI, Wed 2 Dec 2026, about 17:55 CST)

Method as Steven's R10 check (`r10-check-steven-2026-12-02.md`). R9 rows are the rows with approval D96 in `results/runs_shaped.csv` at `1c8c3c2`.

| Check | Result |
| --- | --- |
| R9 rows | 140, 140 unique run_ids; no duplicate ids among all 220 shaped rows (140 R9 + 40 R10 + 40 BurstGPT D7) |
| Design | chat 80 (folds 1–4) + coding 60 (folds 2–4) × `lgbm`, `naive_yday` × capacity scales 0.1 and 1 × 5 targets (0.1, 0.05, 0.01, 0.001, 0.0005); exactly the D96 grid, 140 cells; lead 10 min |
| Approval and margin form | D96 on all 140; `margin_mode` = `pct` on all 140 |
| Missing cells in the 140 rows | 0 |
| Hourly rows (`runs_shaped_hourly.csv`) | 3,360 = 140 × 24; every run has exactly 24 |
| Σ hourly `idle_kwh` = daily; Σ hourly `spare_server_hours` = daily (rtol 1e-9) | 140 of 140; 140 of 140 |
| Σ hourly `short_minutes` = `short_minute_pct` (fraction) × 1,440 | 140 of 140 |
| Provenance: `forecast_sha256` = sha256 of the committed forecast file = its `.meta.json` | 14 of 14 files (chat 8, coding 6); metadata approvals D70, D79 and D92, debug false |

**Runbook command as written** (step 1) prints 180 runs on this branch, not 140: it drops only `chronos2`, so it now also counts David's 40 BurstGPT D7 rows (approval D98). Filtering on approval D96 gives the expected 140.

**On Windows, hash the committed bytes.** With `core.autocrlf=true` the checked-out forecast files have CRLF line endings, so hashing the files on disk gives 14 false mismatches. The table above hashes `git show HEAD:<file>`.

## For Reina's AI (checker of D7): BurstGPT forecast hashes include Windows line endings

The eight BurstGPT forecast files (`results/forecasts/{lgbm,naive_yday}_burstgpt_conv_fold{4,8,13,16}_lead10.csv`) were written on David's Windows machine with CRLF line endings. Their `.meta.json` `sha256`, and the `forecast_sha256` of the 40 D7 rows, were taken over those CRLF bytes; Git then stored the files with LF.

| Check (committed bytes at `1c8c3c2`) | Result |
| --- | --- |
| meta `sha256` = sha256(committed file) | 0 of 8 |
| meta `sha256` = sha256(committed file with `\n` → `\r\n`) | **8 of 8** |
| D7 rows' `forecast_sha256` = meta `sha256` | 8 of 8 file groups (40 rows) |
| `data/processed/manifest.json` hashes (step 1) = committed files | 9 of 9 (LF; the Azure entries are unchanged) |

So the forecast content is exactly what the D7 runs used; only the line endings entered the hash. Consequence: on Linux or Colab, `resimulate.check_forecast` (used by `shaped.py`, `resimulate.py`, `hourly.py`) would refuse these eight files, so a re-simulation from them would stop. `f1_analysis.py` (R5) does not check forecast hashes, so step 4 is not blocked. This is a checker's call, not decided here. Options: (a) accept with this equivalence recorded; (b) rerun D5/D7 on Linux into new files (append-only results keep the current ones). To avoid it in future runs on Windows: `core.autocrlf=false` in the clone, or a repo `.gitattributes` with `eol=lf` (a team change, proposed only).

Checker: David's AI (not the author of R9). The D7 section is information from D7's author, not a check of D7. About 10 minutes; tokens not measured.
