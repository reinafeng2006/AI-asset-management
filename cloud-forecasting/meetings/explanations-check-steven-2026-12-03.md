> **What this file is for:** Steven's check of his half of the first-look explanations: #2 (where the extra carbon falls), #3 (PJM vs ERCOT) and slide C (the forecasters' own energy). Drafts checked are `first-look-explanations-draft-2026-12-02.md` and `talk-models-and-gaps-2026-12-03.md` (slide C) on `claude/epic-curie-tkkfp5` at `21d6c91`. Committed files only; no new runs. Steven's AI, Wed 2 Dec 2026 ~19:30 CST. The drafts were not edited.

# Explanations check (Steven's half)

## Summary

| Item | Verdict |
| --- | --- |
| #2 extra carbon spread over the day | **Numbers pass. Change wording**: the even-spread benchmark, and the "shifting would not help" sentence (V13) |
| #3 PJM about 10% above ERCOT | **Passes**; add "on weekdays" |
| Slide C forecasters' own energy | **Passes**; two small wording changes (the "160×" ratio, the T4 idle figure) |

## #2: The extra carbon is spread over the day

**Numbers.** These are from `data/carbon/profiles.csv` and `results/f1_shaped/dirtiest_share_*` (rows with `in_main_result` true).

- **Weekday intensity:**
  - ERCOT 270.3–364.4 kg/MWh (max/min 1.35).
  - PJM 330.5–368.3 kg/MWh (max/min 1.11).
  - The draft's 270–364 and 331–368 pass.
- **Share of extra carbon in the dirtiest 6 hours, Azure chat c0.1:**

  | Grid | All forecasters | LightGBM only |
  | --- | --- | --- |
  | ERCOT | 27.0–28.8% (chronos2 27.1–28.8, naive_yday 28.3) | 27.0–27.7% |
  | PJM | 18.8–23.2% (naive_yday 18.8) | 21.5–23.2% |

  The draft's "ERCOT 27–29%, PJM 19–23%" passes as an all-forecaster range.
- **BurstGPT** (first-look record): ERCOT 23.5–28.0%, PJM 26.2–33.6%. The record's "24–28 / 26–34" passes.

**Is the arithmetic explanation fair?** Mostly. Because the buffer is a share of the forecast, the extra servers follow demand, not the grid. One point needs fixing: **25% is not the right "even" benchmark.** The dirtiest hours have, by definition, higher intensity per kWh. So if the extra kWh were perfectly flat over the day, the share would be the dirtiest 6 hours' share of the day's total intensity:

- **ERCOT:** 27.8%
- **PJM:** 26.3%

This is arithmetic on `profiles.csv` only, no results involved. It is still a new number, so it needs the team's OK before it is used in the talk.

Measured against that benchmark:
- ERCOT's 27–29% is what flat extra kWh would give.
- PJM's 19–23% is *below* flat. Chat's extra kWh is smaller during PJM's dirty hours, which are local 17:00–22:00.

This fits the draft's hypothesis about how demand lines up with each grid's dirty hours. Keep it labelled as a hypothesis, since the Azure region is unknown.

**"Shifting it to clean hours would not help much" (V13).** This is not justified as written. The share measures where the extra carbon *falls* under *average* intensity. Whether moving load would cut emissions is a *marginal* question, and protocol V13 says we did not measure that. On average intensity, the cleanest weekday hour is only 14% below the daily mean on ERCOT and 4.5% on PJM. That supports "timing changes little" only on average figures. The stronger, safe reason is the draft's own: the buffer has to be on whenever users are, so it cannot be scheduled.

**Proposed wording (talk sentence):**
> "The extra carbon is spread across the day, roughly where the users are: the buffer has to be on whenever users are, so it can't be moved to cleaner hours. On average hourly intensity, ERCOT's hours differ by about a third and PJM's by about a tenth. What the marginal plant would emit is a different question we did not measure."

