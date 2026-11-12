# Idea: Share the servers or forecast smarter?

Author: Steven · Date: 2026-11-05 · Builds on: proposal v2 (row 0); compare with [Reina's idea](reina-efficiency-progress.md) (row 1)

## The question
Two AI services usually get their own server clusters. If they share one pool instead, their busy hours partly cancel out, so fewer servers sit idle. Does sharing servers save more idle energy than switching to a smarter forecaster, and does a smart forecaster still matter once servers are shared?

## Why it's interesting
- **A no-AI alternative to more AI.** Sharing (pooling) costs no forecasting energy at all. If it beats a complex model, the cheapest way to cut waste isn't smarter AI but better organization.
- **The two may substitute for each other.** Pooling smooths demand, which makes it easier to predict, so a complex forecaster may add much less on a shared pool. That would move the complexity threshold in Reina's idea.
- **Real data shows the effect exists.** A quick check on the two Azure 2024 traces (conversation and code), on the days they overlap (12–16 May 2024, 5-minute request counts): the two services peak at different hours (14:00 vs 19:00 UTC), their loads are only moderately correlated (0.48), and the code service swings far more (peak 2.9× its average vs 1.7× for conversation). Sizing one shared pool for the combined peak needs **about 8% less capacity** than sizing two separate pools for their own peaks. That's request counts only, not idle energy, and not yet with forecasts.
- **Reusable.** Any company running several AI services, or several stores sharing a bakery supply, faces the same choice.

## Key variables

| Variable | Role | Where its value comes from |
| --- | --- | --- |
| Pooling: two separate clusters vs one shared pool | We vary it | Our choice |
| Forecaster: naive, gradient boosting, small neural network | We vary it | Our own runs (v2's ladder) |
| Request load of the two services | Fixed | Data we have: Azure LLM Inference Trace 2024, conversation and code (both downloaded and checked; overlap 12–16 May) |
| Availability target (e.g. ≤1% of 5-minute intervals overloaded) | Fixed | Our choice; all set-ups compared at the same availability |
| Requests per node | Fixed | External source: DynamoLLM / ML.ENERGY benchmarks |
| Idle power per node | Fixed | External source: Latif et al. 2024, 1.86 kW per 8×H100 node |
| Idle kWh for each set-up | Result | Computed |
| Forecaster kWh | Result | We measure it |
| Saving from pooling vs saving from a smarter forecaster | Result | Computed |

**Count:** we vary 2 · fixed 4 · from external sources or guesses 2

## What the answer would look like
A 2×3 table (separate vs shared, three forecasters) of net kWh per day at the same availability. One sentence: "Sharing servers saves X% of idle energy, more or less than the best forecaster's Y%, and on a shared pool the complex forecaster adds only Z%."

## Biggest risk
- **Sharing may not be possible.** If the two services run different AI models, a shared server must switch models, which takes time (this links to the start-up-delay idea, row 3). The simple version assumes both run on interchangeable servers. We state that as an assumption.
- **Only two services, one week.** More services would pool better. With two, the effect is a lower bound.
- **Requests per node may differ by service** (code prompts are longer). We'd use one value with a 2× check, or token-based capacity if a benchmark gives it.
- **The 8% check is crude:** peak sizing on request counts, no forecasts, no idle energy. The real result could be bigger or smaller.
