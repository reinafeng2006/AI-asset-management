# Idea: Is the most accurate forecast the least wasteful one?

Author: Steven · Date: 2026-11-05 · Builds on: proposal v2 (row 0)

## In plain words (read this first)

**The basic problem.** A cloud company has to decide how many servers to switch on for the next few minutes, before the requests arrive. The forecast can be wrong in two directions:

- **Too high:** extra servers sit idle and waste electricity. Annoying, but cheap.
- **Too low:** not enough servers, so users get slow answers or errors. Much worse.

The two mistakes don't cost the same.

**What normal models do.** Standard forecasting models are trained to be *accurate*: guessing 100 too high is penalized the same as 100 too low. They don't know one mistake is worse. Companies fix that with a **fixed safety margin**: "always add 20% extra servers", the same at 3 am as at the busiest hour.

**The alternative: a "cost-aware" model.** Train the model to aim for "enough servers 99% of the time" instead of the exact number (technically, a **quantile forecast**). It then **adjusts its own margin**:

- **Calm, predictable demand** (e.g. the middle of the night): small cushion, so fewer idle servers.
- **Jumpy demand** (e.g. around the evening peak): big cushion, so fewer overloads.

A fixed 20% is too big when things are calm and maybe too small when they're jumpy. A margin that moves with the situation could waste less at the same reliability.

**What we'd compare,** all at the same reliability (e.g. overloaded in at most 1% of intervals):

1. An accurate model + a fixed margin (the usual approach).
2. A cost-aware model with a moving margin.
3. A bigger, more complex accurate model + a fixed margin.

**The interesting possible result:** option 2 beats option 3. A simple model trained for the right goal could waste less than a bigger model trained to be accurate, and option 2 uses **no extra computing**. The cheapest way to cut waste would then be changing the AI's goal, not making it bigger.

**Why it matters for our project.** Our project assumes "more accurate = less waste". This idea tests that assumption directly.

**What could go wrong.** If demand is fairly regular, a well-chosen fixed margin may already be almost as good, so the difference could be small. That's still an answer ("the simple approach is enough"), just a less exciting one.

**Few assumptions.** We change only three things (training goal, model size, reliability target) and borrow only two published numbers (requests one server can handle, power an idle server uses).

## The question
Forecasting models are normally trained to be accurate, so guessing too high and too low count the same. In the cloud they don't cost the same: too high leaves servers idle, too low overloads them. Does a model trained for that real trade-off waste less energy than a more accurate one, and does it beat simply making the model bigger?

## Why it's interesting
- **It challenges the assumption behind the whole project** (and Albert Heijn's claim): that better accuracy means less waste. The real question becomes "better at what?"
- **A cheap fix vs an expensive one.** Changing what a model is trained to minimize costs no extra computing. Making the model bigger does. If the cheap fix wins, it changes the complexity-threshold question in [Reina's idea](reina-efficiency-progress.md).
- **The real test is a moving buffer.** A normal forecast plus a fixed safety margin is the usual approach. A cost-aware model (quantile forecast) effectively uses a margin that grows when demand is unpredictable (peaks, bursts) and shrinks when it's calm. We test whether that is worth anything compared with a well-tuned fixed margin.
- **Reusable for bread.** The same switch (objective: accurate vs cost-aware) applies to the bread case without new parameters.

## Key variables

| Variable | Role | Where its value comes from |
| --- | --- | --- |
| Training objective: accurate (symmetric error) + tuned fixed buffer vs cost-aware (quantile forecast) | We vary it | Our own runs |
| Model complexity: gradient boosting vs small neural network | We vary it | Our own runs |
| Availability target (e.g. 95%, 99%, 99.9% of minutes not overloaded) | We vary it | Our choice; this sets the quantile |
| Request load | Fixed | Data we have: Azure LLM Inference Trace 2024 (BurstGPT for training) |
| Requests per node | Fixed | External source: DynamoLLM / ML.ENERGY benchmarks |
| Idle power per node | Fixed | External source: Latif et al. 2024, 1.86 kW per 8×H100 node |
| Accuracy (WAPE) | Result | Computed |
| Idle kWh and overloaded minutes | Result | Computed |
| Forecaster kWh | Result | We measure it |

**Count:** we vary 3 · fixed 3 · from external sources or guesses 2

## What the answer would look like
A two-way ranking: models sorted by accuracy vs by idle kWh at the same availability. If the rankings disagree, that's the finding. One sentence: "At a 99% availability target, a cost-aware gradient-boosting model wastes X% less idle energy than an accurate neural network, while using Y× less computing."

## Biggest risk
- **The difference may be small.** A well-tuned fixed buffer may get most of the benefit, especially if the load is regular. That's still a result ("accuracy plus a buffer is enough") but a less exciting one.
- **Quantile models are less familiar.** Gradient boosting supports quantile loss directly; the neural network needs a custom loss. That's a little extra work.
- **The availability target is our choice.** Different targets change the numbers, so we show the trend across three rather than one answer.
