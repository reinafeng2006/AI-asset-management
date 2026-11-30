> **What this file is for:** Steven's task S5 (sprint 30 Nov): a full-text reading of Topcu et al. 2026 to confirm or correct our novelty line (protocol v0.6 §2, V21), plus FREESH, which Topcu's related work points to and which turns out to be the closest work found. Verdict: our line stands, but FREESH should be cited and the line slightly sharpened. Checker: Reina.

# Novelty check: Topcu et al. 2026, and FREESH

## Topcu et al. 2026, "Dissecting the Carbon-SLO Tension in Geo-Distributed LLM Serving" (arXiv 2610.14571v1, PDF read in full)

| Question | What the paper does | Section |
| --- | --- | --- |
| Is the fleet fixed or provisioned over time? | **Fixed:** 4 datacenters × 4 nodes (8×A100-40GB) per run; runs of 200 s | V-A, Table II |
| Demand forecasting to size capacity? | **None.** The provisioner polls live state; forecasting appears only in related work (SLIT, MARLIN) | III-A, VII |
| Reliability-level sweep with carbon per level? | **No.** SLOs fixed (TTFT 3,000 ms, TPOT 100 ms); it sweeps a scheduler knob α, load and topology | V-A, V-C |
| Workload | **Synthetic Poisson arrivals**; prompts from CNN-DailyMail, OpenOrca, GovReport; no Azure trace or BurstGPT | V-A |
| Carbon data | Electricity Maps, hourly, grid average (generation-weighted); 4 regions | II, V-A |
| Idle power | Counted (about 72 W per A100 + 300 W host); idle and host energy are 28–81% of the remaining carbon | III-B, VI |
| Pointer to our gap | "a load-aware engine activator that adjusts the number of active engines to the demand" is named as motivated, **not implemented** | VI |

**Verdict:** our line is **confirmed** against Topcu: they route requests over a fixed fleet; we size the fleet from a forecast and sweep the reliability level. Their own finding that idle energy is up to 81% of the remaining carbon supports our focus on spare servers.

## FREESH (arXiv 2511.00807v2, HTML read about 70%; Appendix D.3 not reached)

Named in Topcu's related work as periodically provisioning inference workers across datacenters from marginal emissions and load. **This is the closest work found:**

- It **does scale** GPU pools every 30 minutes and **does forecast** traffic (an LSTM), with a risk parameter α for throughput underestimation.
- It uses **marginal** emissions (PJM five-minute locational marginal rates) and a 24-hour production trace (from DynamoLLM). Its runs last 30 minutes to 1 day.
- It does **not** sweep SLO or reliability levels or α, or report carbon per level, in the part we read. The sensitivity analysis varies workload level, classifier accuracy, system parameters and scale. The SLO is fixed at 5× latency.

## Proposed novelty line (replaces v0.6 §2 "Position", for Reina to decide)

> "Carbon–SLO trade-offs have been studied for request routing across datacenters (Topcu et al. 2026) and autoscaling (Qi et al. 2024, CASA), and FREESH (2025) provisions LLM GPU pools from traffic forecasts and marginal emissions at one fixed SLO. We ask what each extra reliability level, from 90% to 100%, costs in electricity and grid carbon when servers are provisioned from a demand forecast, on real multi-day LLM traces."

**Talk version (one line):** "Others route or schedule at one fixed SLO; we put a price on each extra level of reliability."

## Limits of this check

- Topcu: read in full by a web-fetch summary, not line by line by a person.
- FREESH: about 70% of the HTML read; its forecasting and emission appendices (D.3, D.4, A.2) were not reached. The "no α or SLO sweep" finding covers the read part only.
- Other close papers found by Reina's AI (Qiu et al. DSN 2024; ASPLOS 2024) are still snippet-only.
