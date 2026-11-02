# Group session agenda

Version 1.0 · 2026-10-29 · for the decision meeting on 2 November. Fill in the answer column as you go; this file is the record.

**Before discussion starts**, put the two external lookups in flight — both have latency the session cannot absorb:

- the Knox et al. library request, if role C has not already filed it
- the FreshRetailNet-50K sample load

**Two rules that make the order hold.** No proposal section is written until items 8 to 10 are answered. An item that cannot be answered honestly is recorded as open rather than filled with an invented value — items 8, 9 and 13 are the ones where a fabricated answer would quietly undermine the whole result.

## Scan items — discuss at the agenda item shown

Role A's desk research raised six questions the group has to settle. The evidence behind each lives in the [data availability register](artifacts/data-availability.md), the project's standing data reference. They are not a separate meeting segment: take each one **at the agenda item in the second column**, then record the answer here. Details for each are at the end of this file.

| # | Decision | Take at item | Decision | Owner |
| --- | --- | --- | --- | --- |
| SC1 | Which scope option: A, B, C, or A + C | 4, after 8 | | |
| SC2 | Whether and how to use the derived national bread-volume band | 8 | | |
| SC3 | How to cite Albert Heijn's food-waste totals, given they don't reconcile | 13, 17 | | |
| SC4 | Which conventional markdown policy C0 uses | 5, 11 | | |
| SC5 | Whether in-store baking is modeled as bake-off of supplied product | 6, 12 | | |
| SC6 | Whether to chase the evidence not yet reached, and who | 22 | | |

## Block A — settleable without the lookups

| # | Objective | Filled in when the team can state | Answer |
| --- | --- | --- | --- |
| 1 | Required deliverables | Proposal format and date, check-in, presentation and writeup, from [the schedule](schedule.md); closes T01 and T23 | |
| 2 | Research question | One sentence naming the workflow, the thing varied, and both outcome families | |
| 3 | Workflow map | Forecast → bake and re-bake → markdown → disposition, with the arrow each configuration changes | |
| 4 | Boundary | Store scope, bread assortment, geography and period, each with a reason rather than convenience — **see SC1**, settle after item 8 | |
| 5 | Baseline | That the non-AI comparator is modeled, since S1 shows Albert Heijn already deploys AI here — **see SC4** | |

## Block B — the decisions the proposal stands on

Items 8 to 10 need the lookups back.

| # | Objective | Filled in when the team can state | Answer |
| --- | --- | --- | --- |
| 6 | Outcome metrics | The profit identity and the emissions identity, written separately, with the no-double-count rules — **see SC5** | |
| 7 | Required input list | Every parameter the model consumes, with definition and unit: the table rows | |
| 8 | **Proxy tolerance (T07)** | Whether a proxy-based representative-store scenario study is accepted, and what it forbids claiming — **see SC2**, then return to item 4 | |
| 9 | **Markdown treatment** | Calibrated response or bounded sensitivity; depends on the Knox verdict, and changes item 11 if it fails | |
| 10 | **Dataset go/no-go** | Go, or the fallback and its trigger condition | |

## Block C — depends on Block B

| # | Objective | Filled in when the team can state | Answer |
| --- | --- | --- | --- |
| 11 | Four configurations | Baseline, forecasting only, markdown only, combined; autonomy and computing intensity separate; why savings are not additive | |
| 12 | Computing boundary | In or out; training, inference and hosting counted separately; not assumed to be an LLM workload | |
| 13 | Role of the WUR 5.2% figure | Calibration anchor or validation target, **not both** — **see SC3** for Albert Heijn's own totals | |
| 14 | Unit convention | How normalized sales reconcile with euros and kilograms per item, or that they cannot | |
| 15 | Success criteria | Including that a trade-off counts and that insufficient evidence counts | |
| 16 | Top uncertainties | The five parameters that move the result, ranked | |

## Wrap — the graded items that are easy to forget

| # | Objective | Filled in when the team can state | Answer |
| --- | --- | --- | --- |
| 17 | Red team | The three strongest attacks on the methodology and the response to each — **SC3's discontinuity is a candidate** | |
| 18 | Creativity needed | Where new thinking is genuinely required; the likely answers are inferring latent demand under stockouts and allocating computing impact to one workflow | |
| 19 | Questions for the instructor | The list to ask in class on 5 November | |
| 20 | Results skeleton | The exact tables and figures of the final paper, axes labelled and cells empty | |
| 21 | Milestones | Dated steps toward 19 November, 3 December and 10 December | |
| 22 | Section ownership | One author per section with a word budget, one integrator, one reviewer each — **see SC6** | |
| 23 | Record it | Decisions logged from D17 onward, plus a contract covering what comes next | |

## After the session

Write the five Block B answers into [decisions.md](decisions.md) before anyone drafts prose. Then follow [the schedule](schedule.md) for the drafting, cross-review and freeze sequence.

## Scan items in detail

Each item states the question, the options, the evidence, and what the answer changes. Options are not ranked; the register does not recommend.

### SC1 — Scope option

**Question.** How much of Albert Heijn's bread operation does the model cover?

| Option | What it is | Requires | Forbids claiming |
| --- | --- | --- | --- |
| A | One representative store, 3–5 bread SKUs | One store-volume assumption | Anything about Albert Heijn as a whole |
| B | A store cluster, full bakery assortment | Store-level data, which was **not found**; pastry shelf lives differ | — not supportable on current evidence |
| C | National, bread only | National Albert Heijn bread volume, **only available as a wide derived band** | A calibrated national result |
| A + C | Model one store in detail; report national scale as a range | Option A's assumption plus SC2 option (c) | A national point estimate |

