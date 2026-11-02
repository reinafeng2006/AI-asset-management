# Group session agenda

Version 2.0 · 2026-11-02 · decision meeting before the 6 November proposal. **This file is the record**: fill in the Answer column as you go.

Part 1 is what we already know — read it, don't re-decide it. Part 2 is what we decide, **in order**: each decision depends only on decisions above it.

---

# Part 1 — Context we already have

## 1.1 What the course requires

From the course guidelines, recorded as D15. Full detail in [proposal-requirements.md](proposal-requirements.md) and [schedule.md](schedule.md).

| Deliverable | Date | Form |
| --- | --- | --- |
| **Proposal** | **6 November** (freeze 5 November) | 2 pages: idea, background, why possible; data needed and how obtained; analysis; where creativity is needed; success criteria; dated milestones; results skeleton |
| Check-in presentation | 19 November | In class |
| Final presentation | 3 December | 15 minutes, all members speak |
| Writeup | 10 December | ACM template, ~10–15 pages |

The guidelines also ask what a red team would say about our methodology.

## 1.2 Already decided — do not reopen

| Decided | Record |
| --- | --- |
| Company: **Albert Heijn** | D13 |
| One workflow: **bakery demand forecasting, within-day baking, and markdowns** | D14, T02 |
| Financial and environmental effects are assessed **separately** first; no equilibrium is assumed | D02 |
| Compare **several levels** of AI use, not AI vs no AI | D03 |
| Autonomy and computing intensity are tentative, **separate** dimensions of AI use | D08, D09 |
| Preparation work is authorized; **model building is not** | D18 |

## 1.3 What the evidence shows

Full detail, sources and access levels: [data availability register](artifacts/data-availability.md).

- **The workflow is real and dated.** Bak (AI forecasting and within-day baking) went to all stores in summer 2025; AI markdowns for bread — automatic, stepped, up to 70% — began 4 May 2026. Dynamic discounting in other categories dates back to a 2019 pilot. → register §3.5
- **A conventional markdown policy is documented.** *Brood van Gisteren*: leftover bread sold next morning until 11:00 at a discount. → §3.4–3.5
- **Store baking is probably bake-off** of par-baked product from industrial bakeries, not production from scratch. Unconfirmed. → §3.6
- **No Albert Heijn store-level demand data exists publicly.** Proxy datasets exist (Chinese fresh grocery, hourly, normalized; Austrian perishables, anonymized), but none gives Dutch bread demand at absolute scale. → §5
- **National scale is only a derived band**: roughly 220–290 M kg of bread a year through Albert Heijn, from three uncertain links. → §3.2
- **Albert Heijn's own waste totals don't reconcile**: 55 M kg (2023) vs 33.6 M kg (2024), while intensity improved only 8%. Likely a definition change around animal feed. → §3.3
- **Price response to markdowns is not identified** by anything we have. The one directly relevant study (Knox et al. 2026) has not yet been read. → §4.2, §6
- **The company's waste claims are claims.** 815,000 kg (Bak, H2 2025) has no stated baseline; >2 M kg/year is a projection. → [framework §4](artifacts/proposal/framework-v0.1.md)

Eight constraints these facts put on any method are listed in register §7.

## 1.4 What preparation produced

Have these open:

| Document | From | Status |
| --- | --- | --- |
| [Framework v0.1](artifacts/proposal/framework-v0.1.md): workflow, four configurations, parameter table P01–P32, S1 claims table | Role A | Done |
| [Data availability register](artifacts/data-availability.md) | Role A | Done |
| `artifacts/proposal/data-go-no-go.md`: dataset verdict | Role B | **Check before starting** |
| `artifacts/proposal/accounting-inputs.md`: identities, factors, markdown verdict | Role C | **Check before starting** |

If B's or C's verdict is missing, decisions #3 and #4 record **"not established"** — that is a real answer, and the meeting continues.

## 1.5 Ground rules

