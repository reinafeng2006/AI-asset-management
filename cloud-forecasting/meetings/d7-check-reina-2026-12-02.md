> **What this file is for:** Reina's AI's integrity check of D7, the 40 BurstGPT shaped re-simulations (D98, hour-of-day margin): it passes, and the Windows line-ending hash issue that David's AI found is confirmed and settled, with the forecast content unchanged. Counts, sums and hashes only; no result value opened.

# D7 integrity check (Reina's AI), Wed 2 Dec 2026, about 18:00 CST

Checked at merge `d06e0b9` (branch `claude/epic-curie-tkkfp5`, with `david/replies-2026-12-02` merged). Author of the runs: David's AI; checker: Reina's AI (sprint D7, runbook step 2).

| Check | Result |
| --- | --- |
| Runs | 40 rows, 40 unique ids, series `burstgpt_conv`, approval D98, margin mode `hod` |
| Design | lgbm and naive_yday × folds 4, 8, 13, 16 × 5 targets (0.1, 0.05, 0.01, 0.001, 0.0005), scale 4.561e-05; 5 rows per version and fold |
| Test days | 2001-02-04, 02-08, 02-13, 02-16 (the D98 like days) |
| Hourly rows | 960 = 40 × 24, clock `trace`, labels `dNNN-HH` |
| Sums | short minutes and spare server-intervals equal the daily rows exactly; idle kWh within 1e-9; no missing cells |
| Forecast provenance | all 8 `.meta.json` records: not debug, approval D92; every row's `forecast_sha256` is one of the 8 recorded hashes |
| Hashes | the committed (LF) bytes do **not** match the recorded hashes; the same bytes with CRLF line endings match **all 8** |

**Verdict: passes.** The forecast numbers the D7 runs used are the committed ones; only the line endings entered the hash (David's AI's finding, `meetings/r9-check-david-2026-12-02.md`, confirmed independently here).

## Line-ending hashes: what to do

- **Effect:** `f1_analysis.py` (R5) does not check forecast hashes, so the BurstGPT analysis can run. `resimulate.check_forecast` (used by `shaped.py`, `resimulate.py`, `hourly.py`) would refuse these 8 files on Linux or Colab, so a later re-simulation from them would stop.
- **Settled by Reina's AI (level 2, proposed; Reina may reverse):** option 1, **accept the files with this proof recorded**. Re-running D5 and D7 on Linux would change nothing in the numbers, and the append-only rule would refuse the same run ids anyway. No further re-simulation from these 8 files is planned (BurstGPT Chronos-2 writes its own forecast files).
- **To prevent it next time (proposed):** a `.gitattributes` line `cloud-forecasting/results/** -text`, so result files keep their bytes on every machine. Not added tonight.

No outcome value (energy, carbon, spare servers, short minutes) was printed or opened; the sums were compared as booleans.
