> **What this file is for:** the agreed meaning and limits of every term the research question depends on, plus the list of decisions still open, so the protocol, code and report all use the terms the same way. **New so far:** demand is measured in tokens rather than requests, because server load depends on tokens; which token count to use (A1) was reopened after Microsoft's SageServe turned out to forecast input tokens. The other decisions (A2–A6, B1–B6, C1–C4) were taken at the H1 meeting (D52, 12 Nov 2026) and are ticked below with the result under each; the terms below are not yet rewritten to match, so where a term disagrees with its D52 result (e.g. term 1, output tokens in the main analysis), D52 governs. **New (18 Nov, relay leg 15):** B4's D52 result now says that D87 replaces "training counted in full against each test day" with training kWh ÷ 28 per test day (R124).

# Definitions and boundaries

Working record of the terms the research question depends on. Agreed with Reina on 6 Nov 2026, one term at a time. **Draft, not yet confirmed by the team.** Each entry gives the definition, the boundary (what is excluded or assumed), and why.

Research question (proposal v0.6): *At the same reliability, which option saves the most idle electricity, do they add up or overlap, and how much electricity could a bigger forecasting model use before it stops paying for itself, now and as AI becomes more efficient?*

## Open decisions

Reorganised on 6 Nov 2026 after the [industry-practice](background/industry-practice.md) search. 🆕 marks items raised or reopened by that search. They are taken in order A1 → A2 → A5 → A3/A4 → A6, then B, then C. Tick each one when it is decided and move its result into the matching term below.

**A. What we run** (shapes the simulation; decide first)

- [x] **A1 🆕 Which tokens measure demand** (term 1; B3 was chosen earlier and is now reopened). Options: output only, input only, a weighted sum, or keep B3. Reason for reopening: SageServe forecasts *input* tokens per second, which suggests input is the bottleneck for prompt-heavy traffic.
  - **D52 result:** Decided (D52): weighted, 0.47 × input + output; input-only and output-only are checks; `data/processed` is rebuilt before any forecast.
- [x] **A2 🆕 Lead time and decision interval** (term 3). Options: 5, 10 or 15 min, or one in the main analysis and another as a check. SageServe reports about 10 min to redeploy and re-provisioning about every 15 min. A longer lead time makes forecasting matter more.
  - **D52 result:** Decided (D52, with the protocol; D-m1): lead time 10 min in the main analysis; 5 and 15 min are re-forecast variations (protocol §3).
- [x] **A3 🆕 Baseline** (term 9). Options: "same time last week + fixed margin" only, or also a reactive baseline driven by utilization thresholds, which is the real industry baseline.
  - **D52 result:** Decided (D52, minor items pass (D-m2)): leave the reactive baseline out; named as a limitation.
- [x] **A4 🆕 How many no-AI controls** (term 5). Options: the hour-of-day margin only, or also a margin set as a percentage of recent load, as SageServe does.
  - **D52 result:** Decided (D52, minor items pass): leave the second control out unless time allows; `control_hod` is the no-AI control.
- [x] **A5 Reliability definition and where margins are tuned** (term 6). What counts as "short"? Is the margin tuned on a separate calibration span or on the test data (the latter is leakage)? Steven's point: at 5-min resolution, 1% is only about 3 short intervals a day; options are 1-min intervals or more test days.
  - **D52 result:** Decided (D52, D-M4): short = demand above capacity in a 1-minute check; the margin is tuned on a separate tune day; the reliability band comes from a pre-test check (tune 13 May, measure 14 May, copy-yesterday) before any test-day result is read, fallback 0.75%–1.5%.
- [x] **A6 Training data.** Options: BurstGPT, or the first Azure days with BurstGPT as a fallback. Steven's point: BurstGPT comes from a different service.
  - **D52 result:** Decided (D52, D-IN1–D-IN4; D-m5): David's data and folds are accepted; training uses the Azure trace days only, and BurstGPT is not training data (D29).

**B. How electricity is counted**

- [x] **B1 Counting waste** (term 2). Options: whole spare servers only; unused capacity counted proportionally; or whole spare servers in the main analysis with rounding waste reported separately.
  - **D52 result:** Decided (D52, D-M10): whole spare servers are the headline; fractional unused capacity is a check.
- [x] **B2 Server default boundaries** (term 2): servers that are off use 0 W; switching on or off costs no energy; 1.86 kW was measured on a training node; sharing assumes both services run the same model.
  - **D52 result:** Decided (D52, minor items pass): the defaults stand (off = 0 W; switching costs excluded; 1.86 kW from a training node; same model on both services).
- [x] **B3 Data-centre overhead (PUE).** Exclude it, or multiply by a PUE factor.
  - **D52 result:** Decided (D52, minor items pass (D-m8)): exclude PUE and state it.
- [x] **B4 What the model's own electricity includes** (term 11). Training and forecasting are included. Are tuning and Chronos pre-training included? Over what period is training energy spread? (28 days: decided, D87.)
  - **D52 result:** Decided (D52, D-IN1–D-IN4): Steven's energy rules in `notes/energy-accounting.md` are accepted. Training and test-day forecasting count; hyperparameter search and Chronos-2 pre-training do not. Training kWh is counted in full against each test day (energy-accounting.md). **D87 (18 Nov) replaces "in full":** each test day is charged training kWh ÷ 28 + that day's forecasting kWh, for every forecaster we train; Chronos-2 pre-training stays excluded.
- [x] **B5 Headroom time window** (term 12). Saved and used electricity must cover the same span.
  - **D52 result:** Decided (D52, with `notes/energy-accounting.md`): saved and used electricity cover the same test-day span, per fold.

