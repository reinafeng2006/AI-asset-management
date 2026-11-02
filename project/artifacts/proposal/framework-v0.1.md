# Framework v0.1 — role A

Draft for circulation, 2026-10-30. Authorized under AUTH-PREP-01.

**This is deliberately provisional.** It exists so B and C can start, not because it is right. Challenge any part of it; the group session settles the contested items.

**What this document is not:** it does not choose the scope, the baseline, the proxy tolerance or the markdown treatment. Those four are group decisions and stay open until Monday.

## 1. Workflow

```
            ┌─────────────────────────────────────────────────────────────┐
            │  (1) DEMAND FORECAST            ◆ AI decision point         │
            │      per SKU, per store, per hour or daypart                │
            └───────────────────────────┬─────────────────────────────────┘
                                        │ forecast quantity
            ┌───────────────────────────▼─────────────────────────────────┐
            │  (2) BAKE  →  WITHIN-DAY RE-BAKE          ◆ ◆               │
            │      morning batch, then re-bake decisions during the day   │
            │      constrained by oven capacity, labor, batch size        │
            │      $ procurement, $ labor, $ energy                       │
            └───────────────────────────┬─────────────────────────────────┘
                                        │ units on shelf
            ┌───────────────────────────▼─────────────────────────────────┐
            │  (3) MARKDOWN                             ◆                 │
            │      when to discount, how deep, which SKUs                 │
            │      $ full-price revenue      $ markdown revenue           │
            └───────────────────────────┬─────────────────────────────────┘
                                        │ unsold at close
            ┌───────────────────────────▼─────────────────────────────────┐
            │  (4) DISPOSITION                                            │
            │      ▲ sold  ▲ discounted  ▲ donated  ▲ animal feed  ▲ waste│
            │      $ disposal cost                                        │
            └─────────────────────────────────────────────────────────────┘

   ◆ where an AI configuration can change a decision
   $ where money enters or leaves      ▲ where physical mass leaves
```

Demand itself is **exogenous** in v0.1: the configurations change how we respond to demand, not how much of it there is. Whether to model demand response to markdown depth is a separate question and belongs to the markdown-treatment decision (T18).

A proper figure is needed for the proposal. This ASCII version is for the handoff only.

## 2. Four configurations

| # | Configuration | Forecast stage | Markdown stage | What it isolates |
| --- | --- | --- | --- | --- |
| C0 | Baseline | Conventional statistical forecast | Fixed markdown schedule | The modeled non-AI comparator |
| C1 | Forecasting only | AI forecast | Fixed markdown schedule | Value of better demand prediction |
| C2 | Markdown only | Conventional statistical forecast | Adaptive markdown | Value of better clearance |
| C3 | Combined | AI forecast | Adaptive markdown | Interaction, which is **not** C1 + C2 |

Three properties of this design that need to survive into the proposal:

- **C0 is a modeled counterfactual, not observed practice.** S1 dates the two arms: Bak went to all stores in **summer 2025**, and the dynamic-markdown rollout *starts* **4 May 2026**. So a genuinely pre-AI period does exist historically — before summer 2025 for baking, before May 2026 for markdowns. What does not exist is published store-level data describing it. C0 is therefore constructed from assumptions, not measured, and the proposal must say which.
- **Savings are not additive.** Better forecasting shrinks the surplus that markdown acts on, so C3 < C1 + C2 by construction. Reporting the gap is a result, not an error.
- **Autonomy and computing intensity are separate dimensions.** A configuration can be highly autonomous and computationally cheap, or heavily computed with a human approving every decision. Do not collapse them into one "more AI" axis.

## 3. Required inputs

Rows are mine; **columns 3 to 6 are yours.** Row IDs are stable — quote them when you reply so we are certainly talking about the same quantity.

A row you cannot source stays an assumption. That is an acceptable answer and a better one than a plausible number.

### Demand and forecasting — owner B

