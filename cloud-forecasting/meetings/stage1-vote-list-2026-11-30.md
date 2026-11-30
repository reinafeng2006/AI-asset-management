> **What this file is for:** the merged result of the three stage 1 reviews of protocol amendment v0.6 (David's AI, Steven's AI, Reina's AI, plus Steven's check against the two recordings), turned into one list for the team vote on #43. One blocker was found and has a cheap fix; Azure has 2 strict like test days, not 3. Each line says what to vote on, the recommendation and where the evidence is. No result value was viewed by any review.

# Stage 1: merged review and vote list (30 Nov 2026)

**Sources:** `stage1-review-david-2026-11-30.md` (D), `stage1-review-steven-2026-11-30.md` (S), `stage1-review-reina-2026-11-30.md` (R), `f1-review-from-recordings-2026-11-30.md` (Rec, Steven, from Whisper transcripts of the 19 and 20 Nov recordings). Each review was written by one AI and is not an independent check of its own claims; the merge below cross-checks where two reviews touch the same point.

## Headline

- **Question and method hold up.** The recordings confirm F1 matches what the professor and Rajini said (Rec). No review found a reason to drop F1.
- **One blocker, cheap fix:** editing `src/simulator.py` (for the hourly file or the 100% target) would lock out every saved forecast through the re-simulation guard R103 (D, O3). Fix: a separate module, no simulator edit.
- **Fewer Azure days than the draft says:** under the rule as written, chat fold 3 fails (0.891 < 0.9), leaving **2 like test days**, exactly at the stop rule (D, O1).
- **Novelty must be narrowed:** carbon-vs-SLO trade-offs exist (Topcu et al. 2026, CASA); F1's distinct part is forecast-driven provisioning per reliability level on real traces (R, O7).

## Vote list (recommendation in bold)

### A. Must decide before any code or run

