> **What this file is for:** Reina's proposed report extension (3 Dec, "option 2"). It asks whether charging more in busy hours, or in dirty hours, so that flexible requests move to cleaner hours, cuts the carbon of reliability. It sets out the design, the choices people must make, the budget and who does what. Nothing runs until Reina approves the scope, budget and expected outcomes below. The professor may be consulted first.

# Proposal: does moving flexible requests out of busy or dirty hours cut carbon? (draft, 3 Dec 2026)


**Status:** proposed by Reina's AI, not approved. This is an exploration chosen **after** the F1 results were viewed. It changes no main result, criterion or conclusion. The report must label it as exploration, as with D105 and D106.

## 1. The question

Providers could charge extra in some hours so that requests that can wait move elsewhere in the day. Two pricing policies:

- **P1, busy-hour surcharge:** move a share of flexible demand out of the day's **busiest** hours.
- **P2, carbon-aware surcharge:** move the same share out of the grid's **dirtiest** hours.

**Question:** compared with no shifting, how much does each policy change the electricity and carbon of reaching each reliability level (90, 95, 99%, and 99.9% on BurstGPT)? Does a busy-hour charge cut carbon at all?

**Why it is worth asking:** our results already show that the extra carbon does not lean towards the dirtiest hours (Texas: about an even share; PJM: less). So busy hours and dirty hours may not line up, and a busy-hour charge may save electricity but little carbon. If so, that is a concrete, useful conclusion for providers and for policy.

## 2. Design (proposed; each choice can be changed)

| Item | Proposal | Why |
|---|---|---|
| Services | Azure chat (steady) and BurstGPT (bursty), each with its own margin rule (D96) | Same as the main study, so the baseline is our existing results |
| Days | The same like days as the main study (protocol v0.6) | Keeps comparisons fair. Unusual days stay a separate next step |
| Forecaster | LightGBM only; Chronos-2 only if time allows | Both forecasters behaved alike in the main study |
| Which hours | The 25% of hours (6 of 24), **fixed in advance like a price list**: P1 = the 6 hours with the highest average demand on the training days; P2 = the grid's 6 dirtiest hours on its typical day. Demand is moved to the grid's 6 cleanest hours, spread evenly over their minutes | A surcharge is announced before the day, so it cannot use the test day's own demand. Same 25% cut as our dirtiest-hours measure |
| Direction in time | Requests can only wait, never run earlier. Work from an evening source hour lands in the **next** morning's clean hours. Because each test day resembles the day before (like days), we treat the day as a loop: what today's clean hours receive equals what today's source hours send. A maximum wait (e.g. 12 h) is a choice to confirm | A deferred request cannot travel back in time; the loop uses the like-day assumption we already rely on |
| How much | 10% and 20% of demand in the source hours, plus 0% (no shift, the baseline) | A small and a larger flexible share. The real share is unknown; we ask the professor |
| Grids | Texas (ERCOT) and Mid-Atlantic (PJM). P2 is run per grid, because their dirty hours differ | The same two grids as the main study |
| Forecast of shifted demand | In source hours: the forecast × (1 − share). In target hours: the original forecast plus the moved amount, known exactly, because it is already queued | A deferred request is known before it runs. This favours shifting a little; we say so |
| Margin | Re-tuned on the shifted tune day with the same rules. For BurstGPT, the hour-of-day shape is relearned from shifted training days | So each policy gets its own fair margin |
| Code | A new script (e.g. `src/shift.py`) that reshapes demand and forecasts and then calls the unchanged `simulator.interval_metrics` and `f1_analysis` carbon accounting. **`src/simulator.py` is not edited** | Keeps the re-simulation guard and the main results untouched |

**Outputs:** for each policy, share, grid and service:
- idle kWh and kg CO₂ at each reliability level;
- cost per point;
- the change from the no-shift baseline.

## 3. One choice that decides how valuable the answer is (needs a human decision)

Our study counts only **idle** electricity: servers on but not needed. Moving requests to cleaner hours mostly moves the electricity of **serving** them, which we do not count. So:

- **A. Idle only (as now):** answers "does shifting change the carbon price of reliability?" No new number is needed, but it misses most of the carbon a shift saves.
- **B. Idle plus serving energy:** also counts the moved requests' electricity at the cleaner hours' intensity. This needs a sourced figure for a busy server's power (Steven, from the same kind of source as the 1.86 kW idle figure). It is a method addition, so it must be clearly separated from the main results.

**Recommendation:** B, reported as two separate lines (idle carbon and serving carbon), so the main study's measure stays as it was.

**Reina's choice (3 Dec): B, idle plus serving.** Overall approval is still pending: Reina wants to understand the method step by step first and then decide whether to consult Prof. Andrew Chien.

## 4. Questions for the professor (if Reina books a meeting)

1. Is moving a share of demand to the next clean hours a fair model of flexible requests? What share is realistic (10%? 20%?), and how long may a request wait?
2. Should we count serving energy (choice B), or keep to idle energy as in the main study?
3. Is "busy-hour charge versus carbon-aware charge" the comparison worth making, or would a price signal tied to the grid's carbon in real time be expected?

## 5. Budget (estimates; there is no token telemetry, so these are labelled estimates)

| Item | Expected | Hard limit |
|---|---|---|
| AI work (design, code, tests, runs, analysis), all roles including review and repairs | ~350k tokens | 600k tokens |
| Compute | under 30 CPU minutes (re-simulation only; no new forecasts) | 2 CPU hours |
| David (verify code and outputs) | ~1.5 h | 3 h |
| Steven (busy-server power source if B; carbon check) | ~1 h | 2 h |
| Calendar | 4–6 Dec runs and checks; 7–9 Dec write-up | Stop by 8 Dec if not verified; the report then uses a discussion paragraph instead |

## 6. Who does what (schedule rule: distinct files, checked by a non-author)

- **Reina:** approves the scope; books the professor if wanted; writes the report paragraph.
- **Reina's AI (producer):** `src/shift.py`, its tests, the runs and a results note.
- **David (verifier):** checks the reshaping, the forecast adjustment, the hourly sums and a sample of runs against the code.
- **Steven:** finds the busy-server power figure (only if B); checks the carbon arithmetic.
- **Fallback:** if David is unavailable, Steven verifies the code. If neither can, the result goes into the report as unverified exploration, or is left out.

## 7. Expected outcomes, stated before running (so the result cannot steer them)

- P1 (busy hours) is expected to save some idle electricity, because smaller peaks need fewer spare servers, but to change carbon little.
- P2 (dirty hours) is expected to cut carbon more per kWh moved, but our idle-only measure may show little; most of the saving would appear under choice B.
- Any of these could turn out the other way. Negative or null results are reported as they are.

## 8. Limits to state in the report

- Simulated shifts, not observed user behaviour.
- A known queue makes shifted demand easier to forecast.
- Like days only.
- Average, not marginal, grid intensity.
- The flexible share is assumed, not measured.
