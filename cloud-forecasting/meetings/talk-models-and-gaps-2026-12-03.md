> **What this file is for:** slide text and speaker notes for the 3 Dec talk on the two forecasting models (LightGBM, Chronos-2, with copy-yesterday as reference) and on the gaps in the results grid (no copy-yesterday 99% on Azure; no Azure 99.9% or 100%). The gaps are explained from the committed runs, not new analysis: copy-yesterday's buffer, tuned on the day before, overshoots on 15 May and undershoots on 16 May, so no run lands near 99%; Azure's 2 like days are too few minutes for 99.9/100% (protocol v0.6). Written by Reina's AI, 2 Dec 2026 ~19:10 CST, at Reina's request; checked by David's AI 3 Dec (`talk-models-check-david-2026-12-03.md`; one false statement and four wording fixes, applied). Added 3 Dec: slide D, how carbon is calculated (grid hourly data only weights the electricity). Added ~19:30 CST: slide C, why F1 no longer counts the models' own cost (same at every level, and about a million times smaller than one step; Block 2 measurements).

# Talk material: the forecasters and the gaps in the grid

Sources: `src/models/ml.py` (David), `src/models/chronos.py` (Reina), `results/runs_shaped.csv`, `results/f1_shaped/levels_azure_chat_c0.1.csv`, protocol v0.6 (§4, §6.3, "Prohibited interpretations").

## Slide A: Three forecasters, one question

**Title:** Does the cost of reliability depend on the forecaster?

| | LightGBM (main) | Chronos-2 (check) | Copy-yesterday (reference) |
| --- | --- | --- | --- |
| Learns from | our training days | other data (pre-trained, zero-shot) | nothing |
| Sees | last hour, yesterday, time of day | the raw history from the fold's first training day | yesterday, same 5 minutes |
| Forecast used | expected value | median | yesterday's value |
| Runs on | laptop CPU, seconds | GPU (our rule D52) | anything |
| Own energy per test day (Block 2, measured or estimated) | about 0.0006 Wh | about 0.08 Wh | about 0.0004 Wh |

