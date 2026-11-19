> **What this file is for:** the professor's feedback on the 19 Nov check-in, written down the same day (task T27), with Reina's reading of it as a change of focus toward sustainability through the power grid and the options the team must choose between before any Phase B energy value is viewed. Nothing here changes the method yet: under the check-in rule, feedback that would change methods goes to a recorded team decision.

# Check-in feedback (19 Nov 2026)

## What the professor said (as relayed by Reina)

1. **Relation to the power grid.**
2. **Sustainability should get more attention.**
3. **Simplify: some parameters are not important.**

Reina's reading: **a change of focus.** Not yet a decision (decisions-waiting #40).

**Reina's direction (19 Nov, later):** "make it more related to the theme of sustainability through power grid". So the new theme is **sustainability through the power grid**: options 1b and 2a below move to the front, and simplification frees the time. Still to be confirmed by the team and recorded as a decision (#40).

## Why the timing matters

- Phase B has run, but **nobody has viewed any energy or savings value** (C3 pause, #36). A change of focus decided now is still declared before results are seen; decided after viewing, it would be post hoc.
- Fixed dates: 3 Dec presentation, 10 Dec report. About two weeks remain.
- Earlier decisions this would reopen: **D65 item 3** (no hourly carbon weights, because no sourced hourly series for the datacenter's region; a constant grid factor stays as a limitation, C4) and **AI-19** (no full life-cycle assessment).

## Options for each point (AI proposals, not decisions)

### 1. Power grid

| Option | What it means | Cost | Risk |
| --- | --- | --- | --- |
| 1a. Grid framing only | Report savings in grid terms: kWh per day, average kW of load avoided, what that equals for a larger fleet; discuss AI datacenters as a growing grid load | Writing only | Weak if the professor wants analysis |
| 1b. Carbon by hour | Turn each hour's saved electricity into CO2 using an hourly grid carbon-intensity series for a US region for 10–19 May 2024 (e.g. public grid-operator data) | A bounded data check first, then a post-processing step on saved idle kWh per hour (no new runs) | The Azure trace's region is not published, so the region is an assumption to state; reopens D65 item 3 |
| 1c. Grid-aware operation | Change the policy itself, e.g. keep fewer spare servers when the grid is dirtiest | New method and new runs | Too large for two weeks; a future-work item |

### 2. Sustainability

| Option | What it means |
| --- | --- |
| 2a. Lead with CO2, not only kWh | Headline in CO2 avoided (via 1b, or a stated average grid factor), kWh kept as the measured basis |
| 2b. Put the forecaster's own footprint in front | Headroom already compares savings with the forecaster's own electricity; present it as "does AI pay back its own footprint?" |
| 2c. Limits stated plainly | No life-cycle (manufacturing) emissions, water or PUE in the main figure (AI-19); one paragraph each |

### 3. Simplify

Which parameters the professor meant is **not recorded**; ask before cutting. Candidates the plan carries that do not change the main answer:

| Candidate to drop or move to an appendix | Today |
| --- | --- |
| Capacity grid ×2, ×1, ½, ¼, 1/10 | Planned Block 3 variation |
| Start-up time 5 and 15 min | Planned Block 3 variation |
| "AI more efficient" ÷2, ÷10 (C3) | Planned check |
| 6-hour blocks, 0.5% and 2% trade-off curve | Secondary analyses |
| Input-only and output-only demand | Checks |
| Headroom-ranking check, day-of-week check | Descriptive checks |
| Alibaba as an extra company | Surveyed only |
| 2.7 kW idle-power calculation | Undecided |

Keep: the three options, net electricity saved, headroom, spare server-hours, the matched-reliability rule, Azure chat and coding, BurstGPT (D88, if its design is decided in time).

## What happens next

1. Reina confirms what the professor meant by "parameters" and "grid" (if known).
2. The team decides #40: which options above, in writing, before any Phase B energy value is viewed, together with #36.
3. The protocol gets a dated amendment; dropped items are listed as dropped, not silently removed.

## Reframed research question (open: decide at the next meeting)

Reina narrowed it to Q1 or Q3 (19 Nov); Q2 alone was not chosen. **Not decided:** the team picks one at the next meeting (decisions-waiting #41).

- **Q1. Carbon through the grid.** "For AI chatbot and coding services, how much grid carbon do idle GPU servers waste, and which approach (a bigger forecaster, a smarter goal or shared servers) cuts the most emissions once the forecaster's own emissions are counted, on grids with low and high carbon intensity?" One headline metric (CO2); simplest; most direct answer to "sustainability through the power grid".
- **Q3. Carbon and grid load.** Q1's carbon headline plus a second measure: load avoided at the grid's busiest hours (closest to Rajini Wijayawardana's grid-capacity work). More complete, but two outcomes, which works against "simplify".

Both keep the simulation; both need hourly idle electricity and hourly grid data (bounded data check, not yet approved). Q3 also needs hourly grid-load data for the same regions.

## Consultant suggested by the professor

Rajini Wijayawardana (rajini@uchicago.edu), PhD student in Andrew Chien's Large-scale Sustainable Systems Group (zero-carbon cloud; datacenter–grid coordination). Verified paper: Lin, Wijayawardana et al., "Exploding AI Power Use: an Opportunity to Rethink Grid Planning and Management", ACM e-Energy 2024, arXiv 2311.11645. Questions to ask her once the question is fixed: which hourly grid data to trust (carbon intensity or load, US regions, May 2024); carbon per hour versus load at grid peak hours as the metric; whether comparing a few grids is a sound way to handle the Azure trace's unknown region.