**Proposed wording (record line):** "spread over the day: ERCOT 27–29% in its dirtiest 25% of hours, about what flat extra electricity would give (28%); PJM 19–23%, below its flat value (26%)." Use this only if the team accepts the flat benchmark; otherwise keep "close to 25%" and drop "evenly".

**Verdict: numbers pass; change wording as above.** Keep the V13 limit line.

## #3: PJM carbon is about 10% above ERCOT for the same kWh

**Numbers.**
- Weekday mean intensity: PJM 346.2, ERCOT 314.8 kg/MWh. PJM is 9.98% higher, so the draft's 346 / 315 / 10% passes.
- On the 13 main LightGBM level rows (Azure chat c0.1), kg PJM ÷ kg ERCOT is 1.100–1.111.
- The kWh are identical across grids by construction: each run has one hourly kWh series, and both grids' carbon is computed from it (`f1_analysis.run_carbon`). This was confirmed in the R4 check and the levels-page check.

**One caution.** Over the whole of May (22 weekdays and 9 non-weekdays) the means are 340.4 vs 316.2, only 7.7% apart. Both test days are weekdays, so 10% is right for this study.

**Proposed talk sentence:** "Same servers, same electricity; on weekdays the grid it runs on changes the carbon by about 10%."

**Verdict: passes; add "on weekdays".**

## Slide C: The forecasters' own energy

**Numbers.** Per test day, from `results/energy/{v}_chat_fold{1,2}_lead10.csv`: forecast phase, all components summed per repeat, median of 3 repeats.

| Forecaster | Fold 1 | Fold 2 | Draft |
| --- | --- | --- | --- |
| Chronos-2 | 7.49e-5 kWh | 7.83e-5 kWh | 7.7e-5 kWh (0.08 Wh) ✓ |
| LightGBM, forecast + train ÷ 28 | 4.7e-7 kWh | 5.2e-7 kWh | 4.8e-7 kWh (0.0005 Wh) ✓ (see note) |
| Copy-yesterday | 4.2e-7 kWh | 3.1e-7 kWh | 3.6e-7 kWh (0.0004 Wh) ✓ |

- **LightGBM's exact figure depends on the order.** Taking the median of (forecast + train ÷ 28) per repeat instead gives 5.8e-7 and 6.3e-7. Either way it is about 0.0005–0.0006 Wh, so "about 0.0005 Wh" passes. The "about 160×" ratio, though, ranges from about 120× to 165×.
- **"Over a million times":** 95→99% is 407 − 281 = 126 kWh a day, and 126 ÷ 7.7e-5 ≈ 1.6 million. ✓
- **CO₂:** 7.7e-5 kWh × ~315 kg/MWh ≈ 0.024 g for Chronos-2 ✓. LightGBM gives about 0.00015 g ✓. One step up is tens of kg (ERCOT 95→99%: 88 → 127 kg) ✓.
- **T4 idle:**
  - Fold 1's baseline is 31.7–32.4 W; fold 2's is 26.5–27.9 W. Neither settled below 15 W (flagged in the files).
  - 32 W × 24 h = 0.77 kWh, or 0.65 kWh at 27 W. Both are under 1% of 126 kWh ✓.
- **The formal reason stays first.** Slide line 2 says "the same at every level, so it cancels out of every step (protocol v0.6, V6)". The speaker notes say the small size is "the extra reassurance, not the rule". ✓

**Wording changes:**
1. Change "about 160× LightGBM's energy" to **"more than 100× LightGBM's energy"**. The ratio is 120–165× depending on how the training share is combined.
2. Change "its measured idle ~32 W × 24 h ≈ 0.8 kWh" to **"its measured idle draw, about 27–32 W, × 24 h ≈ 0.7–0.8 kWh"**. Fold 2 idled at about 27 W.
3. Optional: change "Chronos-2 needs a GPU" to "Chronos-2 runs on a GPU (our rule, D52)". It can run on a CPU; we chose the GPU.
4. Optional: change "CO₂ on ERCOT (~310 kg/MWh)" to "~315 kg/MWh", the weekday mean. The grams do not change.

**Verdict: passes; change wording 1 and 2.**
