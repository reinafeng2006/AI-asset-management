> **What this file is for:** Reina's tick-off checklist for the in-person meeting with Rajini Wijayawardana on Tue 1 Dec 2026, about 14:00 in JCL 395. It lists what to tell her, our own view on the big-picture question for her to challenge (added after the brainstorm), and what to ask her, with space for notes. Her answers feed #48 (the main carbon source, due before tonight's 20:00 first look) and talk page 10. No result has been viewed; nothing is decided here.

# Rajini meeting, Tue 1 Dec, 14:00, JCL 395

She must leave by 15:30. Questions are in priority order, so the most important ones come first if time runs short.

## Tell her (2 min)

- [ ] **Electricity Maps:** Steven got academic access with his own licence. In his cross-check against our EIA-based profiles, Electricity Maps values come out about 6% lower; the gap between the sources stays within 9%. The dirtiest hours match on 6 of 6 for ERCOT and 5 of 6 for PJM.
- [ ] **EIA-930 timing:** we count "hour ending X" as the hour that starts at X−1, as she pointed out.
- [ ] **No results yet, on purpose:** the 80 Azure runs are done, but nobody looks at them before the team's first look tonight at 20:00.
- [ ] **Her feedback is in the plan:** reliability is framed as SLO percentiles; "headroom" is retired; we use one simple forecaster and average carbon intensity on ERCOT and PJM; we only compare test days that look like their tuning day.

## Our own view on the big picture (say it, then let her challenge it)

This is a hypothesis to test, not a finding. Results are first viewed tonight at 20:00.

- [ ] **Who would use it:** most likely the people who set SLAs. They choose the reliability target but usually don't know what the last "nine" costs in electricity and carbon.
- [ ] **Would a provider trade reliability for carbon:** not for its core paid service, where reliability is a promise. It might for tiered service: free users, batch API calls or requests that can wait could run at 95% instead of 99.9%. So the message is "keep high reliability for the requests that need it", not "lower reliability".
- [ ] **What the grid and the hour add:** if the extra carbon falls mostly in each grid's dirtiest hours, a second lever is a looser margin in dirty hours and a stricter one in clean hours (future work F2). F1 measures where the cost falls; F2 would use it.
- [ ] **One sentence to open with:** "We think the people most likely to use this are those who set SLAs: the electricity and carbon cost of each extra nine, and the hours it falls in, could support tiered reliability or a margin that follows the grid's hours. Do you think providers would actually think this way?"
- [ ] **If she says providers never touch reliability:** then page 10 shifts to "place and time are the levers, and our data shows how much they differ".

## Ask her

- [ ] **1. Bigger picture (her main point).** Would a provider ever trade reliability for carbon, or is reliability fixed by its service agreements, so that place and time are the real levers? Who would use a "cost per extra level of reliability": operators, people writing SLAs, or sustainability reporting?
  - Notes:
- [ ] **2. Average vs marginal carbon intensity.** Is average defensible if we say plainly that it likely understates the carbon of extra load in clean hours?
  - Notes:
- [ ] **3. Main carbon source (#48).** EIA as main and Electricity Maps as the cross-check (our AI's recommendation: the raw files can't be shared under the licence), or the other way round?
  - Notes:
- [ ] **4. PJM timing.** Has she seen a one-hour offset between Electricity Maps and EIA for PJM? Which source is right?
  - Notes:
- [ ] **5. Our limit.** Azure has only 2 test days that resemble their tuning day. Is it fine to show Azure for 90–99% only, and BurstGPT (121 days) as an upper bound for 99.9–100%?
  - Notes:
- [ ] **6. Talk page 10.** May we quote her view on the provider questions in Thursday's talk?
  - Notes:

## Before leaving

- [ ] Ask if she is OK with a short follow-up email if anything comes up before Thursday.
- [ ] Thank her. Her office hours are Wed 9–10 if needed.

## Other notes

-
