> **What this file is for:** a draft of candidate explanations for the six F1 first-look observations, for the three of us to accept, change or drop before the talk (Reina asked, 2 Dec 2026 ~20:10 CST). Each is labelled **arithmetic** (follows from numbers already viewed and checked) or **hypothesis** (plausible, not tested; testing it would be new exploration, which needs prior approval under Step 4). No new analysis was run for this draft. Drafted by Reina's AI; nothing here is decided.

# F1 first look: candidate explanations (draft, for team decision)

Source of every number: `meetings/first-look-2026-12-02.md` and the committed runs (`results/runs_shaped.csv`, `data/carbon/profiles.csv`). Azure chat, scale 0.1, LightGBM, the 2 like days, unless stated.

## 1. Each point of reliability costs more than the one before (95→99% is 2–3× the cost per point of 90→95%)

- **Arithmetic.** The tuned buffer (share of the forecast) grows faster than the level: 90% ≈ 6–7%, 95% ≈ 8–10%, 99% ≈ 14–16%, 100% ≈ 20–22% (15 / 16 May). Going 90→95% adds about 2.5 points of buffer for 5 points of reliability; 95→99% adds about 6 points of buffer for 4 points. Idle kWh follows the buffer.
- **Hypothesis (why the buffer grows that way).** The last short minutes come from rare, large forecast misses (sudden spikes). Covering one more rare miss means raising the buffer in every 5-minute interval of the day, although it is used in very few. So each step up buys fewer avoided short minutes per extra server.
- **Talk sentence:** "The last few short minutes are the rare spikes. To cover them you keep extra servers on all day, so each point of reliability costs more than the one before."
- **Limit:** shown robustly for LightGBM only (Azure 95→99%, BurstGPT 95→99.9%); other rows inconclusive (David's check).

## 2. The extra carbon is spread over the day, not concentrated in the dirtiest hours (Azure: ERCOT 27–29%, PJM 19–23% in the dirtiest 25% of hours)

- **Arithmetic.** With the buffer a share of the forecast, extra servers are added in every hour roughly in proportion to demand, so the extra carbon falls where the demand is, not where the grid is dirty. And the grids' hourly intensity varies only moderately (weekday average: ERCOT 270–364, PJM 331–368 kg/MWh), so no small set of hours dominates.
- **Hypothesis.** ERCOT's share slightly above 25% and PJM's below would come from how chat demand lines up with each grid's dirty evening hours under our assumed time zones. Not tested; the Azure region is not published, so this alignment is itself an assumption.
- **Talk sentence (changed after Steven's check, 3 Dec):** "The extra carbon is spread across the day, roughly where the users are: the buffer has to be on whenever users are, so it can't be moved to cleaner hours. On average hourly intensity, ERCOT's hours differ by about a third and PJM's by about a tenth. What the marginal plant would emit is a different question we did not measure."
- **Steven's check (`meetings/explanations-check-steven-2026-12-03.md`):** numbers pass (LightGBM alone: ERCOT 27.0–27.7%, PJM 21.5–23.2%). "Shifting would not help" was dropped: it is a marginal-intensity claim (V13). Steven also proposes a fairer "even" benchmark: if the extra kWh were flat over the day, the dirtiest 6 hours would hold 27.8% on ERCOT and 26.3% on PJM (more than 25%, because those hours are dirtier per kWh). On that benchmark ERCOT is about flat and PJM below flat. This is a new number from `profiles.csv`, so it needs the team's OK before the talk uses it; until then say "close to 25%" and not "evenly".
- **Limit:** average, not marginal, intensity (protocol V13); marginal intensity could change this.

## 3. PJM carbon is about 10% above ERCOT for the same kWh

- **Arithmetic.** PJM's weekday average intensity is about 346 kg/MWh, ERCOT's about 315: 10% higher. The kWh are identical (same runs); only the grid factor differs.
- **Talk sentence (changed after Steven's check):** "Same servers, same electricity; on weekdays the grid it runs on changes the carbon by about 10%." Steven's check passes it (kg PJM ÷ kg ERCOT 1.100–1.111 on the 13 main LightGBM rows); over all of May the gap is 7.7%, and both test days are weekdays.

## 4. One margin all day costs about 4% less than the margin that follows the day (99%: 391 vs 407 kWh)

- **Arithmetic.** On 15 May at 99%, the day-following buffer ranges about 5–12 spare servers (largest at the afternoon peak, smallest at night); the one margin is about 8–9 all day (buffer strip on the levels page).
- **Hypothesis.** Azure chat's forecast misses do not grow in proportion to demand: a share-of-forecast buffer is generous at the peak and tight at night, and tuning to 99% has to cover the tight night hours, which inflates the peak. A fixed margin matches a roughly constant miss size better. This contradicts the reason for D96 (margins that follow the day), so it matters.
- **Checked (D100, exploration, `meetings/miss-vs-demand-check-2026-12-02.md`):** on the tune days, demand in the busiest third of intervals is 1.44× the quietest third, but LightGBM's 90th-percentile miss is only 1.04–1.08× larger. The misses are about constant in size, so the hypothesis is supported (2 days; not yet checked by David or Steven).
- **Talk sentence (if kept):** "Surprisingly, a fixed margin was slightly cheaper on Azure chat: the misses don't grow with demand. This is one check on one day, so we report it, not a rule." Robustness for the one-margin rule is inconclusive (1 usable day).

## 5. Copy-yesterday cannot hold a level

- **Arithmetic** (from the runs). Its buffer, tuned on the day before, overshot on 15 May (at most 2 short minutes in every run) and undershot on 16 May (16 short minutes even at the strictest target). Where measured it costs more (95%: 370 vs 281 kWh).
- **Talk sentence:** "A forecast that just copies yesterday swings too much from day to day: a buffer tuned yesterday doesn't hold today."

## 6. Chronos-2 costs about the same as LightGBM (99%: 401 vs 407 kWh)

- **Hypothesis.** Ten minutes ahead, both forecasts are mostly "the last 5 minutes plus the daily shape", so their misses, and hence the buffers they need, are similar. Not tested.
- **Talk sentence:** "Two very different models, one trained on our data and one pre-trained elsewhere, need about the same buffer. The cost of reliability is not about the model."
- **Limit:** Chronos-2's 90→95% rests on 1 usable day.

## Not explained yet

- **Scale 1 gives about 1/14 of the kWh, not 1/10.** At scale 1 the fleet is about 10× smaller, and whole-server rounding matters more for a small fleet; that is a guess, not checked. Suggest not raising it in the talk.

## For the team to decide

For each of 1–6: keep, change or drop, and whether hypotheses 1, 2, 4 and 6 are said in the talk as "likely reason" or left out. The check for 4 was approved (D100) and supports the hypothesis.