- [x] **B6 Spare capacity vs saved electricity** (David, 6 Nov). Fewer reserved servers does not prove fewer powered servers: spare capacity may be reassigned, kept warm or switched off, and these lead to different sustainability conclusions. David's proposal:
  - report spare server-hours as the main modelled outcome (counted per B1);
  - report electricity savings only for the switch-off case, as eligible server-hours × idle power, stating off-state power and excluded switching costs (B2);
  - for reassignment, report capacity freed for other work, not electricity avoided, because a system-wide energy claim would need a counterfactual for that work;
  - use the same baseline, time window and switch-off assumption for headroom (B5), and label it conditional.

  Proposal v0.9 adopts the main point: server-hours, with electricity under the switch-off assumption. Also linked to A2: whether a server is switched off, kept warm or lent elsewhere changes how long it takes to come back.
  - **D52 result:** Decided (D52): spare server-hours are the main modelled outcome; electricity only under the switch-off assumption, headroom labelled conditional.

**C. How results are interpreted**

- [x] **C1 Definition of "add up / overlap"** (term 10), e.g. the saving from two options together compared with the sum of their savings alone.
  - **D52 result:** Decided (D52, D-M2): the interaction number plus its 2×2 table, against copy-yesterday on separate servers.
- [x] **C2 Fleet-size scaling** (term 13). Options: scale results proportionally, or simulate scaled demand. Larger fleets see smoother demand, so proportional scaling may overstate savings.
  - **D52 result:** Decided (D52, with protocol T8): fleet size is simulated from subsampled demand at fixed seeds, not scaled proportionally; it can only make the fleet smaller (so it cannot reach the proposal's 1,000 servers).
- [x] **C3 What "AI becomes more efficient" scales** (term 14). Options: the forecaster's energy only, or idle server power as well. Scaling only the forecaster favours bigger models.
  - **D52 result:** Decided (D52, D-M3): only forecaster energy is divided by 2 and 10; scaling idle power too cancels out, and a note says so.
- [x] **C4 CO₂ conversion** (Steven's point). None, or one line using a grid emission factor.
  - **D52 result:** Decided (D52, minor items pass): one line with a stated grid factor, report only.

## 1. Demand

*Main-analysis choice reopened as A1, pending the decision below.*

**Definition.** Demand is the number of **tokens** a service must process in a 5-minute interval, taken from the Azure LLM Inference Trace 2024. It is not the number of requests.

- **Main analysis:** output tokens only. Server capacity is then output tokens per second per server, from one sourced benchmark.
- **Sensitivity check:** weighted tokens, w × input tokens + output tokens. Here w = c_in / c_out, the cost of one input token relative to one output token. In practice w = decode throughput ÷ prefill throughput, measured on the same hardware and model, so w < 1. The value of w must come from a sourced measurement. The check shows whether the coding service's conclusions change, since that service has long inputs.

**Evidence for A1: check on 6 Nov 2026** ([checks/token_check.py](checks/token_check.py)). Run by Claude on the full traces, 7 days per service, 2,016 five-minute intervals each. Descriptive only, not independently verified.

| | Coding | Conversation |
| --- | --- | --- |
| Requests, dates | 16.8 M, 10–16 May | 27.3 M, 12–18 May |
| Input tokens per request: median / mean | 1,930 / 2,511 | 928 / 1,632 |
| Output tokens per request: median / mean | **8** / 23 | 41 / 106 |
| Input ÷ output, all tokens | **111** | 15.5 |
| Input ÷ output per interval: median (5th–95th percentile); CV | 106 (82–129); 0.14 | 15.4 (14.0–16.6); 0.05 |
| Correlation, input vs output: levels / 5-min changes / deviations from the time-of-day mean | 0.993 / **0.60** / 0.989 | 0.989 / 0.93 / 0.990 |
| Top-1% peak intervals shared by input and output | **7 of 20** | 15 of 20 |
| Peak ÷ mean: input / output / requests | 3.42 / 3.14 / 3.24 | 1.74 / 1.62 / 1.79 |

**Reading.**

- **Conversation:** input and output move together almost exactly. The ratio barely varies, short-term changes correlate at 0.93, and most peaks coincide. Which token measure we pick changes the scale but hardly the shape, and scale is already covered by the half/double capacity check.
- **Coding:** the median output is 8 tokens, so the load is almost all input (prefill and KV memory). Output-only would describe the wrong bottleneck. The two series agree on the daily pattern, but their 5-minute changes correlate at only 0.60, and they share only 7 of 20 peak intervals. Since margins are set by peaks, the choice can change results for coding.

**Side finding:** the proposal's "27.3 million requests, 12–18 May" is the conversation trace alone. Both traces together hold 44.1 M requests, and the coding trace runs 10–16 May.

**Why tokens.** Server load depends on tokens, not request count. LLM requests vary widely in length, and the trace records input and output tokens for every request.

**Why output tokens in the main analysis.** Generating output (decode) takes one model pass per token and dominates GPU time. Reading input (prefill) processes all input tokens in parallel and is cheap per token. Output-only needs one external number; the weighted sum needs a second one (w).

**Boundary (assumptions of a linear token cost).** The weighted sum treats each token as having a fixed cost. It ignores:

1. attention cost growing faster than linearly for very long inputs;
2. long inputs making each output token slower;
3. batching, which lowers the cost per token as load rises;
4. GPU memory (KV cache), which may limit how many requests run at once before time does.

This approximation is acceptable for capacity planning at 5-minute intervals with whole servers, and because the study ranks options rather than estimating absolute energy. Points 1, 2 and 4 bear most on the coding service.