| # | Vote on | Options | Recommendation | Evidence |
| --- | --- | --- | --- | --- |
| V1 (C1) | Like-day rule and fold 3 | (a) strict rule: chat folds 1–2 only; fold 3 joins the weekday→weekend check; (b) admit fold 3 as a named exception | **(a) strict.** Robustness rule becomes "in total and on both like test days"; say on the slide that Azure rests on 2 days | D O1; Rec fix 1 |
| V2 | Rule wording | Hourly sums (24 values), total gap relative to the tune day; add to §2: "test days were selected using their own demand" | **Adopt** | D O1 |
| V3 (O3) | Hourly output route | (a) new module `src/hourly.py` recomputing from each run's recorded margin via the unchanged `interval_metrics`, stop if hourly ≠ daily; (b) edit `simulator.py` and relax R103 | **(a)**; reuses the 16 existing capacity-1.0 runs at 1% and 5%; 64 new re-simulations | D O3 |
| V4 (O3b) | 100% level | (a) run as target 0.0005 (allows floor(0.72) = 0 short minutes on the tune day; no code change); (b) allow a literal 0 (three code places, R103 relaxation) | **(a)**, labelled 100% in every table | D O3b |
| V5 (C8) | Fleet scale | capacity × 0.1 main (= 10× Azure chat demand on the same servers; chat 20–76 servers, median 46), × 1 check | **Adopt with David's wording** (kWh at × 0.1 belong to the 10× fleet); Steven's fractional-spare curve as an extra check | D O2; Rec fix 2 |
| V6 (C2) | Forecaster | LightGBM main, copy yesterday reference (8 saved forecasts, clean provenance) | **Adopt**; **drop forecaster energy from F1 entirely** (it cancels; the professor: "put that on the side"), so no Phase B energy value needs viewing | D C2; Rec (professor 3) |
| V7 (C3) | Coding | chat only for 3 Dec; coding needs new forecasts (none saved) and its own go | **Chat only**; coding not before 10 Dec | D C3 |
| V8 (C7) | C3 pause (#36) | retire contract clause C3 for F1 (checks CHK-04, CHK-12–14), close #36 | **Retire with a recorded contract amendment** | R C7 |
| V9 (C5) | Suspend and retire | suspended list as drafted; **"headroom" retired** (professor and Rajini both objected); mark suspended items in guide, `models.md`, explainers and deck | **Adopt** | R C5; Rec fix 3 |

### B. Carbon (C4, C6)

| # | Vote on | Recommendation | Evidence |
| --- | --- | --- | --- |
| V10 | Carbon source | **Electricity Maps hourly average intensity via Rajini's group's API if it arrives by 1 Dec (Steven emails her today); otherwise EIA-930 generation × EIA factors.** EIA's BA-specific CO2 estimates are not in the bulk BALANCE file we downloaded (no CO2 columns, checked); use EIA 2023 national factors (coal 1,048, gas 435, oil 1,116, other 367 kg/MWh; renewables and nuclear 0) unless the API route works. eGRID has no per-fuel factors, so it is a sanity check only | S C4; Rec fix 4 |
| V11 | Profile details | **Adopt:** hour-ending → hour-start alignment; build in UTC, convert to local (ERCOT CDT, PJM EDT); weekday profile 22 days, non-weekday 8 weekend days + Memorial Day; direct emissions only | S O5 |
| V12 | New stop rule (input only) | **Adopt:** if a grid's May mean is more than 30% from its eGRID2022 rate (ERCOT about 350, PJM about 300–455 kg/MWh), check before use | S O5 |
| V13 | Limits wording | **Adopt:** average intensity likely understates extra-load carbon in clean hours (stated as expectation); no PUE, start-up or network energy | S O6 |
| V14 (C6) | 2.7 kW and F2 | **2.7 kW shown as the upper end of an absolute range (× 1.45), not a robustness check. F2 is future work; the "share of step carbon in the dirtiest 25% of hours" becomes a main slide as its bridge** | S C6; Rec fix 5 |
| V15 | Optional third grid | CAISO (Rajini showed it; clearest solar dip): **only if it adds no delay** | Rec |

### C. BurstGPT (for 10 Dec; needs its own go anyway)

| # | Vote on | Recommendation | Evidence |
| --- | --- | --- | --- |
| V16 | Effort and scope | **Budget 2–3 AI days plus verification, not 1; reduced first scope:** one 28-day training cycle, 5 targets, checks on a fixed subset of about 8 days | D O4 |
| V17 (C9b) | Scaling and its check | **k from training days only, applied as `capacity_scale` = 1/k; replace the k/2, 2k checks by a superposition check** (sum several same-type days so independent traffic adds up), which actually tests the burstiness bias | D C9; S O4 |
| V18 (C9a) | Weekday rule | **Adopt David's exact rule** (lowest two consecutive positions of conversation volume over training days; fall back to no day type if the dip is under 10%) | D C9 |
| V19 (C9c) | 28-day frozen model | **Needs a runner change**; otherwise "retrain every 28 days" silently becomes daily | D C9 |
| V20 | Wording | **Adopt:** timestamps are local to the service but the zone is not stated (README: "calibrated to the local time zone"), so hour of day is the trace's own clock; README says scaling is allowed ("you may scale"), not prescribed; files 1+2 include failed requests (zero response tokens); BurstGPT step costs are an **upper bound** for a large service; priced with a typical May 2024 grid day, the trace's own season unknown | D O4; S O4 |

Note on V20: David's review says "no time zone is given" and Steven's says "local time"; both are right. The README says "calibrated to the local time zone" without naming it (checked 30 Nov by Reina's AI).

### D. Framing and outreach

| # | Vote on | Recommendation | Evidence |
| --- | --- | --- | --- |
| V21 (O7) | Novelty claim | **"Carbon–SLO trade-offs have been studied for routing and autoscaling (Topcu et al. 2026; Qi et al. 2024). We ask what each extra reliability level costs in electricity and grid carbon when servers are provisioned from a demand forecast, on real LLM traces."** Read Topcu et al. in full before 3 Dec; one slide line on the prior-work check and its limit | R O7; Rec fix 6 |
| V22 | Honest-conclusion additions | **Adopt:** "not separable" rule when two targets reach nearly the same achieved level; state openly that the three-option comparison was replaced after feedback, before any energy result was viewed | R O7 |
| V23 | Rajini | **Steven emails her today:** one-paragraph F1 summary, the vote outcome, and the request for Electricity Maps data (V10) | Rec fixes 4, 7 |

## Proposed board rows (after the vote; all proposed until confirmed)

From David's review: 100% as target 0.0005; hourly output as a separate module; strict like-day rule (2 Azure days); capacity × 0.1 = 10× demand. From Steven's: EIA/Electricity Maps carbon route; BurstGPT as an upper bound. From Reina's: narrowed novelty; C3 retired. Reina's AI adds them once the team has voted, so the rows carry the decision ID.

## After the vote

1. Record the approval as a decision (D91) with the V-numbers chosen; revise the v0.6 draft accordingly and merge it into `protocol.md`; record the contract amendment retiring C3; close #36, #39, #42, #43.
2. Steven: email Rajini (V23). David's AI: write `src/hourly.py` with tests; a separate verifier checks it. Steven's AI: build the carbon profiles and run the sanity check. Reina's AI: records, suspended-item markings, and the new talk outline.
3. Then the 64 Azure re-simulations, integrity checks, and only then the first look at results together.