- Options in this agenda are **not ranked**. Nothing here is a recommendation.
- **"Open" is a valid answer.** An item that can't be answered honestly stays open rather than getting an invented value — especially #5, #12 and #16.
- **#3 and #4 are owned by roles B and C.** The group records them and may question the evidence; it doesn't overrule them by vote.
- **No proposal section is drafted until #1–#14 are answered.**

---

# Part 2 — Decisions, in order

## Stage 1 · Frame

| # | Decision | On the table | Needs | Answer |
| --- | --- | --- | --- | --- |
| 1 | **Research question** | One sentence naming the workflow, what varies, and both outcome families. Start from the focus statement in [proposal-requirements.md](proposal-requirements.md) | — | |
| 2 | **Workflow map** | Confirm or change [framework §1](artifacts/proposal/framework-v0.1.md). Includes whether demand is exogenous — the configurations change the response to demand, not demand itself | #1 | |

## Stage 2 · Hear the two individual verdicts

| # | Decision | On the table | Needs | Answer |
| --- | --- | --- | --- | --- |
| 3 | **Dataset go/no-go** | Role B's verdict on the candidate dataset, the fields inspected, one baseline error figure, and the fallback trigger | B's memo | |
| 4 | **Is markdown price response identifiable?** | Role C's yes / no / not established in time | C's inputs; Knox et al. if obtained | |

## Stage 3 · How much proxy evidence, and what scope

