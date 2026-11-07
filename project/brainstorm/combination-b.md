# Combination B: bigger AI or smarter use of AI?

Draft by Reina · 2026-11-05 · Combines ideas 0 (v2), 1 (headroom), 4 (cost-aware goal) and 5 (shared servers) from [assessment.md](assessment.md). Cloud only (bread dropped, proposed by Reina). For team discussion; not adopted.

## In plain words

A cloud provider wastes electricity on servers that are switched on but idle. There are three ways to cut that waste:

1. **A bigger forecaster.** Predict demand more accurately, then add a fixed safety margin. Costs extra computing.
2. **A smarter goal.** Keep the same model, but train it for "enough servers 99% of the time" instead of "the exact number", so its margin grows when demand is jumpy and shrinks when it is calm. Costs no extra computing.
3. **Shared servers.** Let two AI services share one pool, so their busy hours partly cancel. Costs no forecasting at all.

We compare all three at the same reliability, on real Azure traffic, and ask which saves the most. For the first one we also report **headroom**: how many times more energy the forecaster could use before it stops paying for itself, and how that changes as AI gets more efficient.

## Research question

> In cloud AI serving, at the same reliability, which cuts more idle-server energy: a more complex forecaster, a cost-aware training goal, or sharing servers between services? Do these levers add up or replace each other, and how much headroom does each forecaster have before its own energy outweighs what it saves?

## Design

**Starting point (baseline):** each service has its own cluster; a simple accurate forecaster (seasonal naive) plus a fixed margin, tuned so that at most 1% of 5-minute intervals are overloaded.

**The three levers**, each switched on alone from the baseline, then in combination:

| Lever | Settings | Applies to |
| --- | --- | --- |
| Model | naive, exponential smoothing, ARIMA (industry reference, SageServe), gradient boosting, small neural net + one large pre-trained model (Chronos-2; was Chronos-Bolt until D34) | all |
| Goal | accurate + fixed margin, or cost-aware (quantile) | gradient boosting, neural net, Chronos-2 (it outputs quantiles up to 0.99); naive, smoothing and ARIMA stay accurate + fixed margin. Plus a no-AI control: naive with an hour-of-day margin (Steven, v0.5) |
| Servers | separate clusters, or one shared pool | all |

**Runs.** The full grid is small, so we run all of it rather than only one lever at a time: 3 demand series (conversation, code, both combined) × (6 accurate models + 3 cost-aware versions + 1 no-AI control) = **30 forecast runs** (24 before ARIMA and the control were added; D34), each followed by a simulation over the Azure week. One lever at a time gives the **ranking**; the grid shows whether levers **add up or replace each other**, e.g. whether a bigger model still helps once servers are shared.

**Headroom.** For each forecaster: idle energy saved compared with the baseline, divided by the forecaster's measured energy (training + forecasting). Two further views need **no extra runs**:
- *Cluster size:* the saving grows with the size of the cluster while the forecaster's energy does not, so headroom scales with size. Shown for 1 to 1,000 nodes.
- *Efficiency progress:* dividing forecaster energy by 2× and 10× shows how headroom grows as hardware and models improve.

## Variables

| Variable | Role | Where its value comes from |
| --- | --- | --- |
| Model | We vary it | Our own runs |
| Goal (accurate vs cost-aware) | We vary it | Our own runs |
| Servers (separate vs shared) | We vary it | Data we have: Azure 2024 conversation and code traces, overlap 12–16 May |
| Cluster size; efficiency gain | Reporting axes, no extra runs | Scenarios |
| Request load | Fixed | Data we have: Azure LLM Inference Trace 2024 (earlier days train; BurstGPT dropped for training, D29) |
| Reliability target (≤ 1% of intervals overloaded) | Fixed, with one check at another level | Our choice |
| Interval and forecast lead time (5 minutes, one interval ahead) | Fixed | Our choice; idea 3 explains why the lead time matters |
| Requests per node | Fixed, with a 2× check | External source: DynamoLLM, ML.ENERGY benchmarks |
| Idle power per node | Fixed | External source: Latif et al. 2024, 1.86 kW per 8×H100 node |
| Idle kWh, overloaded intervals, forecaster kWh, headroom | Result | Computed / measured |