**Evidence.** About 1,195 Dutch stores (derived, 1,276 NL + BE minus 81 BE). No published Albert Heijn bread volume. No store-level data. Register §3.1–3.2 and rows P29–P31.

**Changes.** Agenda items 4, 11 and 20; parameter rows P29–P31; whether the results section can mention national figures at all. **Depends on item 8**, so settle it second.

### SC2 — The derived national bread-volume band

**Question.** What do we do with the estimate of roughly **220–290 million kg/year** of bread through Albert Heijn?

| Option | Use | Consequence |
| --- | --- | --- |
| (a) Do not use | — | Results stay per-store; no national context |
| (b) Context only | One sentence of scale in the introduction or discussion | Must be labeled as derived and not compared with model output |
| (c) Scaling range | The multiplier for option C or A + C | Each of the three links must be shown and carried as a sensitivity range |

**Evidence.** National ~900 M kg is inferred from a 2020 news figure; supermarket channel share has three inconsistent measures (66%, 85%, and craft <10%); 37–38% is Albert Heijn's **value** share, not its bread volume share. Register §3.2.

**Changes.** What the proposal is allowed to say about scale. Option (c) is only coherent if SC1 is C or A + C.

### SC3 — Albert Heijn's food-waste totals

**Question.** How do we cite Albert Heijn's own waste figures, given 2023 and 2024 do not reconcile?

The discrepancy: absolute waste falls **39%** (55 → 33.6 million kg) while Albert Heijn reports intensity improving only **8%** per € sold. The likely cause is a definition change — 2023 counts 10 million kg of bread sent to animal feed inside the total — but that is a **hypothesis**; no 2024 page defines food waste.

| Option | What we cite | Risk |
| --- | --- | --- |
| (a) 2024 only, with a definition caveat | 33.6 million kg, 2.24 t per €1 M | Silently drops the inconsistency |
| (b) Both years, with the discrepancy explained | 55 and 33.6 million kg | Takes space; makes the uncertainty visible |
| (c) Intensity series only | −35.4% (2023), −40.5% (2024) per € vs 2016 | Avoids absolute totals; still rests on an estimated 2016 baseline |

**Also decide.** Whether to describe the 815,000 kg Bak claim as roughly **2.4%** of 2024's total. That compares bread with all food, and two figures whose definitions may differ.

**Changes.** The background section; the red-team list at item 17; whether item 13 uses Albert Heijn's figures alongside WUR's. Register §3.3.

### SC4 — C0's markdown policy

**Question.** What conventional, non-AI clearance policy does the baseline use?

| Option | Policy | Implication |
| --- | --- | --- |
| (a) *Brood van Gisteren* | Unsold bread sold the next morning until 11:00 at a discount — a policy Albert Heijn **actually ran** | Documented and defensible. But it is **next-day**, so bread must be saleable on day two, which changes P06 shelf life |
| (b) Generic same-day fixed schedule | A fixed evening discount | Invented rather than documented, but structurally comparable with the same-day stepped markdowns of C2 and C3 |
| (c) Both, as two baseline variants | C0a and C0b | More honest about baseline sensitivity; one more scenario to run and explain |

**The trade-off to see.** Option (a) is more defensible, but then C0 → C2 changes markdown **timing** (next day → same day) and **depth** together, so the comparison cannot separate the two.

**Evidence.** Albert Heijn 2023 sustainability report: *Brood van Gisteren* cut bread waste by 1.3 million kg against 2022. Dynamic discounting cut 250,000 kg across categories in 2023, so it predates the 2026 bread rollout. Register §3.4–3.5 and §7.4.

**Changes.** Agenda items 5 and 11; parameter rows P06, P10 and P11.

### SC5 — In-store baking as bake-off

**Question.** Is in-store "baking" modeled as finishing par-baked product supplied by an industrial bakery?

| Option | Model | Consequence |
| --- | --- | --- |
| (a) Bake-off of supplied product | Central production upstream; in-store finishing | P16 becomes purchase price plus bake-off energy and labor; P22 splits central from in-store emissions |
| (b) In-store production | All production in the store | Simpler, but the evidence points against it |
| (c) Both, as a sensitivity | — | Shows how much the answer depends on it |

**The consequential sub-question.** If better forecasting avoids a bake-off but supplier orders don't change, the par-baked bread is still produced. Does our model assume orders adjust? **The answer decides how much of any waste reduction counts as an emissions reduction.**

**Evidence.** The S1 executive quote uses *afbakken*; Albert Heijn sells a separate *afbakbrood* range; Bakkersland has supplied Albert Heijn bread and another source names Goedhart; NBC 2025 says supermarkets switch industrial bakeries readily on price. **Supplier and current process are unconfirmed.** Register §3.6, §4.7 and §7.6.

**Changes.** Agenda items 6 and 12; parameter rows P16, P17, P22; the environmental result's interpretation.

### SC6 — Evidence not yet reached

**Question.** Is any of this worth chasing before the 6 November deadline, and who does it?

| Item | Would settle | Effort |
| --- | --- | --- |
| Ahold Delhaize Annual Report 2025, full | Netherlands-only store count; Albert Heijn franchise split | The performance-review extract was read: it gives Europe and franchise totals only. The full report exceeded the fetch limit — open it locally |
| Albert Heijn's food-waste definition for 2024 | Whether SC3's discrepancy is a definition change | Methodology notes in the annual report or the sustainability report |
| Current bake-off supplier and process | SC5 | Product packaging, or asking Albert Heijn |

The full list of open gaps, with effort, is in register §8.

**Note.** None of these blocks the proposal. The proposal can state each as an open item with its consequence; whether to resolve them is a choice about time before the 6 November freeze.