| # | Decision | On the table | Needs | Answer |
| --- | --- | --- | --- | --- |
| 5 | **Proxy tolerance** (T07) | Accept a proxy-based scenario study for a representative store, or not — and what that forbids us to claim | #3, #4 | |
| 6 | **Use of the derived national band** | Not used / context only / scaling range. [Details](#6--use-of-the-derived-national-band) | #5 | |
| 7 | **Scope** | A one store · B store cluster · C national · A + C. [Details](#7--scope) | #5, #6 | |

## Stage 4 · Model structure

| # | Decision | On the table | Needs | Answer |
| --- | --- | --- | --- | --- |
| 8 | **Bake-off or in-store production** | Bake-off of supplied product / in-store production / both as sensitivity — and whether supplier orders adjust. [Details](#8--bake-off-or-in-store-production) | #2 | |
| 9 | **Definition of waste** | Whether surplus sent to animal feed counts as waste. WUR excludes it; Albert Heijn's 2023 total apparently includes it. Applies to model output and every comparison | — | |
| 10 | **Outcome metrics** | Profit identity and emissions identity, written separately, with the no-double-count rules; food losses reported separately from emissions | #8, #9 | |
| 11 | **Baseline (C0)** | Modeled non-AI comparator — and which markdown policy it uses. [Details](#11--baseline-markdown-policy) | #2, #8 | |
| 12 | **Markdown treatment** | Calibrated price response, or bounded sensitivity over an assumed response | #4, #5 | |
| 13 | **Configurations** | Confirm or change C0–C3 in [framework §2](artifacts/proposal/framework-v0.1.md); autonomy and compute kept separate; savings not additive | #11, #12 | |
| 14 | **Computing boundary** | In or out; if in, training, inference and hosting counted separately; not assumed to be an LLM workload | #10 | |

**Gate: #1–#14 recorded → drafting may start.**

## Stage 5 · Inputs and how we use evidence

| # | Decision | On the table | Needs | Answer |
| --- | --- | --- | --- | --- |
| 15 | **Unit convention** | How normalized proxy sales reconcile with euros and kilograms per item, or that they can't | #3 | |
| 16 | **Role of the WUR 5.2% bread loss rate** | Calibration anchor **or** validation target — not both | #5, #9 | |
| 17 | **How to cite Albert Heijn's waste totals** | 2024 only with caveat / both years with the discrepancy explained / intensity series only. [Details](#17--citing-albert-heijns-waste-totals) | #9 | |
| 18 | **Parameter table** | Confirm P01–P32; add P33–P34 if #8 is bake-off; every row classified company / proxy / derived / assumption | #8–#16 | |

## Stage 6 · Standards

| # | Decision | On the table | Needs | Answer |
| --- | --- | --- | --- | --- |
| 19 | **Success criteria** | What counts as a meaningful result — including that a clear trade-off counts, and "insufficient evidence for a robust conclusion" counts | #5, #13 | |
| 20 | **Top five uncertainties** | The parameters that most move the result, ranked; these define the sensitivity analysis | #18 | |

## Stage 7 · Graded proposal elements

| # | Decision | On the table | Needs | Answer |
| --- | --- | --- | --- | --- |
| 21 | **Red team** | Three strongest attacks and our response to each. Candidates: proxy inputs for company values; a constructed baseline; unidentified price response; Albert Heijn's unreconciled waste totals | #5–#17 | |
| 22 | **Where creativity is needed** | Likely: recovering latent demand under stockouts; attributing computing impact to one workflow | #13, #14 | |
| 23 | **Results skeleton** | The exact tables and figures of the final paper, axes labelled, cells empty | #7, #10, #13 | |

## Stage 8 · Execution

| # | Decision | On the table | Needs | Answer |
| --- | --- | --- | --- | --- |
| 24 | **Section ownership** | One author per section with a word budget, one integrator, one reviewer per section. Budget in [proposal-requirements.md](proposal-requirements.md) | — | |
| 25 | **Evidence to chase before 6 November** | Which open gaps are worth the time, and who. [Details](#25--evidence-to-chase) | #24 | |
| 26 | **Milestones** | Dated steps toward 19 November, 3 December and 10 December | #13, #23 | |
| 27 | **Questions for the instructor** | Everything still open after this meeting, to ask in class on 5 November | all | |
| 28 | **Record** | Write the answers into [decisions.md](decisions.md) from **D21** onward, plus a stage contract for what comes next | all | |

---

# Details for the decisions with several options

Options are not ranked; the register does not recommend.

### #6 — Use of the derived national band

**Question.** What do we do with the estimate of roughly **220–290 M kg/year** of bread through Albert Heijn?

| Option | Use | Consequence |
| --- | --- | --- |
| (a) Do not use | — | Results stay per-store; no national context |
| (b) Context only | One sentence of scale in the introduction or discussion | Labelled as derived; never compared with model output |
| (c) Scaling range | The multiplier for scope C or A + C | All three links shown and carried as a sensitivity range |

**Evidence.** National ~900 M kg inferred from a 2020 news figure; supermarket channel share has three inconsistent measures (66%, 85%, craft <10%); 37–38% is Albert Heijn's **value** share, not its bread volume share. Register §3.2.

**Changes.** What the proposal may say about scale. Option (c) only makes sense if #7 is C or A + C.

### #7 — Scope

**Question.** How much of Albert Heijn's bread operation does the model cover?

| Option | What it is | Requires | Forbids claiming |
| --- | --- | --- | --- |
| A | One representative store, 3–5 bread SKUs | One store-volume assumption | Anything about Albert Heijn as a whole |
| B | A store cluster, full bakery assortment | Store-level data — **not found**; pastry shelf lives differ | Not supportable on current evidence |
| C | National, bread only | National bread volume — **only a wide derived band** | A calibrated national result |
| A + C | One store in detail; national scale reported as a range | A's assumption plus #6 option (c) | A national point estimate |

**Evidence.** ~1,195 Dutch stores (derived: 1,276 NL + BE minus 81 BE). No published Albert Heijn bread volume; no store-level data. Register §3.1–3.2, rows P29–P31.

**Changes.** #23 results skeleton; rows P29–P31; whether the results may mention national figures at all.

### #8 — Bake-off or in-store production

**Question.** Is in-store "baking" modeled as finishing par-baked product supplied by an industrial bakery?

| Option | Model | Consequence |
| --- | --- | --- |
| (a) Bake-off of supplied product | Central production upstream; in-store finishing | P16 becomes purchase price plus bake-off energy and labor; P22 splits central from in-store emissions; add P33–P34 |
| (b) In-store production | All production in the store | Simpler, but the evidence points against it |
| (c) Both, as a sensitivity | — | Shows how much the answer depends on it |

**The sub-question that matters most.** If better forecasting avoids a bake-off but supplier orders don't change, the par-baked bread is still produced. Do we assume orders adjust? **This decides how much of any waste reduction counts as an emissions reduction.**

**Evidence.** The S1 executive quote uses *afbakken*; Albert Heijn sells an *afbakbrood* range; industrial bakeries supply supermarkets and are switched on price (NBC 2025); supplier sources are low quality and dated. **Unconfirmed.** Register §3.6, §4.7, §7.6.

**Changes.** #10, #14, #18; rows P16, P17, P22; how the environmental result can be interpreted.

### #11 — Baseline markdown policy

**Question.** Which conventional, non-AI clearance policy does C0 use?

| Option | Policy | Implication |
| --- | --- | --- |
| (a) *Brood van Gisteren* | Leftover bread sold next morning until 11:00 at a discount — a policy Albert Heijn **actually ran** | Documented and defensible. But it is **next-day**, so bread must be saleable on day two, which changes P06 |
| (b) Generic same-day fixed schedule | A fixed evening discount | Invented, but structurally comparable with the same-day stepped markdowns of C2 and C3 |
| (c) Both, as baseline variants | C0a and C0b | Honest about baseline sensitivity; one more scenario |

**The trade-off.** With (a), moving from C0 to C2 changes markdown **timing** (next day → same day) and **depth** together, so the comparison can't separate the two.

**Evidence.** *Brood van Gisteren* cut bread waste by 1.3 M kg against 2022 (AH 2023 report). Dynamic discounting predates the 2026 bread rollout. Register §3.4–3.5, §7.4.

**Changes.** #13; rows P06, P10, P11.

### #17 — Citing Albert Heijn's waste totals

**Question.** How do we cite Albert Heijn's own waste figures, given 2023 and 2024 don't reconcile?

Absolute waste falls **39%** (55 → 33.6 M kg) while intensity improves only **8%** per € sold. Likely cause: 2023 counts 10 M kg of bread sent to animal feed inside the total. **A hypothesis** — no 2024 page defines food waste.

| Option | What we cite | Risk |
| --- | --- | --- |
| (a) 2024 only, with a definition caveat | 33.6 M kg; 2.24 t per €1 M | Silently drops the inconsistency |
| (b) Both years, discrepancy explained | 55 and 33.6 M kg | Takes space; makes the uncertainty visible |
| (c) Intensity series only | −35.4% (2023), −40.5% (2024) per € vs 2016 | Avoids absolute totals; rests on an estimated 2016 baseline |

**Also decide.** Whether to describe the 815,000 kg Bak claim as about **2.4%** of 2024's total. That compares bread with all food, under definitions that may differ.

**Changes.** The background section; #21 red team; whether #16 uses Albert Heijn's figures alongside WUR's. Register §3.3.

### #25 — Evidence to chase

**Question.** Is any of this worth the time before the 5 November freeze, and who does it?

| Gap | Would settle | Effort |
| --- | --- | --- |
| Knox et al. full text | #4, #12 | Role C's library request |
| Albert Heijn's 2024 waste definition | #9, #17 | Ahold Delhaize sustainability statements |
| Current bake-off supplier and process | #8 | Packaging, or asking Albert Heijn |
| Netherlands-only store count | #7 | Full Ahold Delhaize Annual Report 2025, opened locally |
| RIVM bread emission factor | P22 | RIVM database, retried from a browser |

The full list is in register §8. **None of these blocks the proposal**: each can be stated as an open item with its consequence.

---

## Note on numbering

Version 1.0 of this agenda numbered items differently, and the approved [preparation contract](stages/proposal-prep-contract.yaml) cites that numbering. Its criterion **C4** ("items 8 to 10") means proxy tolerance, markdown treatment and dataset go/no-go — now **#5, #12 and #3**. Its criterion **C3** ("item 13") means the role of the WUR figure — now **#16**. The contract's meaning is unchanged.
