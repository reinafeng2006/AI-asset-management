> **What this file is for:** Steven's check of protocol amendment v0.6 (F1) against full transcripts of the two recordings he shared on 30 Nov: the 19 Nov check-in talk with the professor's feedback (about 20 min) and the 20 Nov meeting with Rajini Wijayawardana (about 48 min). The team's earlier notes were from Reina's notes and the Zoom summary. Transcripts were made locally with Whisper (small, English) and are imperfect; quotes below are paraphrased where the audio is unclear. **New (30 Nov 2026, Steven's AI):** created. No result value was viewed.

# F1 (v0.6) checked against the recordings

## Verdict

v0.6 matches what both people said: reliability as SLO levels (90/95/99/99.9/100%), one simple forecaster, hourly average carbon intensity for ERCOT and PJM, the test-split check, option C suspended, and the forecaster's own energy moved to the side. Seven fixes or additions below, for the team to approve with #43.

## What the professor said (19 Nov, from the recording)

1. **Energy is not sustainability impact.** We have not yet translated energy into a sustainability impact, which is the focus of the class. The traces have time of day, so we can align consumption with the actual power grid. He called it "an easy thing for you to do".
2. **Only power, not machines.** When asked about hardware and embodied carbon, he said he was only talking about power consumption.
3. **Drop what does not change the comparison.** Training and forecasting energy are the same on both sides of a comparison that uses one forecaster, so "put that on the side". On headroom: "the only thing that matters is the total electricity", so a simpler metric gives the same answer.
4. **Use Rajini as a resource.**

## What Rajini said (20 Nov, from the recording), beyond the existing notes

- **Headroom** must mean max safe capacity − current load (e.g. 100 − 80 = 20 MW); ours is not that. She also expects saved electricity to be "much, much more" than the forecaster uses, so the ratio's denominator is tiny: at most a supplementary result.
- **Carbon efficiency is not energy efficiency.** High demand can coincide with low carbon (midday solar) and low demand with high carbon; "when the grid is very brown, your forecast needs to be very good." She said the professor made the same point. This is F2.
- **Carbon data:** Electricity Maps is what her group uses, and **her group has an API**. She also showed CAISO's emissions page and named PJM.
- **Reliability:** SLOs in "nines"; providers can choose 99.9%, 90%, even 75–85%. The question is how many MW less a lower SLO needs.
- **One forecaster first; check prior work.** "Make sure no one has already done this" (the trace has been public since 2023).
- **Option C:** not central to the argument; Splitwise is about splitting. "If you share, you can save carbon" would still be an interesting finding.
- She offered follow-up by email or Zoom.

## Fixes and additions to v0.6 (for #43)

| # | Issue | Proposed fix | Owner |
| --- | --- | --- | --- |
| 1 | **§5.3 says "at least 3 of 4 test days", but C1(b) keeps only folds 1–3 (3 test days).** | Under C1(b): "in total and on all 3 like-day test days" (or 2 of 3, stated now); fold 4 reported separately as the weekend check. Decide before any F1 value is viewed. | Reina (protocol) |
| 2 | **Tiny fleet (about 4–8 servers): with whole servers, each reliability step is one server or nothing,** so the price curve will be a few jumps and steps may tie. | Report `fractional_spare_server_hours` (already in `runs.csv`) beside whole servers as the smooth curve, or declare demand scaling (e.g. ×100) before viewing. Results stay "per 1,000 servers" (§5.6). | Team; David (simulator) |
| 3 | **"Headroom" is not explicitly retired in v0.6.** Both the professor and Rajini objected to it. | Add to C5: headroom dropped from the talk and report; any ratio is renamed (e.g. "payback ratio") and kept only as a footnote. | Reina |
| 4 | **Carbon data (C4):** Rajini's group has Electricity Maps API access. | Email Rajini today asking for hourly average carbon intensity for ERCOT and PJM, 10–19 May 2024 (UTC). Use it if it arrives by 1 Dec; EIA-930 × factors stays the fallback and cross-check. | Steven (energy and parameters) |
| 5 | **F2 is what both people suggested, but v0.6 keeps it optional.** | Keep F1 as the core. Make §5.4 (share of each step's carbon in the dirtiest 25% of hours) a main slide, as the bridge to F2; F2 itself stays "if time", or future work. | Team |
| 6 | **Prior-work check was abstracts only (24 Nov).** Rajini asked us to make sure no one has done this. | One slide line citing the check and its limit ("abstracts only"); a fuller check before the 10 Dec report. | Reina's AI |
| 7 | **Rajini offered to review.** | Send her a one-paragraph summary of F1 and C1–C7 with the email in item 4, before the 3 Dec talk. | Steven |

Optional: add CAISO as a third grid (Rajini showed it; the midday solar dip gives the clearest day/night carbon contrast). Only if it adds no delay.

## What does not need changing

Idle power 1.86 kW and no embodied carbon (the professor limited it to power); forecaster energy reported once for context (§5.5); average, not marginal, intensity (Rajini's worked example used average); option C suspended; the 3 Dec and 10 Dec dates.