**Count:** we vary 3 (plus 2 reporting axes) · fixed 5 · from external sources or guesses 2. Scores: parameters 2 (8 in total), guesses 3.

**Stated assumptions:** servers are interchangeable between the two services (needed for sharing); idle energy = switched-on capacity not needed × idle power; overload is a reliability limit, not an energy cost.

## What the answer would look like

- **Figure 1, lever ranking:** idle energy saved per day compared with the baseline, for each lever on its own, minus the forecaster's energy.
- **Figure 2, do levers add up?** The extra saving from the biggest model on separate vs shared servers, and with an accurate vs a cost-aware goal.
- **Figure 3, headroom:** each forecaster's headroom against cluster size, with arrows for 2× and 10× efficiency.
- **One sentence:** "At 99% reliability, sharing servers saves X%, a cost-aware goal Y% and the largest model Z% of idle energy; on a shared pool the large model adds only W%, and it uses N times less energy than it saves."

## Why this combination

- **It holds up whichever way the results go.** If forecaster energy turns out negligible, the lever ranking is still a result; if it is not, headroom shows where.
- **No new guesses.** All four ideas rest on the same two published numbers.
- **It tests the project's core assumption** (more accurate = less waste) and gives companies a ranked, reusable answer: where to spend effort first.

## Risks

1. **The levers may interact strongly**, so a one-at-a-time ranking alone could mislead. We report the full grid.
2. **Sharing assumes interchangeable servers.** If the two services run different models, switching costs time (idea 3). We state this, and the 8% capacity check is a rough lower bound.
3. **Only one week of Azure data with both services.** Training on BurstGPT and testing on Azure, as v2 already plans.
4. **Lead time fixed at 5 minutes.** Longer start-up delays would favour forecasting; checking that adds a parameter, so it is left as one sentence and future work.
5. **Workload.** Compared with v2: three cost-aware versions, one large model and the shared series. The neural net needs a custom quantile loss.
6. **Cloud only.** Reina proposes dropping bread from this combination, which roughly halves the work. Consequences for the team to accept: Albert Heijn is no longer the company case (the case becomes Azure's public traces, from Microsoft, a US company), the proposal title and bread data, prices and emission factors fall away, and the proposal must say why the focus changed again.

## Stages (if adopted)

B is built in stages, so a smaller result is guaranteed even if later stages run out of time. Each stage gives a complete answer on its own.

| Stage | What it adds | Answer it gives | When |
| --- | --- | --- | --- |
| **1. Must deliver** (Steven's idea 4) | Baseline; v2's model ladder; accurate vs cost-aware goal; one service (conversation) | Is the most accurate forecaster the least wasteful one? | Baseline and ladder running by 10 Nov; complete by 13 Nov |
| **2. Planned** | Chronos-2 as the large model; headroom, by cluster size and with 2× and 10× efficiency | Does a much bigger forecaster pay off, and for how long as AI gets more efficient? | By 18 Nov; stages 1–2 shown at the **19 Nov check-in** |
| **3. If time allows** | Shared servers (code + conversation); the full 30-run grid | Which lever comes first, and do they add up? | By 23 Nov, only if stage 2 is done by 18 Nov |

**Cut-off rule.** If stage 2 is not done by 18 Nov, we drop stage 3 and finish stage 2. 24–30 Nov is kept free for fixes and reruns; results are frozen on 30 Nov, and the full report draft is due 7 Dec (schedule moved earlier on 6 Nov, D26). If Chronos-2 cannot be run or metered, stage 2 uses the neural net as the largest model and says so. The presentation (3 Dec) and writeup (10 Dec) report the highest stage completed.

**What the proposal promises:** stage 1 for certain; stages 2 and 3 as planned extensions with this cut-off.