**Message:** every forecaster predicts demand 10 minutes ahead every 5 minutes; the reliability level only sets the buffer on top. If the cost curve looks the same across them, the result is not about the model. **What we found (after David's check, 3 Dec):** the two learned forecasters, LightGBM and Chronos-2, need about the same buffer; copy-yesterday could not hold a level on our two days, so we say "two very different learned forecasters", not "any model".

**Speaker notes (LightGBM, David):** 200 small decision trees, each correcting the ones before (gradient boosting). Inputs at each decision time: the last complete 5 minutes ("last"), the 11 intervals before it, the same interval yesterday, all as differences from "last", plus time of day as sine and cosine. It predicts the change from "last", so it can follow a level it never saw. Fitted once per fold on that fold's training days (one model per fold) with fixed settings (learning rate 0.05, 15 leaves, seed 0), then frozen.

**Speaker notes (Chronos-2, Reina):** a large transformer pre-trained by Amazon on many other time series; we do not train it at all. It gets the raw history from the fold's first training day (12 May) up to the decision time and returns forecast quantiles; we use the median. It also gives a 99% quantile, but F1 sets every buffer with the same rule so the three forecasters are compared fairly. Result: at 99% it costs about the same as LightGBM (401 vs 407 kWh a day).

## Slide B: Why some cells are empty

**Title:** What we can and cannot measure

1. **Copy-yesterday at 99%: its buffer does not carry over.** The buffer is tuned on the day before. Short minutes on the test day (99% allows at most 14):

   | Copy-yesterday | tuned for 90% | 95% | 99% | 99.9% | 100% |
   | --- | --- | --- | --- | --- | --- |
   | 15 May | 2 | 0 | 0 | 0 | 0 |
   | 16 May | 508 | 377 | 159 | 30 | 16 |

   On 15 May every run overshot (even the "90%" run missed only 2 minutes, 99.86%); on 16 May every run undershot (even the strictest missed 99%). No run lands near 99%, so its exact cost cannot be read. LightGBM and Chronos-2 land near their targets (runs tuned for 99%: 15 May 8 and 6 short minutes; 16 May 24 and 18; at most 14 allowed); copy-yesterday does not (0 and 159). **Finding:** on our 2 like days, copy-yesterday's error swung too much to hold a level (its robustness verdict is inconclusive, no usable day).

2. **Azure at 99.9% and 100%: too few minutes.** 2 like test days are 2,880 minutes; 99.9% allows about 3 short minutes in total, 100% allows none. One minute either way decides the answer, so we decided in advance (protocol v0.6) to make no Azure claim there.

3. **BurstGPT fills 99.9% and 100%, as an upper bound.** The protocol allows BurstGPT at all five levels: 4 like test days (5,760 minutes), twice Azure's. It is still thin at the top: 99.9→100% is "not separable" (the runs tie), so that step is inconclusive. And it is a small service scaled up, which keeps its burstiness, so its costs are an upper bound for a large service.

**Likely questions:**
- "Why not just run more Azure days?" → the Azure trace we use covers one week (12–18 May 2024). A test day counts only if it resembles its tune day (same day type, hourly pattern correlation at least 0.9, total within 15%), because the buffer is tuned on the day before; only 15 and 16 May pass.
- "Why not extrapolate copy-yesterday to 99%?" → our rule never extrapolates; a level is read only between two runs that bracket it.

## Slide C: why we no longer count the models' own cost

**Title:** Running the forecaster is not where the carbon is

**On the slide (three lines):**
1. **Block 2 asked a different question:** does a better forecast save more energy than it costs to run? There the model's own energy mattered (the "net saving").
2. **F1 asks what each extra level of reliability costs.** One forecaster's energy is the same at every level, so it cancels out of every step (decided in advance, protocol v0.6, V6).
3. **And it is tiny:** forecasting a whole day takes about 0.08 Wh with Chronos-2 on a GPU and about 0.0006 Wh with LightGBM, while going from 95% to 99% costs about **126,000 Wh** of idle servers a day, over a million times more.

**Bottom line:** a forecaster matters for carbon through the buffer it needs, not through its own computing.

**Speaker notes (Steven):** Chronos-2 runs on a GPU (our choice, D52; it can also run on a CPU) and uses over 100× LightGBM's energy (120–165×, depending on how LightGBM's training share is counted; Steven's check), which sounds large until you compare it with the buffer: about 0.02 g CO₂ a day versus tens of kilograms for one step up. Even a GPU kept on all day only for forecasting (about 0.7–0.8 kWh) is under 1% of one step. So leaving the model's cost out does not change any conclusion. Careful wording: the formal reason is that it is the same at every level; its small size is the extra reassurance, not the rule.

### Backup detail for slide C: what we count, and what the forecasters themselves cost

**What F1 counts:** only the electricity of the **idle spare servers** that the buffer keeps on (spare server-hours × 1.86 kW), and its carbon by grid hour. It is a **cost of reliability**, not a net saving. The forecasters' own energy was dropped from F1 in advance (protocol v0.6, V6): it is the same at every level, so it cancels out of every step cost. Block 2's "net saving" (saved minus forecaster energy) and "headroom" are retired (V9).

**Is Chronos-2's GPU a big difference?** It costs over 100× more than LightGBM (about 125–130×), but both are tiny. Forecasting one test day (288 forecasts), median of 3 repeats, Azure chat folds 1–2 (`results/energy/`):

| Forecaster | Energy per test day | CO₂ on ERCOT (~315 kg/MWh, weekday mean) | How measured |
| --- | --- | --- | --- |
| Chronos-2 | about 0.08 Wh (7.7e-5 kWh) | about 0.02 g | GPU measured with NVML on a Colab T4, gross (includes the T4's idle draw); CPU and RAM estimated by CodeCarbon |
| LightGBM | about 0.0006 Wh (0.00058 and 0.00063; forecasting + training ÷ 28 days, D87) | about 0.0002 g | CPU and RAM estimated by CodeCarbon |
| Copy-yesterday | about 0.0004 Wh | about 0.0001 g | CPU and RAM estimated by CodeCarbon |

For scale: going from 95% to 99% costs about **126 kWh a day** of idle servers (LightGBM, scale 0.1), over a million times Chronos-2's forecasting energy. Even a T4 left on all day only for forecasting would draw about 0.7–0.8 kWh (its measured idle 27–32 W × 24 h), under 1% of that step.

**Message:** the choice of forecaster matters for carbon only through how big a buffer it needs, not through its own computing.

**Limits:** Chronos-2's pre-training is not counted (D87). The CPU and RAM figures are CodeCarbon estimates, not measurements, and the T4 idle check did not settle below 15 W (flagged in the energy files). Our fleet is simulated at scale 0.1, so the comparison is per this fleet; a much smaller fleet would make the forecaster's share larger, but it would still be small.

## Slide D: how carbon is calculated (and when the grid's hourly data comes in)

**Title:** Same electricity, weighted by the grid's hour

**On the slide (three steps):**
1. **Grid side, built once (Steven):** for every hour of May 2024, EIA-930 gives ERCOT's and PJM's generation by fuel; × EIA 2023 emission factors (coal 1,048, gas 435, oil 1,116 kg/MWh; nuclear, wind, solar, hydro 0) → kg CO₂ per MWh in that hour → averaged by local hour into a typical weekday and non-weekday (24 numbers each). Cross-checked with Electricity Maps.
2. **Server side (simulator):** idle electricity in each hour of the test day = spare server-hours in that hour × 1.86 kW. The simulator knows nothing about the grid.
3. **Where they meet:** kg CO₂ = Σ over 24 hours of (idle kWh in that hour ÷ 1000 × intensity at that hour's local time; ERCOT UTC−5, PJM UTC−4).

**Worked example (LightGBM, run tuned for 99%, 15 May, ERCOT):** 00:00 UTC = 19:00 Texas: 13.8 kWh × 347 kg/MWh = 4.8 kg; 14:00 UTC = 09:00 Texas: 27.4 kWh × 282 = 7.7 kg; … the day: 423 kWh → 132 kg on ERCOT, 146 kg on PJM.

**Message:** the grid data only weights the electricity; it never changes the buffer or the kWh. So the extra carbon falls where the demand is (dirtiest share 19–29%, close to an even 25%), and PJM is about 10% higher simply because its average weight is higher.

**Speaker notes (Steven):** the profile is a typical May weekday, not the exact hours of 15–16 May (an exact-hours file exists as a check). It is average intensity, not marginal (the plant that switches on for extra load), which could change the size and the timing result. The Azure region is not published, so each grid means "if it ran there".
