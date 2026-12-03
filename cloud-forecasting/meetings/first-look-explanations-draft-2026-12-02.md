> **What this file is for:** a draft of candidate explanations for the six F1 first-look observations, for the three of us to accept, change or drop before the talk (Reina asked, 2 Dec 2026 ~20:10 CST). Each is labelled **arithmetic** (follows from numbers already viewed and checked) or **hypothesis** (plausible, not tested; testing it would be new exploration, which needs prior approval under Step 4). No new analysis was run for this draft. Drafted by Reina's AI; nothing here is decided.

# F1 first look: candidate explanations (draft, for team decision)

Source of every number: `meetings/first-look-2026-12-02.md` and the committed runs (`results/runs_shaped.csv`, `data/carbon/profiles.csv`). Azure chat, scale 0.1, LightGBM, the 2 like days, unless stated.

## 1. Each point of reliability costs more than the one before (95→99% is 2–3× the cost per point of 90→95%)

- **Arithmetic.** The tuned buffer (share of the forecast) grows faster than the level: 90% ≈ 6–7%, 95% ≈ 8–10%, 99% ≈ 14–16%, 100% ≈ 20–22% (15 / 16 May). Going 90→95% adds about 2.5 points of buffer for 5 points of reliability; 95→99% adds about 6 points of buffer for 4 points. Idle kWh follows the buffer.
- **Arithmetic (moved from hypothesis after David's check).** One buffer share c is applied to every 5-minute interval, so any increase adds servers in every interval, used or not.
- **Supported by the D100 table (David's check):** within each group the 99th-percentile miss is about 1.3–1.6× the 90th, so the last short minutes come from a few large misses. Nothing shows they are demand *spikes* rather than forecast errors in general.
- **Talk sentence (changed after David's check, 3 Dec):** "The last few short minutes come from a few large forecast misses. One buffer covers the whole day, so covering them keeps extra servers on in every interval, and each point of reliability costs more than the one before."
- **Limit:** shown robustly for LightGBM only (Azure 95→99%, BurstGPT 95→99.9%); other rows inconclusive (David's check).

## 2. The extra carbon is spread over the day, not concentrated in the dirtiest hours (Azure: ERCOT 27–29%, PJM 19–23% in the dirtiest 25% of hours)

- **Arithmetic.** With the buffer a share of the forecast, extra servers are added in every hour roughly in proportion to demand, so the extra carbon falls where the demand is, not where the grid is dirty. And the grids' hourly intensity varies only moderately (weekday average: ERCOT 270–364, PJM 331–368 kg/MWh), so no small set of hours dominates.
- **Hypothesis.** ERCOT's share slightly above 25% and PJM's below would come from how chat demand lines up with each grid's dirty evening hours under our assumed time zones. Not tested; the Azure region is not published, so this alignment is itself an assumption.
- **Talk sentence (changed after Steven's check, 3 Dec):** "The extra carbon is spread across the day, roughly where the users are: the buffer has to be on whenever users are, so it can't be moved to cleaner hours. On average hourly intensity, ERCOT's hours differ by about a third and PJM's by about a tenth. What the marginal plant would emit is a different question we did not measure."
- **Steven's check (`meetings/explanations-check-steven-2026-12-03.md`):** numbers pass (LightGBM alone: ERCOT 27.0–27.7%, PJM 21.5–23.2%). "Shifting would not help" was dropped: it is a marginal-intensity claim (V13). Steven also proposes a fairer "even" benchmark: if the extra kWh were flat over the day, the dirtiest 6 hours would hold 27.8% on ERCOT and 26.3% on PJM (more than 25%, because those hours are dirtier per kWh). On that benchmark ERCOT is about flat and PJM below flat. This is a new number from `profiles.csv`, so it needs the team's OK before the talk uses it; **Approved by Reina, 3 Dec (D103):** the talk uses the flat benchmark: "ERCOT 27–29%, about what flat extra electricity would give (28%); PJM 19–23%, below its flat value (26%)."
- **Limit:** average, not marginal, intensity (protocol V13); marginal intensity could change this.

## 3. PJM carbon is about 10% above ERCOT for the same kWh

- **Arithmetic.** PJM's weekday average intensity is about 346 kg/MWh, ERCOT's about 315: 10% higher. The kWh are identical (same runs); only the grid factor differs.
- **Talk sentence (changed after Steven's check):** "Same servers, same electricity; on weekdays the grid it runs on changes the carbon by about 10%." Steven's check passes it (kg PJM ÷ kg ERCOT 1.100–1.111 on the 13 main LightGBM rows); over all of May the gap is 7.7%, and both test days are weekdays.

## 4. One margin all day costs about 4% less than the margin that follows the day (99%: 391 vs 407 kWh)

- **Arithmetic.** On 15 May at 99%, the day-following buffer ranges about 5–12 spare servers (largest at the afternoon peak, smallest at night); the one margin is about 8–9 all day (buffer strip on the levels page).
- **Hypothesis.** Azure chat's forecast misses do not grow in proportion to demand: a share-of-forecast buffer is generous at the peak and tight at night, and tuning to 99% has to cover the tight night hours, which inflates the peak. A fixed margin matches a roughly constant miss size better. This contradicts the reason for D96 (margins that follow the day), so it matters.
- **Checked (D100, exploration, `meetings/miss-vs-demand-check-2026-12-02.md`; rerun identical by David's AI, `meetings/explanations-check-david-2026-12-03.md`):** on the days the buffers were tuned on, the forecast level (about demand) in the busiest third of intervals is 1.44× the quietest third, but LightGBM's 90th-percentile miss is only 1.04–1.08× larger. The misses grow much less than demand, which is consistent with one margin being about 4% cheaper (the check does not compute the cost). Noise is about 10–15% (each 90th percentile rests on about 10 intervals); do not quote the 99th percentile.
- **Talk sentence (changed after David's check):** "LightGBM's misses barely grow with demand, so a buffer that scales with demand is larger than needed at the peak. One check on two days; we report it, the method stays as decided in advance." Robustness for the one-margin rule is inconclusive (1 usable day).

## 5. Copy-yesterday cannot hold a level

- **Arithmetic** (from the runs). Its buffer, tuned on the day before, overshot on 15 May (at most 2 short minutes in every run) and undershot on 16 May (16 short minutes even at the strictest target). Where measured it costs more (95% on 16 May: 370 vs 283 kWh for LightGBM on the same day; David's check).
- **Talk sentence (changed after David's check):** "On our two days, a buffer tuned yesterday didn't hold today for a forecast that just copies yesterday." Passes David's check.

## 6. Chronos-2 costs about the same as LightGBM (99%: 401 vs 407 kWh)

- **Mechanism dropped from the talk (David's check).** "Mostly the last 5 minutes plus the daily shape" is true of LightGBM by construction but untested for Chronos-2; testing it would be new exploration. If asked: "We have not tested why; at 10 minutes ahead recent demand carries most of the information, which is a likely reason." At 90% and 95% Chronos-2 is a little cheaper (16 May: 194 vs 208 and 251 vs 283 kWh).
- **Talk sentence (changed after David's check):** "Two very different learned forecasters, one trained on our data and one pre-trained elsewhere, need about the same buffer." (Not "the cost is not about the model": copy-yesterday is also a model and behaves very differently.)
- **Limit:** Chronos-2's 90→95% rests on 1 usable day.

## Not explained yet

- **Scale 1 gives about 1/14 of the kWh, not 1/10.** At scale 1 the fleet is about 10× smaller, and whole-server rounding matters more for a small fleet; that is a guess, not checked. Suggest not raising it in the talk.

## Status (3 Dec)

All six checked by non-authors: #2, #3 by Steven's AI (`explanations-check-steven-2026-12-03.md`), #1, #4, #5, #6 by David's AI (`explanations-check-david-2026-12-03.md`); their wording is applied above. The takeaway and the flat benchmark are approved (D103).

## For the team to decide (before the checks)

For each of 1–6: keep, change or drop, and whether hypotheses 1, 2, 4 and 6 are said in the talk as "likely reason" or left out. The check for 4 was approved (D100) and supports the hypothesis.
