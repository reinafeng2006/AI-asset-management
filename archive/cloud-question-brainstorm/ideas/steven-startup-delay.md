# Idea: Smarter forecasting or faster start-up?

Author: Steven · Date: 2026-11-05 · Builds on: proposal v2 (row 0)

## The question
Servers have to be switched on before requests arrive, and starting one (booting, loading a large model) takes time. How does that start-up delay change how much a smart forecaster is worth, and at what delay does it start beating simply reacting to the current load?

## Why it's interesting
- **It asks why forecasting is needed at all.** If servers started instantly, a store or cloud provider could just react to demand and nobody would need a forecast. Forecasting is only worth anything because of the delay.
- **A decision companies actually face.** Make AI start up faster (engineering) or forecast better (more AI)? The answer is a delay threshold: below it, faster start-up beats smarter forecasting.
- **The same logic covers bread.** The bake-off time in a store plays the role of start-up delay, so the result transfers to the bread case without new parameters. We wouldn't model that in this idea.
- **Possible surprise (untested).** For short delays, a simple reactive rule may do as well as the most complex model. If so, the value of AI forecasting comes from slow start-up, not from the AI.

## Key variables

| Variable | Role | Where its value comes from |
| --- | --- | --- |
| Start-up delay (e.g. 0, 1, 5, 15 min) | We vary it | External source for a realistic range: large-model loading times of seconds to minutes reported in serverless LLM papers (e.g. ServerlessLLM, OSDI 2024; **not yet read**) |
| Forecaster: reactive (use current load), naive, gradient boosting, small neural network | We vary it | Our own runs, v2's ladder plus a reactive rung |
| Request load per minute | Fixed | Data we have: Azure LLM Inference Trace 2024 |
| Availability target (e.g. ≤1% of minutes overloaded) | Fixed | Our choice; methods are compared at the same availability |
| Requests per node | Fixed | External source: DynamoLLM / ML.ENERGY benchmarks |
| Idle power per node | Fixed | External source: Latif et al. 2024, 1.86 kW per 8×H100 node |
| Idle kWh at the availability target | Result | Computed |
| Forecaster kWh | Result | We measure it |
| Delay at which each forecaster beats reactive (net kWh) | Result | Computed |

**Count:** we vary 2 · fixed 4 · from external sources or guesses 3

## What the answer would look like
One chart: start-up delay along the bottom, net kWh saved compared with the reactive rule up the side, one line per forecaster. Where a line crosses zero is the delay at which that forecaster starts to pay off. One sentence: "If servers start in under X minutes, smarter forecasting adds little; speeding up start-up is worth more."

## Biggest risk
- **Start-up uses energy too.** Powering servers on and loading models has a cost we'd need to estimate or leave out. Leaving it out favors reacting.
- **Real systems keep a pool of warm spares,** which already acts like a buffer. Our matched-availability comparison covers this only partly.
- **Short delays need fine data.** The Azure trace has exact timestamps, so we can aggregate per minute, but it's one week long, so we'd train on BurstGPT.
- **Requests per node** sets the absolute numbers. We test a 2× range; the crossing point should move less than the totals.
