> **What this file is for:** task R1 of the F1 sprint: the page-by-page outline of the 15-minute final talk on Thu 3 Dec 2026 (speakers, timing, which figure goes where, speaker notes), built on protocol v0.6 (D91) and the sprint extras (D92). **New (30 Nov 2026, Reina's AI):** written before any F1 energy or carbon result has been viewed; result pages hold placeholders that are filled only after the first look (Tue 1 Dec 20:00) and the second look (Wed 2 Dec 20:00). **1 Dec:** pages 2 and 10 add the provider framing Rajini asked for (what the question means for an AI inference provider), as open questions, before any result was viewed. Checker: David.

# Final talk, Thursday 3 Dec 2026: outline

**Length and grading.** 15 minutes, 150 points (`checkin-2026-11-19.md`). Target 14:00 in rehearsal (Wed 2 Dec 21:00). All three speak.

**Speakers.** Reina: question, method, results. David: data, simulator, BurstGPT. Steven: carbon and the grid.

**The one sentence the audience should leave with** (filled after the first look; candidate shape only): "For an AI chatbot service, going from X% to Y% reliability costs about N times more electricity per percentage point, and on a [grid] the extra carbon falls mostly in [hours]."

**Rules for every page** (protocol v0.6 §2, §6; D91, D92):
- Only numbers from runs checked by someone other than their author, read at the agreed first looks.
- Azure only at 90, 95 and 99%. 99.9% and 100% are shown as "too few minutes to estimate".
- BurstGPT only as an **upper bound** for a large service, and only if task D7 is done by Wed 18:00 (gate 4); otherwise it appears on page 10 as a next step.
- Carbon is "if this service ran on grid X". It uses average intensity, not marginal intensity, and is never a real datacenter's total.
- Units: per test day, per 1,000 servers or shares.
- No "headroom" (retired, V9).
- The Canva deck link stays out of the repository (D83).

## Pages

| # | Time | Page | Speaker | Content | Figure / source |
| --- | --- | --- | --- | --- | --- |
| 1 | 0:00–1:00 | **Reliability has a carbon price** | Reina | AI chatbots keep spare GPU servers on so users never wait. An idle 8×H100 server still draws about 1.86 kW. How much electricity and carbon does each extra "nine" of reliability cost? Team and members | Title image only |
| 2 | 1:00–2:00 | **The question, and why a provider should care** | Reina | v0.6 §2 question, verbatim. Reliability levels 90 / 95 / 99 / 99.9 / 100%, read as SLO percentiles of minutes without enough servers. Two grids (ERCOT, PJM) and the hour of day. **Provider framing (added 1 Dec, after Rajini's email):** the reliability target an AI chatbot provider picks decides how many servers sit idle, and so its electricity and carbon. Nobody prices that choice. Say it as an open question, not a finding: what does each extra level cost, and does it depend on where and when the service runs? | Simple ladder graphic of the five levels, with a cost tag left blank ("?") on each step |
| 3 | 2:00–3:00 | **What changed since the check-in, and why** | Reina | Said openly (v0.6 §6.7): the check-in plan compared three ways to save energy (a bigger forecaster, a 99% goal, sharing servers). After feedback from the professor (grid, sustainability, simplify) and from Rajini Wijayawardana (SLO percentiles, one simple forecaster, average carbon intensity), we replaced it with one question about the price of reliability. We decided this **before looking at any energy result**, and recorded it (D90, D91) | Before/after box; decision IDs in small print |
| 4 | 3:00–4:45 | **Data: real AI chatbot demand** | David | Azure LLM inference trace 2024 (chat, one week, weighted tokens). Why only 2 test days count: the like-day rule (same day type, hourly shape r ≥ 0.9, total within 15%), which only folds 1 and 2 pass. So Azure can speak at 90–99% only (at 99% about 29 short minutes in total). BurstGPT (121 days) adds many days for the high-reliability end | Demand plot (input data, allowed now); like-day table from v0.6 §5.1.2 |
| 5 | 4:45–6:15 | **Simulator: whole servers, decided every 5 minutes** | David | Every 5 minutes, forecast demand 10 minutes ahead (LightGBM; copy-yesterday and Chronos-2 as checks, D97) and switch servers on, with a safety margin that follows the day: a share of the forecast, one share per reliability level, tuned on a separate day (D96; the old single margin is kept as a check). Count short minutes and spare server-hours. Main fleet: 10× Azure chat's demand on the same servers (about 20–76 servers), 1× as a check. 100% is run as target 0.05% (0 short minutes allowed on the tune day) | One diagram: forecast → margin → servers → short minutes / spare hours |
| 6 | 6:15–7:45 | **From spare servers to grid carbon** | Steven | Idle kWh = spare server-hours × 1.86 kW. kg CO₂ = kWh ÷ 1000 × hourly intensity. ERCOT vs PJM, May 2024 weekday and non-weekday profiles, local time. Source: EIA-930 × EIA 2023 factors (main; #48 closed, D98/D99); limits line (S3, checked 1 Dec): "Cross-checked against Electricity Maps: about 6% lower on both grids, same dirtiest hours on ERCOT, 5 of 6 on PJM" (citation: Electricity Maps (2026), *PJM Interconnection / Electric Reliability Council of Texas 2024 Hourly Carbon Intensity Data*, version 9 Feb 2026, https://www.electricitymaps.com); eGRID sanity check | `figures/carbon-profiles-may2024.png` (Steven's S4 draft, input data only; after S2 is verified) |
| 7 | 7:45–9:30 | **Result 1: the reliability price curve (Azure chat)** | Reina | kWh and kg CO₂ per test day at each achieved reliability level, both grids. Step costs per level (v0.4 interpolation, never extrapolated). Each step is marked "ok", "not reached" or "not separable". Robustness: in total and on both like test days, otherwise "inconclusive" | `price_curve_chat_lgbm_c0.1.png` from `src/f1_analysis.py` (after first look). Scale-1 check in backup |
| 8 | 9:30–11:00 | **Result 2: the grid and the hour matter** | Steven | The same extra electricity under both grids: carbon of each step on ERCOT vs PJM. Share of each step's extra carbon in each grid's dirtiest 25% of hours, as the bridge to grid-aware operation (future work F2) | `dirtiest_share_*.png` from `f1_analysis.py` (after first look) |
| 9 | 11:00–12:15 | **Result 3: the high-reliability end (BurstGPT), as an upper bound** | David | Only if D7 is done by Wed 18:00. Step costs up to 100% on 8–10 like test days. Superposition check: how much of the cost is the small service's burstiness. Overlap with Azure at 90–99%: agreement or gap. If D7 is not done: one line, "BurstGPT is our next step", and move its time to page 10 | BurstGPT price curve (after second look, Wed 20:00) |
| 10 | 12:15–13:15 | **What this could mean for a provider, and its limits** | Reina | 2–3 plain takeaways, written after the first look and only from what the results show. **Questions for a provider (added 1 Dec; answered only as far as the results allow):** would it trade some reliability for carbon, or is reliability fixed? Is choosing the grid, or the hours, a more realistic lever than the target? Who would use a "cost per extra level": operators, SLA writers, or sustainability reporting? Rajini's view from the 1 Dec talk goes here if she agrees. Limits: 2 Azure test days; average, not marginal carbon (likely understates the carbon of extra load in clean hours); no PUE or start-up energy; a simulated fleet, not a real datacenter; BurstGPT keeps small-service burstiness. Prior work: carbon–SLO trade-offs studied for routing and autoscaling (Topcu et al. 2026; Qi et al. 2024); we price each reliability level for forecast-based provisioning on real LLM traces | Text page with the three provider questions; novelty line as confirmed by S5 |
| 11 | 13:15–14:00 | **Who did what, and questions** | each reads their own line | Contribution columns (each person writes their own line; the others read it before Wed 21:00). How we used AI: AI wrote and checked code under written rules; every method decision was taken by the team and logged; every output was checked by someone other than its author | Three columns |

**Backup pages** (only if asked):
- the like-day rule in numbers;
- scale 1 (real Azure fleet size) results;
- the 2.7 kW upper end of the absolute range (×1.45);
- the exact-hours carbon check (10–19 May 2024);
- Azure chat folds 3–4 as an unlike-day check (descriptive, never in the main result);
- how 100% is defined (target 0.05%);
- Azure coding folds 2–4 (D92), if ready by the second look.

## What goes where, by source

| Figure or table | Produced by | Ready | Viewed first at |
| --- | --- | --- | --- |
| Demand plot, like-day table | David (input data) | now | any time |
| Carbon profiles ERCOT/PJM | Steven, S2/S4 | after S2 verification | any time (input data) |
| Price curve, Azure chat, scales 0.1 and 1 | Reina's AI, R4 (`f1_analysis.py`) | Tue 18:00 | **Tue 1 Dec 20:00, all three** |
| Dirtiest-25% share | Reina's AI, R4 | Tue 18:00 | Tue 1 Dec 20:00 |
| BurstGPT price curve and superposition | David D7, Reina's AI R5 | Wed 19:00 (cut-off 18:00) | **Wed 2 Dec 20:00, all three** |
| Coding folds 2–4 (backup) | David D6, Reina's AI R5 | Wed 19:00 | Wed 2 Dec 20:00 |

## Open points for the team

1. **#44:** the statement the robustness check tests (currently "each step costs more per percentage point than the step before", in total and on every like day). Decide before Tue 20:00, because page 7's wording depends on it.
2. **Page 9:** keep BurstGPT if D7 makes the cut-off, otherwise make it one line on page 10 (gate 4; nothing to decide now).
3. **Page 3** names the professor and Rajini Wijayawardana. Check that each is happy to be named.
4. **Talk title.** Proposed: "The carbon price of reliability: what each extra nine costs an AI chatbot".

## Preparation timeline

| When | What | Who |
| --- | --- | --- |
| Mon 30 Nov 23:00 | This outline checked | David |
| Tue 1 Dec 20:00 | First look (Azure chat); fill pages 7, 8, 10 | all three |
| Wed 2 Dec 18:00 | BurstGPT cut-off (gate 4) | David |
| Wed 2 Dec 20:00 | Second look; fill page 9 or drop it | all three |
| Wed 2 Dec 21:00 | Slides done (R7, D8, S4); timed rehearsal, target 14:00 | all three |
