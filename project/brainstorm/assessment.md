# Assessing the ideas

One row per idea. The author adds the row; someone else fills in the scores.

## Scores

| Score | Doability: parameters | Doability: guesses | Value |
| --- | --- | --- | --- |
| **3** | We vary ≤ 3 things, ≤ 6 variables in total | ≤ 2 values from external sources or guesses | Surprising, and reusable beyond our two cases |
| **2** | We vary 4–5, or 7–10 in total | 3–4 | One clear new insight |
| **1** | More than that | 5 or more | Mostly confirms what people expect |

The counts come from the "Count" line in each idea file. Total = varied + fixed; results don't count.

## Ideas

| # | Idea | Author | Vary / total | Guesses | Parameters | Guesses score | Value | Holds up if the forecaster's energy is tiny? | Main weakness | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | Current v2: forecast accuracy → idle servers, kWh vs kWh ([proposal v2](../../archive/bread-albert-heijn/artifacts/proposal/proposal-v2.md)) | Steven | 3 / 6 | 2 | 3 | 3 | 2 | No: break-even may never be reached | "AI always wins" risk | Baseline to compare against. Counts read from the proposal by Reina |
| 1 | [When does a bigger forecaster pay off, and how does better tech change that?](ideas/reina-efficiency-progress.md) | Reina | 3 / 7 | 3 | 2 | 2 | 3 | Partly: headroom is still a result, but the decision flips only for small clusters with very large models | Most models just get "huge headroom" | Scores provisional (by the author's side); David or Steven to confirm |
| 2 | [When is a more complex solar forecaster worth its computing cost?](ideas/david-edp-solar-forecasting.md) | David | 3 / 10 | 8 | 2 | 1 | 2 | No: same trap, in money terms | Most guesses; new company case; data not checked | Alternative EDP company case; public portal inspected, raw files not checked; financial and environmental break-even scenarios, not actual company savings |
| 3 | [Smarter forecasting or faster start-up?](ideas/steven-startup-delay.md) | Steven | 2 / 6 | 3 | 3 | 2 | 3 | Yes: compares against reacting | Leaves out start-up energy; delay range not read yet | Start-up delay is the reason forecasting is needed; finds the delay where a smart forecaster beats reacting to current load |
| 4 | [Is the most accurate forecast the least wasteful one?](ideas/steven-accurate-vs-cost-aware.md) | Steven | 3 / 6 | 2 | 3 | 3 | 3 | Yes: compares idle energy | Gain over a well-tuned fixed margin may be small | Cost-aware (quantile) training vs bigger models; costs no extra computing |
| 5 | [Share the servers or forecast smarter?](ideas/steven-pool-or-predict.md) | Steven | 2 / 6 | 2 | 3 | 3 | 2 | Yes: compares idle energy | Pooling benefit is well known; assumes services can share servers | Pooling two Azure services vs a smarter forecaster; quick check on real traces: ~8% less peak capacity when shared |

"Value" is surprising and reusable beyond our cases (3), one clear new insight (2), or confirms the obvious (1). All scores by Reina; row 1 is her own idea, so its scores are provisional until David or Steven confirms them.

**Cross-cutting point.** Ideas 0, 1 and 2 depend on the forecaster's own energy being large enough to matter; a [rough check](ideas/reina-efficiency-progress-check.md) suggests it usually is not. Ideas 3, 4 and 5 compare idle-energy savings between options, so they give a result either way.

## Research questions

| # | Question |
| --- | --- |
| 0 | In bakery bread and in cloud AI serving, how does forecast accuracy translate into waste (unsold bread; idle server energy), and above what model complexity does the forecaster's own energy outweigh the waste it avoids? |
| 1 | For a demand forecaster in cloud AI serving (and bread), how many times more energy could each model use before it stops saving more than it costs, and how does that headroom change as AI hardware and models become more efficient? |
| 2 | Using EDP's public solar data, how much must a more complex forecaster reduce scheduling error to pay for its extra computing cost and emissions, as a function of what each MWh of error costs? |
| 3 | In cloud AI serving, how long must server start-up take before forecasting demand saves more idle energy than simply reacting to current load, and how does that delay threshold differ across model complexity? |
| 4 | At the same availability, does a forecaster trained for the real cost of guessing too high vs too low (a quantile forecast) waste less idle energy than a more accurate or larger model? |
| 5 | At the same availability, does sharing one server pool between two AI services save more idle energy than a smarter forecaster, and does forecasting still matter once servers are shared? |

## How the ideas connect

All the cloud ideas sit on one equation: **net saving = idle energy avoided − forecaster energy**. Each idea turns a different knob.

| Knob | Ideas | Note |
| --- | --- | --- |
| How complex the model is | 0, 1, 2 | Headroom (1) is the yardstick for this knob |
| How efficient the forecaster is over time | 1 | Only shifts the forecaster-energy term |
| What the model is trained to minimise | 4 | David's per-MWh error cost (2) assumes over- and under-forecasting cost the same; idea 4 challenges exactly that |
| Start-up delay, i.e. how far ahead we must forecast | 3 | Longer delay → bigger errors → complexity worth more, so it moves the headroom in 1 |
| Demand smoothing: cluster size and pooling | 1 (scale), 5 | Same mechanism: bigger or shared pools smooth demand, leaving less for forecasting to fix |
| Domain | 0 (bread + cloud), 2 (solar) | Bread fits knobs 4 and 3 (bake-off time works like start-up delay); pooling fits less well |

Ideas 0, 1, 3, 4 and 5 rest on the **same two external numbers** (requests per node, idle power per node), so combining cloud ideas adds knobs but almost no new guesses. Idea 2 shares none.

## Combinations

Two or more ideas joined into one study. Count the variables again: combining adds parameters.

| | Ideas | Question | Vary / total | Guesses | Assessment | Worth it? |
| --- | --- | --- | --- | --- | --- | --- |
| A | 1 + 4 | Is a bigger forecaster or a smarter training goal worth more? | 3 / 7 | 2 | Small; holds up either way | |
| B | 0 + 1 + 4 + 5 | Which cuts more idle energy: a bigger model, a cost-aware goal, or shared servers? Do they add up? How much headroom does each forecaster have? Cloud only; bread dropped. See [combination-b.md](combination-b.md) | 3 / 8, plus 2 reporting axes | 2 | Most valuable: a ranked, reusable answer; no new guesses | |
| C | 3 + 1 | How does start-up delay change a bigger forecaster's headroom? | 3 / 7 | 3 | Neat link; delay range not sourced yet | |
| D | B + 3 | B across slow and fast start-up | 4 / 9, plus 2 reporting axes | 3 | Too many parameters for the time left; keep 3 as one sentence on why we forecast | |
| E | anything + 2 | Add solar as a third case | +6 or more | +6 | Too costly now; future work | |