| ID | Parameter | Definition and unit | Source | Company data / proxy / assumption | Limitation | Owner |
| --- | --- | --- | --- | --- | --- | --- |
| P01 | Baseline demand | Latent demand per SKU per store per hour, units/h — not observed sales | | | | B |
| P02 | Demand profile | Share of daily units by hour and by weekday, % | | | | B |
| P03 | Forecast error by method | Relative error (WAPE) and bias, % on a chronological split | | | | B |
| P04 | Forecast cadence | Horizon and re-forecast frequency, hours | | | | B |
| P05 | Stockout censoring | Share of store-hours flagged out of stock, % | | | | B |
| P06 | Shelf life | Saleable window from bake, hours | | | | B |
| P07 | Batch size | Units per baking batch, and minimum batch | | | | B |
| P08 | Re-bake points | Number and clock times of within-day decisions | | | | B |
| P09 | Capacity ceiling | Oven and labor constraint, batches/hour | | | | B |

### Markdown — owner C, with P11 depending on B's field audit

| ID | Parameter | Definition and unit | Source | Company data / proxy / assumption | Limitation | Owner |
| --- | --- | --- | --- | --- | --- | --- |
| P10 | Markdown trigger | Hours before close at which discounting starts | | | | C |
| P11 | Markdown depth | Discount as % of shelf price, single or stepped | | | | C |
| P12 | **Price response** | Additional units sold per unit of discount depth | | | | C |
| P13 | Substitution | Share of markdown sales displacing full-price sales, % | | | | C |
| P14 | Strategic waiting | Share of customers delaying purchase to the markdown window, % | | | | C |

S1 supplies real company-reported structure for this group: markdowns are applied **automatically, in steps, during the day, up to 70%**, surfaced in the AH app as "Laatste Kans Koopjes" and on electronic shelf labels. That gives P10 and P11 a company source to start from — a ceiling and a mechanism, not a typical depth. It says nothing about P12.

P12 is the row most likely to come back unanswerable. If it does, markdown becomes bounded sensitivity analysis rather than a calibrated policy, and C2 and C3 above change character. Tell me early if that is where you land — it rewrites section 2, not just your cells.

### Financial — owner C

| ID | Parameter | Definition and unit | Source | Company data / proxy / assumption | Limitation | Owner |
| --- | --- | --- | --- | --- | --- | --- |
| P15 | Shelf price | EUR per unit per SKU, with date and tax treatment | | | | C |
| P16 | Unit cost | Procurement or production cost, EUR/unit | | | | C |
| P17 | Incremental labor | EUR or minutes per batch attributable to the decision | | | | C |
| P18 | Disposal cost | EUR per kg of discarded product | | | | C |
| P19 | Technology cost | Implementation, integration and recurring, EUR/period | | | | C |
| P20 | Human oversight | Review time per decision, minutes/day, and its cost | | | | C |

### Environmental — owner C

| ID | Parameter | Definition and unit | Source | Company data / proxy / assumption | Limitation | Owner |
| --- | --- | --- | --- | --- | --- | --- |
| P21 | Unit mass | kg per unit per SKU | | | | C |
| P22 | Bread emission factor | kgCO₂e per kg, **with its lifecycle boundary recorded** | | | | C |
| P23 | Destination split | Shares across discounted, donated, animal feed, discarded, % | | | | C |
| P24 | Disposal emissions | kgCO₂e per kg by destination | | | | C |

### Computing — owner B for magnitude, boundary decided at the session

| ID | Parameter | Definition and unit | Source | Company data / proxy / assumption | Limitation | Owner |
| --- | --- | --- | --- | --- | --- | --- |
| P25 | Training energy | kWh per training run × runs per period | | | | B |
| P26 | Inference energy | kWh per forecast call × calls per day | | | | B |
| P27 | Hosting energy | kWh per period for serving and storage | | | | B |
| P28 | Grid factor | kgCO₂e per kWh, Netherlands, with year | | | | B |

Three rows rather than one because the contract requires training, inference and hosting to be counted separately. P25–P27 are a **bounded estimate**, not a full account — the audit never quantified compute energy, and forecasting of this kind is probably not an LLM workload.

### Scope and comparability — owner A, pending the session

