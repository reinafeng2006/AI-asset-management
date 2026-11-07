# Project brief

v0.8 · 2026-11-02 · replaces v0.7. Team **THE CHILI** — Reina Feng, Steven Zhang, David Lee. Course: Sustainability and Computing (Chien, Autumn 2026).

## Question

> How much does forecast accuracy actually reduce bread waste and stockouts, and is the computing cost of more sophisticated forecasting small compared with the waste it avoids?

Setting: Albert Heijn's AI bakery app *Bak*, in all stores since summer 2025. AH claims 815,000 kg less bread waste in H2 2025, with no baseline, store data or system cost. Method and data are in the [proposal](artifacts/proposal/proposal.md) §2–3; inputs are in [artifacts/inputs/](artifacts/inputs/).

## Scope

| In | Out (discussed in words only, or not at all) |
| --- | --- |
| Four forecasting methods, simple to complex, trained on public sales data (Favorita bakery; FreshRetailNet for the stockout check) | Markdowns — not modeled, because price response can't be identified (accounting inputs §8) |
| A bake rule (forecast + safety buffer) giving waste and stockouts | AH's cost of buying or running AI; staffing |
| Computing energy, metered while the models run | National totals for AH — results are relative; AH prices only as an illustration |
| Bread vs computing compared on **carbon and water**, side by side, not netted | Land use, runoff, e-waste — described, not scored |

## What we can and cannot claim

- **Can:** how much waste a given accuracy gain avoids on real sales data, at equal availability, and whether the computing cost matters.
- **Cannot:** what Albert Heijn actually saved or spent. Our demand data is not AH's.
- Waste avoided counts as production emissions avoided **only if supplier orders fall**; we report both cases.
- The bake rule ignores re-baking and markdowns, so waste is an upper bound.
- The WUR 5.2% bread loss rate is a plausibility check, not a calibration target.

## Evidence rules

Company claims are not established effects. Sources seen only as summaries are orientation only until read in full. Derived numbers are order-of-magnitude only. Every number carries a class (company / proxy / derived / assumption / measured) in [the inputs](artifacts/inputs/).

## Status

Step 1 (the question) is decided by the team; the proposal is its deliverable. Stages, dates and approvals: [schedule.md](schedule.md). Decisions: [decisions.md](../../project/decisions.md). Earlier versions of this brief are in Git history.
