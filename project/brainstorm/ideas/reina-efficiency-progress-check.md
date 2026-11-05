# Quick check: is the forecaster's energy ever close to the waste it saves?

Author: Reina · Date: 2026-11-03 · For: [reina-efficiency-progress.md](reina-efficiency-progress.md)

**Rough estimate, not measured.** Every input below is an assumption or a number seen only in a summary. The point is the order of magnitude, not the exact values.

## Inputs

| Input | Value used | Where it comes from |
| --- | --- | --- |
| Idle power, 8×H100 node | 1.86 kW | Latif et al. 2024 (as cited in proposal v2) |
| Cluster size (average nodes on) | 1, 10, 100, 1,000 | Scenarios |
| Nodes saved by a better forecast | 5% of the cluster for the whole ladder; 1% for the last step up | Assumption |
| Forecasts per day | 288 (every 5 minutes) | Assumption |
| Naive / smoothing | ~1 ms on a 50 W CPU | Assumption |
| Gradient boosting | same, plus a 1-minute daily retrain on CPU | Assumption |
| Small neural net | 10-minute daily retrain on a 300 W GPU | Assumption |
| Chronos-Bolt (pre-trained, no training) | 1 s per forecast on a 300 W GPU (likely high) | Assumption |
| LLM per forecast | 0.24 Wh, the median Gemini prompt | Google 2025, [arXiv 2508.15734](https://arxiv.org/abs/2508.15734), seen in summary |
| Reasoning LLM per forecast | 10× the above | Assumption |

## Headroom

**Headroom = energy saved by the forecast ÷ energy the forecaster uses.** Above 1 it pays off; it also says how many times more energy the forecaster could use before it stops paying.

Energy saved per day: 1 node → 2.2 kWh (whole ladder) or 0.45 kWh (last step). It scales with cluster size.

| Forecaster | kWh/day | Headroom, 1 node, last step | 10 nodes, last step | 100 nodes, last step |
| --- | --- | --- | --- | --- |
| Naive / smoothing | 0.000004 | ~100,000× | ~1,000,000× | ~10,000,000× |
| Gradient boosting | 0.0008 | ~500× | ~5,000× | ~50,000× |
| Small neural net | 0.05 | ~9× | ~90× | ~900× |
| Chronos-Bolt | 0.02 | ~20× | ~200× | ~2,000× |
| LLM per forecast | 0.07 | ~6× | ~65× | ~650× |
| Reasoning LLM per forecast | 0.7 | **~0.6× — does not pay** | ~6× | ~65× |

## What it says

1. **For classic models the gap is huge.** Hundreds to millions of times, so "it always pays off" is true there. Headroom, not break-even, is the honest result for that part of the ladder.
2. **The line is crossed only in a corner:** a small cluster, a very large forecaster, and the last step up the ladder. That corner is exactly where today's trend of using ever-larger AI is heading, so it is the interesting part.
3. **Efficiency progress moves the corner.** Each doubling of efficiency halves the forecaster's kWh and doubles its headroom, so a forecaster that does not pay today may pay in a year or two.
4. **A twist worth checking: the forecaster's own idle hardware.** If a GPU is kept on just for forecasting, its idle share (about 1.86 kW ÷ 8 ≈ 0.23 kW, or ~5.6 kWh/day) is larger than the saving for a 1-node cluster. The forecaster can create the same idle waste it is meant to remove.
5. **Bread** (from the 2 Nov estimate): the forecaster is far below the bread footprint except for an LLM per forecast, so the same pattern holds.

## Decision for the idea
Report **headroom as the main measure**, with break-even as the line where headroom = 1. Extend the ladder to at least one large model (Chronos-Bolt or an LLM) so the result reaches the corner where the decision can flip.

## What would change this
- Saving fewer than 1% of nodes per step lowers headroom proportionally.
- Forecasting every minute instead of every 5 minutes raises the forecaster's energy 5×.
- Real Chronos-Bolt inference is probably far below 1 s, which would raise its headroom.
