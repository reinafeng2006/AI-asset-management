> **What this file is for:** Reina's AI's stage 1 review (30 Nov) of the v0.6 draft: obstacle O7 (is the F1 question still new, and will the conclusion be honest?) and choices C5 (what to suspend) and C7 (resolving the C3 pause). Finding: the novelty claim must be narrowed, because carbon-vs-SLO trade-offs are already studied; F1's distinct part is forecast-driven provisioning at each reliability level on real LLM traces. No result value was viewed; nothing was run.

# Stage 1 review: Reina's part (O7, C5, C7)

## O7a. Is the question still new? **Fix needed (wording), not a blocker**

New sources found today (abstracts; full text only for the first):

| Paper | Overlap with F1 | Difference |
| --- | --- | --- |
| Topcu et al., "Dissecting the Carbon–SLO Tension in Geo-Distributed LLM Serving", arXiv 2610.14571 (Oct 2026) | **Close.** LLM serving; carbon vs SLO violations; hourly grid carbon (Electricity Maps, per the full-text summary) | Routes requests between datacenters with a **fixed** GPU fleet; no reliability-level sweep; no demand forecasting; synthetic Poisson arrivals, not Azure or BurstGPT |
| Qi et al., CASA, arXiv 2409.00550 (2024) | Carbon vs SLO violations in autoscaling | Serverless containers, not GPU LLM serving |
| Zhang, Song, Sahoo, arXiv 2504.00518 (2025) | Carbon and reliability in datacenters | Workload migration across sites; not LLM-specific |
| Qiu et al., "When Green Computing Meets Performance and Resilience SLOs", DSN 2024 | Carbon together with SLOs | Search snippet only; not read |
| ASPLOS 2024, "Optimizing the Cost of Reducing Cloud Carbon Emissions" | Carbon vs completion time | Search snippet only; not read |

**Conclusion.** "Nobody links carbon and SLOs" would be false. Still not found in what we read: **how much carbon each reliability level costs when a forecaster decides how many GPU servers to keep on, on real LLM demand traces.** All sources above keep the fleet fixed or study other systems.

**Proposed wording** (draft §1 and talk): "Carbon–SLO trade-offs have been studied for request routing and autoscaling (Topcu et al. 2026; Qi et al. 2024). We ask a narrower question: what each extra level of reliability costs in electricity and grid carbon when servers are provisioned from a demand forecast, on real LLM traces." Add these papers to `sources.md` and the report's related work. Read the full text of Topcu et al. before 3 Dec.

## O7b. Will the conclusion be honest? **Sound, with two additions**

The draft's prohibited interpretations (§2), the "where each dataset may speak" rule (§6.3) and "not reached" reporting cover the main risks. Two additions:

1. **Achieved reliability may cluster.** In Phase A most forecasters were more reliable than targeted (protocol v0.4). If several targets land on nearly the same achieved level, the steps cannot be separated. Add to §6.2: "if two targets' achieved levels are closer than half their target gap, the step is reported as not separable". The saved re-simulations at 0.5–5% give extra bracketing points.
2. **Say plainly what changed and why** in the talk and report: the original three-option comparison was replaced after the check-in feedback, before any energy result was viewed (D90). This keeps the change from looking post hoc.

## C5. What to suspend: **sound, with a records fix**

- The list is right for 3 Dec. BurstGPT is correctly **not** suspended (it is the 10 Dec part of F1, C9).
- **Fix needed:** suspended items still appear as current in other files: `alignment-guide.md` (three options, headroom), `models.md` (option table), `project/explainers.json` (cards on headroom, options A/B/C), and the check-in deck. After approval, mark them "suspended by v0.6" rather than deleting (preserve originals, AGENTS.md).
- "Headroom" (Rajini: wrong term) should be listed explicitly as **retired**, not just suspended.

## C7. Resolving the C3 pause: **sound, with a contract fix**

- Reading results at achieved reliability (draft §6.1–6.2) removes the reason for the pause: C3 required at least 80% of *versions* to bracket 1% achieved so that versions could be compared; F1 compares *levels* of one version, so that condition no longer applies.
- **Fix needed:** C3 is a clause of the stage contract and the check registry (CHK-04, CHK-12–14). Approval must record that C3 is **retired for F1** (a contract amendment), not silently ignored; #36 is then closed by that record.

## Summary for the vote on #43

| Item | Verdict | Action |
| --- | --- | --- |
| O7a novelty | Fix needed | Narrow the claim (wording above); cite Topcu et al. 2026 and CASA; read Topcu full text |
| O7b honest conclusion | Sound + 2 additions | "Not separable" rule; state the change of focus openly |
| C5 suspend | Sound + records fix | Mark suspended items in guide, models, explainers, deck; retire "headroom" |
| C7 C3 pause | Sound + contract fix | Record C3 retired for F1; close #36 |

**Resources:** about 40 minutes; coordinator about 30,000 tokens (estimated); web-fetch sub-agent 43,034 tokens (measured).