| ID | Parameter | Definition and unit | Source | Company data / proxy / assumption | Limitation | Owner |
| --- | --- | --- | --- | --- | --- | --- |
| P29 | Stores in scope | Count, and whether representative or actual | | | | A |
| P30 | Assortment | Number of bread SKUs modeled | | | | A |
| P31 | Study period | Days or weeks, and which calendar period | | | | A |
| P32 | Held comparable | What is held equal across configurations: availability target, service level, or output | | | | A |

P32 is easy to skip and expensive to skip. If a configuration quietly changes availability, a cost difference is not an equivalent-service saving.

## 4. S1 claims table (step 4)

Source: Albert Heijn press release, 4 May 2026, 08:00 CET, [nieuws.ah.nl](https://nieuws.ah.nl/albert-heijn-zet-ai-in-op-de-broodafdeling-om-voedselverspilling-tegen-te-gaan/). Read in full 2026-10-31. Sections: *Slim bakken én slim afprijzen*, *Bak-applicatie*, *Laatste Kans Koopjes*, *Samen tegen verspilling*. Named: Sjoerd Holleman, Directeur Product, AI & Specialty Brands.

**Every row in column 3 is a company claim.** None is an independently established effect.

| What the company states | Where | Status | What it licenses us to say |
| --- | --- | --- | --- |
| Bak, an internally built app for bakery staff, forecasts with AI how much bread is needed during the day and adjusts the offer | *Bak-applicatie* | Company claim, operational description | The within-day re-bake decision point in stage 2 of our workflow is real and AI-driven. Not the decision rules, thresholds or model family |
| Bak was introduced in all stores in summer 2025 | *Bak-applicatie* | Company claim, dated deployment | A pre-Bak period exists before summer 2025. Establishes the forecasting arm's deployment date, not its effect |
| Bread waste in own stores fell by **815,000 kg in H2 2025**, attributed to Bak | *Bak-applicatie* | Company claim, achieved result, **no baseline stated** | Plausibility context for the forecasting arm only. Not a per-store effect, not an effect size, not causally identified. No denominator is given |
| Leftover bread is marked down automatically in steps during the day, **up to 70%** | *Slim afprijzen*, *Laatste Kans Koopjes* | Company claim, mechanism and ceiling | Markdown is stepped and automated, with a 70% ceiling. **Not** a typical depth and **not** a price response |
| Markdowns appear in the AH app under *Laatste Kans Koopjes* and on electronic shelf labels | *Laatste Kans Koopjes* | Company claim, mechanism | Execution requires ESL infrastructure — relevant to P19 technology cost. Not a cost figure |
| Nationwide dynamic markdown rollout **for bread** starts 4 May 2026 in all Dutch stores | *Slim bakken én slim afprijzen* | Company claim, **planned start, written in future tense** | No realized outcome for the **bread** rollout. Dynamic discounting itself is older: it cut 250,000 kg across categories in 2023 — see the [data availability register](../data-availability.md) §3.5 |
| The combined approach is **expected** to prevent **over 2 million kg** of food waste per year | Subheading, *Slim bakken én slim afprijzen* | Company **projection**, not a result | An expectation for the combined arms. Cannot be compared with, or added to, the 815,000 kg figure |
| Target: **50% less food waste in own operations by 2030, against a 2016 baseline** | *Samen tegen verspilling* | Corporate **target** | Context for why the workflow exists. Carries no information about this workflow's effect |
| Holleman says combining smart baking and dynamic markdowns both cuts waste and improves affordability for customers | *Slim bakken én slim afprijzen* | Executive statement | Evidence of stated intent. Not evidence of either outcome |

### Three things this changes

1. **The two figures belong to different arms and different categories.** 815,000 kg is a *claimed achieved result* for the baking arm in H2 2025. The >2 million kg is a *projection* for baking plus markdown combined. The audit already warned against adding them; the reason is now concrete, and the proposal should state it in one sentence.
2. **The bread markdown arm has no realized outcome data.** The bread rollout was announced as starting on the publication date, though dynamic discounting in other categories predates it. Nothing published describes how the bread rollout performed, which strengthens the case for treating markdown as a modeled, bounded policy rather than a calibrated one — independently of whether C can identify a price response.
3. **The 70% ceiling and the stepped structure are genuine company inputs.** This is the first real company-sourced number for the markdown stage. It bounds P11 from above and tells us the policy is stepped rather than single-shot, which is a design detail our configurations should mirror.

### What S1 does not contain

No store-level volumes, no SKU-level demand, no forecast accuracy figures, no unit costs or margins, no price-response data, no energy or compute figures, no store count behind the 815,000 kg, and no stated baseline method. Each of those stays with its parameter row above.

## 5. What I need back

- **B:** P01–P09 and P25–P28, plus the discount-field answer as early as you can — C's P12 verdict depends on it.
- **C:** P10–P24, plus a yes or no on P12.
- **Both:** tell me which rows you think are wrong, missing or not worth their cost. The table is a draft.

## 6. Baseline statement (step 6)

Draft for agenda #11. It fixes what C0 *is*; it does not choose its markdown policy, which stays open between the bracketed variants.

> The non-AI comparator, C0, is a **modeled counterfactual**, not observed practice. Albert Heijn deployed AI forecasting and within-day baking (Bak) in all stores in summer 2025 and AI markdowns for bread from 4 May 2026, so earlier periods were genuinely pre-AI. But no store-level data describing them is public, so C0 has to be constructed. C0 consists of a conventional statistical forecast — a seasonal-naive or exponential-smoothing forecast by SKU and daypart, with a fixed morning bake and no AI-driven re-bake — combined with **[(a) *Brood van Gisteren*, the next-morning discount Albert Heijn actually ran | (b) a fixed same-day evening discount | (c) both, as C0a and C0b]**. Every result is reported as a difference from C0 under stated assumptions, and C0's own parameters enter the sensitivity analysis.

What each variant costs:

- **(a)** Documented company practice, but it changes timing and depth at once relative to C2/C3, and it needs a day-two shelf life in P06.
- **(b)** Comparable in structure with C2/C3, but invented.
- **(c)** Honest about how much depends on the choice, at the cost of one more scenario.

Two choices in the draft are mine and open to challenge at #11:

- "Seasonal-naive or exponential smoothing" — B's dataset baseline should replace this if it differs.
- "No AI-driven re-bake" — whether C0 has *any* within-day re-bake, such as a manual midday check, is an assumption.

## 7. Red team (step 7)

Draft for agenda #21. These are the real weaknesses, strongest first, not comfortable ones.

| # | Attack | Our response | What the response does not fix |
| --- | --- | --- | --- |
| R1 | **Your inputs are not Albert Heijn's.** Demand comes from Chinese or Austrian retail data; prices, margins and emission factors from proxies. The result describes a hypothetical store, not Albert Heijn. | Correct, and stated up front: this is a scenario study grounded in Albert Heijn's disclosed workflow, not an estimate of Albert Heijn's outcomes. Every parameter is classed company / proxy / derived / assumption. Conclusions are tested across more than one proxy (register §7.7) and reported as relative changes, or conditional on an assumed scale (§7.1). | Absolute euros and kilograms for Albert Heijn. We do not claim them. |
| R2 | **Your baseline is invented.** C0 is built by you, so any "AI saving" is partly a choice of how weak to make C0. | C0 is pinned to evidence where it exists: a documented conventional markdown policy (*Brood van Gisteren*) and a standard statistical forecaster rather than a strawman. Its parameters are varied in the sensitivity analysis. | No observed pre-AI data. If C0 is too weak or too strong, the level of every saving moves, though rankings may hold. |
| R3 | **Markdown price response is not identified.** Without it, C2 and C3 are just assumptions run through a model. | Agreed, unless Knox et al. supplies an estimate. Markdown is then treated as bounded sensitivity over a stated response range, and C2/C3 results are reported as conditional ranges, not point savings. Correlation in proxy data is not presented as identification. | We cannot say how much of Albert Heijn's markdown benefit is real. |
| R4 *(reserve)* | **Your environmental result double-counts or overstates.** If bread is bake-off of supplied product and supplier orders don't change, avoiding a bake-off doesn't avoid production emissions. Albert Heijn's own waste totals change definition between 2023 and 2024. | The emissions identity separates upstream production from in-store bake-off and makes "do orders adjust?" an explicit assumption (agenda #8). Waste definition fixed once (#9); Albert Heijn totals cited with the discrepancy shown (#17). | The size of the upstream effect rests on an assumption about supplier ordering. |

R4 is a reserve because its force depends on decisions #8, #9 and #17. If the group chooses in-store production, it weakens; if bake-off without order adjustment, it may displace R2.

## 8. Where creativity is needed (step 7)

Draft for agenda #22:

> The first novel element is recovering latent bread demand from sales that stockouts censor — essential because the AI configurations differ precisely in how often they run out — and doing it on proxy data whose absolute scale is unknown. The second is attributing computing energy to a single retail workflow, separating training, inference and hosting for a forecasting model that is not an LLM workload, and setting that bounded cost against the food-loss emissions it is meant to avoid.

## 9. Questions for the instructor (step 8)

Draft for 5 November, to be pruned at agenda #27 to whatever the session leaves open. Ordered by how much the answer would change the proposal.

1. **Proxy tolerance.** Is a scenario study of a *representative* Albert Heijn store — workflow from company disclosures, demand and costs from non-Dutch proxy data — an acceptable project, provided every input is labelled by evidence class?
2. **A null-ish result.** If markdown price response can't be identified, is "a bounded range, plus a statement of what evidence would narrow it" an acceptable finding for that arm?
3. **Computing depth.** Is a literature-bounded estimate of compute energy enough, or should we train and meter a comparable model on the proxy data to produce a measured bound?
4. **Scale claims.** May we report national context as an order-of-magnitude range, explicitly derived from three uncertain links, or should we stay at store level?
5. **Focus change.** *Only if the 23 October submission named a different focus:* is one sentence in the proposal enough to flag the change to Albert Heijn's bakery workflow?
6. **Proposal format.** Do references count toward the two pages, and is one compact table plus one small figure within expectations?
7. **Using AI tools.** The guidelines say nothing about it. Is it fine for an AI assistant to do lookups and first drafts, if we decide, edit and take responsibility for the text — and should we disclose it?

## 10. Session preparation (step 9)

Things only a person can do, so they are listed here rather than done:

- [ ] Confirm who brings the laptop that holds [the agenda](../../session-agenda.md) and fills in the Answer column.
- [ ] Remind B and C: their files `data-go-no-go.md` and `accounting-inputs.md` are **not in the repository yet** as of 2026-11-02. If they are not there at the start, #3 and #4 are recorded as "not established" and the meeting continues.
- [ ] Someone downloads the Knox et al. PDF from [SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7048139) — free, two minutes, no library. It is the one source that could change #4 and #12, and the AI can read it as soon as it is in the folder.
- [ ] Everyone pulls `main` (at `31271a3` or later) before the session.

A message you can send as is or edit:

> Session today — agenda is in `project/session-agenda.md` on main, pull first. It lists the gaps the proposal still has, then the decisions in order; we can't draft anything until #1–#14 are recorded. B: please push `data-go-no-go.md` before we start; C: `accounting-inputs.md`, and can someone grab the Knox PDF from SSRN (free)? If either isn't ready, we record "not established" and keep going. Who's bringing the laptop to fill in the answers?

## 11. Still mine, in progress

| Step | Status |
| --- | --- |
| 4 · S1 claims table | **Done** — section 4 |
| 5 · Scope options | **Done** — options in [session-agenda.md](../../session-agenda.md) #7; evidence in the [data availability register](../data-availability.md). Not chosen |
| 6 · Baseline statement | **Drafted** — section 6; markdown policy left open for #11 |
| 7 · Red team and creativity answer | **Drafted** — sections 7 and 8, for #21 and #22 |
| 8 · Questions for the instructor | **Drafted** — section 9, pruned at #27 |
| 9 · Session preparation | **Checklist ready** — section 10; the three human actions are yours |
