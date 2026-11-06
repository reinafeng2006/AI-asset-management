> **Draft v0.2 · 2026-11-05 · trimmed to two pages · not yet approved by the team.** Based on [combination B](../project/brainstorm/combination-b.md) (D25).

# Bigger AI or Smarter Use of AI? Cutting Idle-Server Energy in Cloud AI Serving

**THE CHILI** · Reina Feng (reinafeng2006@uchicago.edu) · Steven Zhang (stevenz66@uchicago.edu) · David Lee (djlee2@uchicago.edu)
CMSC 29520 Sustainability and Computing · Project proposal · 6 November 2026

*Change of focus.* Our 23 October submission proposed studying AI at Albert Heijn. Narrowing to bakery forecasting, we found the forecaster's energy negligible next to wasted bread, leaving no trade-off to study. In cloud AI serving both the waste and the AI's cost are electricity, so we moved there.

## 1. Project idea

AI services run on GPU servers that must be on before requests arrive, because starting a server and loading a model takes time. Providers forecast demand and keep a safety margin of extra servers. Idle servers still draw power, about 1.86 kW per 8×H100 node (Latif et al., 2024); too few servers means slow answers or errors.

Idle energy can be cut three ways: **a bigger forecaster**, which uses computing itself; **a smarter training goal**, at no extra cost; or **sharing servers between services**, with no forecasting at all. **Our question: at the same reliability, which cuts the most idle energy, do the three add up or replace each other, and how much energy could a bigger forecaster use before it stops paying for itself, now and as AI becomes more efficient?**

The smarter goal targets a mismatch. Forecasters are trained to be accurate, treating over- and under-forecasts alike, and a fixed margin is added afterwards. A **cost-aware (quantile) forecaster** instead aims for "enough servers 99% of the time", so its margin shrinks when demand is calm and grows when it is volatile. This tests whether the most accurate forecast is the least wasteful.

**Related work.** DynamoLLM (Stojkovic et al., 2025) and Google's 2025 Gemini study show that idle and over-provisioned capacity is a major part of AI serving energy; Google reports a 33× fall in energy per prompt in one year, and Epoch AI estimates leading AI chips gain about 40% energy efficiency a year. Quantile targets are standard in inventory planning (the newsvendor rule). We have not found a study comparing forecaster size, a cost-aware goal and server sharing in idle energy while counting the forecaster's own energy.

**Feasibility.** Microsoft's public Azure trace gives real request times for two AI services, already downloaded and checked. Idle energy follows from a stated rule and two published numbers, and the forecasters are open models whose energy we meter.

## 2. Data

| Need | Source |
| --- | --- |
| Demand | **Azure LLM Inference Trace 2024** (Microsoft, CC-BY), downloaded and checked: 27.3M requests, 12–18 May 2024; conversation and code traces overlap 12–16 May. BurstGPT (121 days) for training |
| Idle power | 1.86 kW per idle 8×H100 node (Latif et al., 2024) |
| Requests per node | Benchmarks (DynamoLLM; ML.ENERGY), tested ×½ to ×2 |
| Large forecaster | Chronos-Bolt, open pre-trained model (Amazon) |
| Forecaster energy | Metered (CodeCarbon / GPU power readings) |

Idle power and requests per node are the only external numbers; everything else is data or our measurement.

## 3. Analysis

1. **Rule.** Every 5 minutes, servers on = forecast ÷ requests per node + margin; idle energy = unused capacity × idle power. Every set-up is tuned to at most 1% overloaded intervals, so comparisons are **at equal reliability**.
2. **Baseline.** Separate clusters; seasonal-naive forecast with a fixed margin.
3. **Levers.** *Model size:* naive, exponential smoothing, gradient boosting, small neural network, Chronos-Bolt, trained for accuracy. *Goal:* the last three as quantile forecasters. *Sharing:* both services in one pool. 3 demand series × 8 forecaster versions = 24 runs, giving each lever's effect alone and whether they add up.
4. **Headroom** = idle energy saved ÷ the forecaster's own energy; above 1 it pays off. Savings scale with cluster size and efficiency gains divide the forecaster's energy, so we report headroom for 1–1,000 nodes and at 2× and 10× efficiency without extra runs.

## 4. Creativity

Putting an organisational change (sharing) and AI changes on one energy scale; condensing "how much AI is worth it" into one measure that moves with technology; and metering a small forecasting workload.

## 5. Success criteria and benefit

Success means, at equal reliability: (1) idle energy per forecaster, accurate and cost-aware; (2) each forecaster's headroom across cluster sizes and efficiency gains; (3) at stage 3, the saving from sharing and whether it lowers a bigger forecaster's value. "Accuracy plus a tuned margin is enough" also counts. The benefit is a ranked, reusable answer for providers: what to do first, and when a bigger forecaster is worth its electricity.

## 6. Stages and milestones

| Date | Milestone |
| --- | --- |
| 13 Nov | Data loaded; baseline and model ladder on the conversation service |
| 19 Nov | **Check-in, stage 1 (guaranteed):** accurate vs cost-aware forecasters |
| 26 Nov | **Stage 2:** Chronos-Bolt and headroom. **Stage 3 if time allows:** sharing and full grid (dropped if stage 2 is not running by 22 Nov) |
| 3 Dec / 10 Dec | Presentation / final report |

## 7. Results skeleton

**Fig. 1** idle energy saved per lever, net of forecaster energy. **Fig. 2** accuracy rank vs waste rank. **Fig. 3** headroom vs cluster size, with 2× and 10× efficiency. **Fig. 4** (stage 3) largest forecaster's gain on separate vs shared servers. **Table 1** per set-up: error, idle kWh, overloaded intervals, forecaster kWh, headroom. We can conclude the lever ranking and when a bigger forecaster pays off for this workload; we cannot conclude Microsoft's actual savings.

## 8. Red team

- **"Requests per node drives everything."** It sets absolute kWh; we test ×½ and ×2 and expect the ranking to move less.
- **"Forecaster energy is negligible, so headroom is trivially large."** Then headroom says by how much; the lever ranking does not depend on it, and Chronos-Bolt on small clusters tests the edge.
- **"Services can't share servers freely."** We state the interchangeable-server assumption; sharing is stage 3.
- **"A tuned fixed margin may match a quantile model."** Then that is the finding.
- **"Our hardware isn't Azure's."** We report how far forecaster energy must change to flip a decision.
- **Fallback.** Train on BurstGPT if one week is too short; use the neural network as the largest model if Chronos-Bolt cannot be run or metered.
