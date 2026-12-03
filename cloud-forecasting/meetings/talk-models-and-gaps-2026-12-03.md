> **What this file is for:** slide text and speaker notes for the 3 Dec talk on the two forecasting models (LightGBM, Chronos-2, with copy-yesterday as reference) and on the gaps in the results grid (no copy-yesterday 99% on Azure; no Azure 99.9% or 100%). The gaps are explained from the committed runs, not new analysis: copy-yesterday's buffer, tuned on the day before, overshoots on 15 May and undershoots on 16 May, so no run lands near 99%; Azure's 2 like days are too few minutes for 99.9/100% (protocol v0.6). Written by Reina's AI, 2 Dec 2026 ~19:10 CST, at Reina's request; not yet checked by David or Steven.

# Talk material: the forecasters and the gaps in the grid

Sources: `src/models/ml.py` (David), `src/models/chronos.py` (Reina), `results/runs_shaped.csv`, `results/f1_shaped/levels_azure_chat_c0.1.csv`, protocol v0.6 (§4, §6.3, "Prohibited interpretations").

## Slide A: Three forecasters, one question

**Title:** Does the cost of reliability depend on the forecaster?

| | LightGBM (main) | Chronos-2 (check) | Copy-yesterday (reference) |
| --- | --- | --- | --- |
| Learns from | our training days | other data (pre-trained, zero-shot) | nothing |
| Sees | last hour, yesterday, time of day | the full raw history | yesterday, same 5 minutes |
| Forecast used | expected value | median | yesterday's value |
| Runs on | laptop CPU, seconds | GPU (our rule D52) | anything |

**Message:** every forecaster predicts demand 10 minutes ahead every 5 minutes; the reliability level only sets the buffer on top. If the cost curve looks the same across them, the result is not about the model.

**Speaker notes (LightGBM, David):** 200 small decision trees, each correcting the ones before (gradient boosting). Inputs at each decision time: the last complete 5 minutes ("last"), the 11 intervals before it, the same interval yesterday, all as differences from "last", plus time of day as sine and cosine. It predicts the change from "last", so it can follow a level it never saw. Fitted once on the training days with fixed settings (learning rate 0.05, 15 leaves, seed 0), then frozen.

**Speaker notes (Chronos-2, Reina):** a large transformer pre-trained by Amazon on many other time series; we do not train it at all. It gets the raw history up to the decision time and returns forecast quantiles; we use the median. It also gives a 99% quantile, but F1 sets every buffer with the same rule so the three forecasters are compared fairly. Result: at 99% it costs about the same as LightGBM (401 vs 407 kWh a day).

## Slide B: Why some cells are empty

**Title:** What we can and cannot measure

1. **Copy-yesterday at 99%: its buffer does not carry over.** The buffer is tuned on the day before. Short minutes on the test day (99% allows at most 14):

   | Copy-yesterday | tuned for 90% | 95% | 99% | 99.9% | 100% |
   | --- | --- | --- | --- | --- | --- |
   | 15 May | 2 | 0 | 0 | 0 | 0 |
   | 16 May | 508 | 377 | 159 | 30 | 16 |

   On 15 May every run overshot (even the "90%" run was better than 99.9%); on 16 May every run undershot (even the strictest missed 99%). No run lands near 99%, so its exact cost cannot be read. LightGBM and Chronos-2 land close to their targets (8 and 6 short minutes at the 99% target on 15 May). **Finding:** a forecaster whose error swings from day to day cannot hold a reliability level.

2. **Azure at 99.9% and 100%: too few minutes.** 2 like test days are 2,880 minutes; 99.9% allows about 3 short minutes in total, 100% allows none. One minute either way decides the answer, so we decided in advance (protocol v0.6) to make no Azure claim there.

3. **BurstGPT fills 99.9% and 100%, as an upper bound.** The protocol allows BurstGPT at all five levels: 4 like test days (5,760 minutes), twice Azure's. It is still thin at the top: 99.9→100% is "not separable" (the runs tie), so that step is inconclusive. And it is a small service scaled up, which keeps its burstiness, so its costs are an upper bound for a large service.

**Likely questions:**
- "Why not just run more Azure days?" → the Azure trace we use covers one week (12–18 May 2024). A test day counts only if it resembles its tune day (same day type, hourly pattern correlation at least 0.9, total within 15%), because the buffer is tuned on the day before; only 15 and 16 May pass.
- "Why not extrapolate copy-yesterday to 99%?" → our rule never extrapolates; a level is read only between two runs that bracket it.
