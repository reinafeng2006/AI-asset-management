# Roles and who decides what

Version 1.0 · 2026-10-29 · recorded as D16.

Three roles by function. Assign them by fit; this is not a seniority order, and the integrator is whoever is willing to assemble the document. Step-by-step instructions are in [prep/](prep/).

## The split

| Role | Objective | Deliverables | Done when | Instructions |
| --- | --- | --- | --- | --- |
| **A · Framework and integration** | Define what the study can answer, so that every quantity the others go looking for has a stated purpose | Workflow diagram; parameter-table skeleton; scope options; baseline statement; red-team assessment; sections on idea, motivation, question, approach, success criteria and results skeleton; the integrated document | A teammate can read the framework and name every input the model consumes without asking a follow-up question | [prep/role-a.md](prep/role-a.md) |
| **B · Data and method** | Decide, with inspected evidence, whether available data supports the forecasting and inventory analysis, and name the fallback if it does not | Go/no-go memo; field audit numbers; normalization statement; one baseline error figure; fallback trigger; compute cost and energy method; sections on data acquisition, method, implementation and technical risks | The memo states go or no-go, cites the fields personally inspected, and reports one baseline error number | [prep/role-b.md](prep/role-b.md) |
| **C · Outcomes and accounting** | Make model outputs translate into defensible money and emissions, and rank which uncertainties actually move the result | Both accounting identities; verified WUR figures; one emission factor with its boundary; SKU prices; margin range; markdown-response verdict; classified parameter rows; ranked uncertainties; sections on outcome metrics, inputs and boundaries | Every row carries a source or an explicitly labelled assumption, and the markdown verdict is a yes or a no rather than "needs more work" | [prep/role-c.md](prep/role-c.md) |

## The shared interface

One table. Role A adds the rows; roles B and C fill the cells.

| parameter | definition and unit | source | company data / proxy / assumption | limitation | owner |
| --- | --- | --- | --- | --- | --- |

A states what the model needs and why. B and C establish whether each quantity can be obtained or estimated credibly. **Nobody fixes a value alone**; disagreements go to the group session rather than into the draft.

## Overlaps and deciders

Six genuine overlaps. Each has one decider, not a shared opinion.

| Contested item | A contributes | B contributes | C contributes | Decider |
| --- | --- | --- | --- | --- |
| Markdown response | What the design needs it for; rewrites the configurations if it fails | Whether price, sales and inventory fields coexist in the data | Whether a response is identifiable from confounded observational data | **C** owns the verdict; **A** owns the design consequence. B supplies a field-level fact only |
| Forecast accuracy mapped to scenarios | Maps methods to AI-use scenarios | Measures error per method on proxy data, chronological evaluation | Converts error into profit and waste effects | **B** produces the numbers, **A** maps them to scenarios. No assumed percentage accuracy gain |
| Computing cost and energy | Decides whether computing is inside the boundary | Estimates magnitude; separates training, inference and hosting | Books cost in the profit identity and energy in the emissions identity | **A** sets the boundary, **B** sizes it, **C** records it once in each identity |
| Scope: store, assortment, geography | Proposes and justifies | Reports what the data can support | Reports whether cost and emission factors exist at that scale | **A** decides, but only after both constraints are stated |
| Units and scale | — | Normalized, scale-free sales | Per-item euros and kilograms | **C** sets the unit convention; **B** either converts or declares it unconvertible |
| The WUR 5.2% bread loss rate | Arbitrates which purpose it serves | May use it to anchor synthetic demand | Uses it as a loss benchmark | **A** decides: calibration anchor **or** validation target, never both. Using it twice would make any modeled waste reduction circular |

Writing overlaps resolve the same way: one author per section, one named reviewer. "What data we need and how we will get it" is written once, by B, against A's rows. Success criteria are A's framing with C's thresholds. Risks split cleanly, with B taking technical risks and A taking methodological ones.

## Who decides what, in one view

**Individually owned** — these two verdicts should arrive at the session already settled:

- B: the dataset go/no-go.
- C: whether markdown response is identifiable.

**Group decisions** — do not pre-decide these alone; bring options:

- Proxy tolerance (T07): is a proxy-based representative-store scenario study accepted, and what does that forbid claiming?
- Scope: store scale, assortment breadth, geography, period.
- Baseline: what the modeled non-AI comparator consists of.
- Markdown treatment: calibrated response or bounded sensitivity.

## Do not do before the session

- **Do not write proposal prose.** The configurations can still change, which would invalidate all three members' sections at once.
- **Do not fill a parameter value you cannot source.** An honest "assumption" is worth more than a plausible number; the [verification report](../reviews/bakery-feasibility.md) already records which quantities cannot be established.
- **Do not download the 820 MB fallback archive** unless the trigger condition has actually fired.
- **Do not add the two reported waste figures together**, or divide either by a store count to get a per-store effect. The audit found no baseline, denominator or causal identification behind them.
