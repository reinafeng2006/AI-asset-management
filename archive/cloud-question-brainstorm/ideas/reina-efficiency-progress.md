# Idea: When does a bigger forecaster pay off, and how does better tech change that?

Author: Reina · Date: 2026-11-03 · Builds on: proposal v2 (row 0). Merges the earlier "one number" framing into this idea.

## The question
A smarter forecast cuts waste, but the forecast itself uses energy. When does the next step up in model complexity stop paying for itself, and how does that point move as AI gets more efficient?

**Main measure: headroom** = energy the forecast saves ÷ energy the forecaster uses. It says how many times more energy a forecaster could use before it stops paying off. Break-even is where headroom = 1. Headroom works whether or not a model crosses that line, and it grows as AI gets more efficient. A [quick check](reina-efficiency-progress-check.md) suggests classic models have enormous headroom; the line is crossed only for small clusters with very large forecasters.

## Why it's interesting
- **Reusable.** The result is a chart plus a way to measure, not a one-off answer. A company places any new model on it and reads off the decision, without anyone predicting how fast tech improves.
- **One rule for both cases.** Waste avoided per forecast against energy per forecast puts bread and cloud on the same map. In the cloud case, AI forecasts demand for AI, so the forecaster runs on the kind of servers it is trying to save.
- **Possible surprise (untested).** For bread, better tech cuts only the forecaster's cost; the forecaster is already tiny next to the bread, so the decision barely changes except for very large models. For cloud, a new chip also changes idle power and requests per server, so both sides move.

## How efficiency is defined
**Energy per forecast at a given accuracy.** It sums up three sources of improvement:

| Source | What gets better | Rough size (seen in summaries, not read in full) |
| --- | --- | --- |
| Chips | Computing per watt | ~40%/yr for leading AI chips ([Epoch AI](https://epoch.ai/data-insights/ml-hardware-energy-efficiency)) |
| Models and software | Same accuracy from less computing | Chronos-Bolt up to 250× faster than Chronos of the same size ([model card](https://huggingface.co/autogluon/chronos-bolt-base), maker's claim) |
| Operations | Busier servers, batching | Google: 33× less energy per Gemini prompt in 12 months, mostly models and software ([arXiv 2508.15734](https://arxiv.org/abs/2508.15734), not peer-reviewed) |

A new model is a **new point** on the chart, because accuracy and energy usually change together. The same model on a newer chip **slides left**. For the cloud case, a new chip also updates two inputs v2 already has: requests per server and idle power per server.

## Key variables

| Variable | Role | Where its value comes from |
| --- | --- | --- |
| Model complexity (v2's four-model ladder; optionally Chronos and Chronos-Bolt) | We vary it | Our own runs |
| Scale (forecasts per day, or cluster size) | We vary it | Data we have (Azure trace, Favorita) |
| Hardware (two Colab GPU types) | We vary it | We measure it |
| Buffer | Fixed (or matched availability, as in v2) | Our choice |
| Idle power per node | Fixed per chip | External source: Latif et al. 2024 (1.86 kW, 8×H100) |
| Requests per node | Fixed per chip, with a 2× check | External source: DynamoLLM, ML.ENERGY benchmarks |
| Conversion that puts bread on the same chart | Fixed | External source: bread energy per kg (not found yet), or CO₂ via 1.7 kgCO₂e/kg already in the proposal plus a grid factor |
| Energy per forecast | Result | We measure it |
| Waste avoided per forecast | Result | Computed |
| Headroom of each model (break-even where it equals 1) | Result | Computed |

**Count:** we vary 3 · fixed 4 · from external sources or guesses 3

## What the answer would look like
One chart: energy per forecast across the bottom, waste avoided per forecast up the side, a break-even line (headroom = 1) and lines for 10× and 100× headroom. Each model in each case is a point; arrows show the same model on a newer chip. Optional real-world check: Chronos → Chronos-Bolt (late 2024) as a real "new tech arrived" event.

## Biggest risk
- Energy measured on our hardware won't match a company's; the ranking of models should hold better than the absolute numbers.
- Rebound: cheaper forecasting invites forecasting more often, so the total can rise while energy per forecast falls. We show the total alongside, without modelling it.
- Chronos and Chronos-Bolt add one or two models to the ladder; that is extra work and needs team agreement.
- The decision may not move for most models, in either case. Headroom turns that into a result; including at least one large model (Chronos-Bolt or an LLM) lets the study reach the corner where it can flip.
- A GPU kept on just for forecasting has its own idle waste, which can exceed the saving for a small cluster (see the quick check).
