# Proposal stage plan: work split, order and session worksheet

Version 1.0 · 2026-10-29 · covers the November 6 proposal only.

**Authority.** This document records the course requirements supplied by `Project-Guidelines-26.pdf` and the team's working plan for producing the proposal. It does not authorize substantive research. The individual pre-meeting work in section 7 requires approval of [the draft preparation contract](stages/proposal-prep-contract.yaml) first; the earlier screening and four-input audit authorizations do not extend to it.

**Objective of this stage.** Establish a credible plan, not a finished model. A proposal that states honestly what the study can and cannot answer is a stronger submission than one that implies a calibrated result we do not have.

## 1. Course requirements

Source: `Project-Guidelines-26.pdf`, Sustainability and Computing (CMSC-29520/39520, CCSG 22301, BPRO 29520, ENST 29520, CEGU 29520), Chien, Autumn 2026. 450 points total. These supersede the earlier record that dates and formats were unknown; they resolve worksheet items T01 and T23.

| Deliverable | Date | Points | Form |
| --- | --- | --- | --- |
| Project team: members, team name, focus in 2–3 sentences | October 23, 2026 | 50 | Short submission |
| **Project proposal** | **November 6, 2026** | **100** | **2 pages** |
| Check-in presentation | November 19, 2026 | 50 | In class; staff meetings if needed |
| Project presentation | December 3, 2026 | 150 | 15 minutes: ~12 presenting, 3 discussion; all members participate |
| Final writeup | December 10, 2026 | 150 | ACM conference template, ~10–15 pages plus references |

Required proposal content, taken directly from the guidelines: team members with email addresses; team name; the project idea in one paragraph with background and related work, and why we think it is possible; and a project plan covering what data we need, how we will get it, what analysis or study we will do, whether we need new ideas or creativity and in what area, how we will know we have succeeded, how we will execute with major steps and dated milestones, and what the result will look like as a skeleton.

The guidelines also ask what a red team would say about the methodology. Section 6 assigns that explicitly, because it is a graded prompt rather than an optional reflection.

Open administrative item: confirm that the October 23 team submission was made, and whether its stated focus matches the Albert Heijn direction. The company selection under D13 superseded an earlier European SaaS preference. If the submitted focus differs, name the change in one sentence in the proposal rather than leaving the instructor to notice the discrepancy.

## 2. Project focus

> Our project examines the financial and environmental effects of different AI-use configurations in Albert Heijn's bakery forecasting, baking and markdown workflow. We ask how changes in forecasting and markdown decisions affect operating profit, store-level food losses and the associated upstream greenhouse-gas emissions, including a bounded estimate of the added computing cost and energy. We will develop a scenario model grounded in company disclosures and public retail data, distinguish company-specific evidence from external proxies, and use sensitivity analysis to assess how uncertain inputs affect the findings.

Two wording constraints behind this version. The computing term is a bounded estimate rather than a full account, because the four-input audit did not quantify compute energy and noted that demand forecasting is not necessarily an LLM or token workload. The environmental term names store-level losses and associated upstream emissions rather than lifecycle emissions generally, because the verification report found that the WUR footprint-of-lost-food indicator is an accounting convention and not a causal estimate of emissions avoided by markdowns.

## 3. Work split

Three roles by function. Assign them by fit; the division is not a seniority order, and the integrator role rotates to whoever is willing to assemble the document.

| Role | Objective | Key tasks | Deliverables | Done when |
| --- | --- | --- | --- | --- |
| **A · Framework and integration** | Define what the study can answer, so that every quantity the others go looking for has a stated purpose | Workflow diagram: forecast → bake and re-bake → markdown → disposition. Boundary with justification: store scope, bread assortment, geography, period. Baseline as a modeled non-AI counterfactual, since S1 shows Albert Heijn already deploys AI in this workflow. Four comparison configurations, with autonomy and computing intensity as separate dimensions, and a note that better forecasting shrinks the surplus markdown acts on so the interventions are not additive. Success criteria that admit a trade-off or an inconclusive result. Red-team paragraph, the creativity answer, the questions for the instructor. Integration of the two pages. | Framework v0.1; scope-options memo; sections on idea, motivation, question, approach, success criteria, results skeleton and red team; the integrated document | A teammate can read the framework and name every input the model consumes without asking a follow-up question |
| **B · Data and method** | Decide, with inspected evidence, whether available data supports the forecasting and inventory analysis, and name the fallback if it does not | Load a real sample of FreshRetailNet-50K [S3] and verify against rows rather than the dataset card: discount or price field, stockout-flag coverage, hourly structure, whether anything bakery-like is identifiable through encoded category IDs. State in writing what the global normalization coefficient forbids and what it still permits. Run one naive baseline on a chronological split and record its error. Define the error protocol, including a stated position on demand censored by stockouts. Give a method for compute cost and energy that separates training, inference and hosting. Name a fallback with a trigger condition: the TU Wien release [S4], or synthetic demand anchored to the WUR loss rate. | A one-page go/no-go memo; sections on data acquisition, technical method, implementation steps and technical risks | The memo states go or no-go, cites the fields personally inspected, and reports one baseline error number |
| **C · Outcomes and accounting** | Make model outputs translate into defensible money and emissions, and rank which uncertainties actually move the result | Profit identity: full-price revenue plus markdown revenue, less procurement or production cost, incremental labor, disposal and technology cost — with the two no-double-count rules from the input inventory. Emissions identity written separately from food losses, distinguishing avoided production from disposal of already-produced surplus. One sourced bread footprint factor with its lifecycle boundary recorded. Surplus destination split with a sensitivity check rather than transferred sector shares. Obtain the Knox et al. field experiment [S5] through the university library. Reach a verdict on whether markdown response is identifiable. Unit economics as documented ranges; shelf price is not procurement cost and group margin is not bread margin. Rank the five parameters that most move the result. | Classified parameter rows; the markdown-response verdict; sections on outcome metrics, inputs, accounting boundaries and sensitivity priorities | Every row carries a source or an explicitly labelled assumption, and the markdown verdict is a yes or a no rather than "needs more work" |

Shared interface, one table owned by A and filled by B and C:

`parameter → definition and unit → source → company data | proxy | assumption → limitation → owner`

A adds rows, stating what the model needs and why. B and C fill cells, establishing whether each quantity can be obtained or estimated credibly. Nobody fixes a value alone; disagreements go to the group session rather than into the draft.

## 4. Overlaps and who decides

Six genuine overlaps. Each needs a single decider rather than a shared opinion.

| Contested item | A contributes | B contributes | C contributes | Decider |
| --- | --- | --- | --- | --- |
| Markdown response | What the design needs it for; rewrites the configurations if it fails | Whether price, sales and inventory fields coexist in the data | Whether a response is identifiable from confounded observational data | **C** owns the verdict; **A** owns the design consequence. B supplies a field-level fact only |
| Forecast accuracy mapped to scenarios | Maps methods to AI-use scenarios | Measures error per method on proxy data with chronological evaluation | Converts error into profit and waste effects | **B** produces the numbers, **A** maps them to scenarios. No assumed percentage accuracy gain |
| Computing cost and energy | Decides whether computing is inside the boundary | Estimates magnitude; separates training, inference and hosting | Books cost in the profit identity and energy in the emissions identity | **A** sets the boundary, **B** sizes it, **C** records it once in each identity |
| Scope: store, assortment, geography | Proposes and justifies | Reports what the data can support | Reports whether cost and emission factors exist at that scale | **A** decides, but only after both constraints are stated |
| Units and scale | — | Normalized, scale-free sales | Per-item euros and kilograms | **C** sets the unit convention; **B** either converts or declares it unconvertible |
| The WUR 5.2% bread loss rate [S2] | Arbitrates which purpose it serves | May use it to anchor synthetic demand | Uses it as a loss benchmark | **A** decides: calibration anchor **or** validation target, never both. Using it twice would make any modeled waste reduction circular |

Writing overlaps resolve the same way: one author per section, one named reviewer. "What data we need and how we will get it" is written once, by B, against A's rows. Success criteria are A's framing with C's thresholds. Risks split cleanly, with B taking technical risks and A taking methodological ones.

## 5. Order

| # | Who | Produces | Unblocks |
| --- | --- | --- | --- |
| 0 | C | Library request for Knox et al. [S5] filed | Nothing downstream, but it is the only item with external turnaround, so it goes first regardless of who holds the role |
| 1 | A | Framework v0.1 and an approved preparation contract | Everything; B and C cannot start without the input list |
| 2 | A, B, C in parallel | B: dataset verification. C: both identities and parameter sourcing. A: scope-options memo | The group session |
| 3 | B and C to A | Go/no-go memo; markdown-response verdict | Freezing the configurations |
| 4 | All | The five decisions logged | All prose |
| 5 | A, B, C in parallel | Single-author sections | Integration |
| 6 | A, then a review ring | Integrated draft; B checks A for implementability, C checks B for accounting implications, A checks C for whether the outcomes answer the question | Freeze |
| 7 | — | v1.0 frozen, submitted the following day | — |

The one serial chain is framework → markdown verdict → configurations frozen → prose. Everything else parallelizes.

Three things not to parallelize:

- Writing before step 4. If the configurations change, all three sections are invalidated at once.
- C fixing parameter values before B reports whether absolute scale is recoverable. Per-item euros are meaningless against normalized sales.
- A freezing the four configurations before C's markdown verdict. If response is not identifiable, markdown stops being a scenario dimension and becomes bounded sensitivity analysis.

## 6. Group session worksheet

Work top to bottom. The answer column is the record; leave an item open rather than inventing a value.

Before discussion starts, put the two external lookups in flight, because both have latency the session cannot absorb: the Knox et al. library request, and the FreshRetailNet-50K sample load.

### Block A — settleable without the lookups (~45 min)

| # | Objective | Filled in when the team can state | Min | Answer |
| --- | --- | --- | --- | --- |
| 1 | Required deliverables | Proposal format and date, check-in, presentation and writeup, from section 1; closes T01 and T23 | 5 | |
| 2 | Research question | One sentence naming the workflow, the thing varied, and both outcome families | 10 | |
| 3 | Workflow map | Forecast → bake and re-bake → markdown → disposition, with the arrow each configuration changes | 10 | |
| 4 | Boundary | Store scope, bread assortment, geography and period, each with a reason rather than convenience | 10 | |
| 5 | Baseline | That the non-AI comparator is modeled, since S1 shows Albert Heijn already deploys AI here | 10 | |

### Block B — the decisions the proposal stands on (~60 min; items 8 to 10 need the lookups back)

| # | Objective | Filled in when the team can state | Min | Answer |
| --- | --- | --- | --- | --- |
| 6 | Outcome metrics | The profit identity and the emissions identity, written separately, with the no-double-count rules | 15 | |
| 7 | Required input list | Every parameter the model consumes, with definition and unit: the table rows | 15 | |
| 8 | Proxy tolerance (T07) | Whether a proxy-based representative-store scenario study is accepted, and what it forbids claiming | 10 | |
| 9 | Markdown treatment | Calibrated response or bounded sensitivity; depends on the Knox verdict and changes item 11 if it fails | 10 | |
| 10 | Dataset go/no-go | Go, or the fallback and its trigger condition | 10 | |

### Block C — depends on Block B (~45 min)

| # | Objective | Filled in when the team can state | Min | Answer |
| --- | --- | --- | --- | --- |
| 11 | Four configurations | Baseline, forecasting only, markdown only, combined; autonomy and computing intensity separate; why savings are not additive | 10 | |
| 12 | Computing boundary | In or out; training, inference and hosting counted separately; not assumed to be an LLM workload | 5 | |
| 13 | Role of the WUR 5.2% figure | Calibration anchor or validation target, not both | 5 | |
| 14 | Unit convention | How normalized sales reconcile with euros and kilograms per item, or that they cannot | 5 | |
| 15 | Success criteria | Including that a trade-off counts and that insufficient evidence counts | 10 | |
| 16 | Top uncertainties | The five parameters that move the result, ranked | 10 | |

### Wrap — the graded items that are easy to forget (~25 min)

| # | Objective | Filled in when the team can state | Min | Answer |
| --- | --- | --- | --- | --- |
| 17 | Red team | The three strongest attacks on the methodology and the response to each | 10 | |
| 18 | Creativity needed | Where new thinking is genuinely required; the likely answers are inferring latent demand under stockouts and allocating computing impact to one workflow | 5 | |
| 19 | Questions for the instructor | The list to ask in class on November 5 | 5 | |
| 20 | Results skeleton | The exact tables and figures of the final paper, axes labelled and cells empty | 5 | |
| 21 | Milestones | Dated steps toward November 19, December 3 and December 10 | 5 | |
| 22 | Section ownership | One author per section with a word budget, one integrator, one reviewer each | 5 | |
| 23 | Record it | Decisions logged from D17 onward, plus a contract covering what comes next | 5 | |

Roughly three hours including breaks. Two rules make the order hold: no section is written until items 8 to 10 are answered, and an item that cannot be answered honestly is recorded as open. Items 8, 9 and 13 are the ones where a fabricated answer would quietly undermine the whole result.

## 7. Individual work before the session

Requires the preparation contract to be approved first. Step-by-step instructions per role are in [pre-meeting-workflow.md](pre-meeting-workflow.md); the table below is the summary. Everyone reads [the brief](brief.md), [the input inventory](artifacts/bakery-feasibility/input-inventory.md), [its verification report](reviews/bakery-feasibility.md) and the guidelines PDF before starting; that alone turns worksheet item 1 into a five-minute confirmation.

| Role | Work before the session | Brings |
| --- | --- | --- |
| **A** | Read S1 in full, the 4 May 2026 announcement in Dutch, and extract what is claimed rather than established: the Bak application, within-day baking adjustment, markdown rollout, 815,000 kg less bread waste in own stores in H2 2025, the expectation of over 2 million kg per year. Mark each as a company claim. Draft the workflow diagram as a straw version; wrong is acceptable, absent is not. Draft the required-input list with the value column empty. Write three scope options as store scale by assortment breadth by geography, with the trade-off of each. Draft the red-team attacks and the creativity answer. | Workflow diagram, empty parameter table, three scope options, so worksheet items 3, 4 and 7 become edits rather than blank pages |
| **B** | Load the FreshRetailNet-50K sample and verify against real rows. Run one naive baseline on a chronological split and record the error. Confirm in writing what the normalization coefficient forbids and permits. Sanity-check the TU Wien fallback from metadata only; do not pull the 820 MB archive yet. Find a defensible way to estimate energy for a gradient-boosted or classical time-series model, separating training, inference and hosting. | A go/no-go already reached, one baseline error number, and the fallback trigger condition |
| **C** | File the Knox et al. library request first; it has the longest external lead time of anything on the list. Open the WUR 2025 monitor directly and verify Table 2, the procurement footnote and the destination categories rather than inheriting them. Find one bread emission factor with an explicitly stated lifecycle boundary and record the boundary, not only the number. Record several real Albert Heijn bread SKUs with price, weight, date and tax treatment, noting that these are shelf prices and not procurement costs. Look for a documented Dutch supermarket bread gross margin or a defensible range. Draft both identities on paper. | Parameter rows already classified as company data, proxy or assumption, and a yes-or-no on whether markdown response is identifiable |

Bring options rather than verdicts on four items: proxy tolerance, scope, baseline and markdown treatment. Those are group decisions, and pre-deciding them alone produces the argument the session exists to resolve.

Two items are individual verdicts by design and should arrive settled: the dataset go/no-go, and whether markdown response is identifiable. If the Knox et al. request has not cleared the library in time, that is itself a real answer, and it moves markdown into bounded sensitivity rather than stalling the session.

## 8. Two-page budget

Proposals overrun here, so the allocation is explicit. Approximately 1,130 words plus one compact table and one small figure.

| Section | Words | Author |
| --- | --- | --- |
| Header: team name, three members, email addresses | 40 | A |
| Project idea, background and related work, why it is possible | 300 | A |
| Data needed and how it will be obtained | 180 | B |
| Analysis and method | 150 | B |
| Outcome metrics and accounting boundaries | 150 | C |
| Where creativity is needed | 60 | A |
| Success criteria | 80 | A with C |
| Milestones, as a table | table | A |
| Results skeleton | 80 | A |
| Risks, fallback and red team | 90 | B and A |

The ACM conference template is required for the December 10 writeup, not for this proposal.

## 9. Links

- [Project brief](brief.md) and [decision log](decisions.md)
- [Team discussion worksheet](team-discussion.md); this plan closes T01 and T23 and sets up T07
- [Bakery input inventory](artifacts/bakery-feasibility/input-inventory.md), with the S1 to S6 source ledger referenced throughout this document
- [Verification report](reviews/bakery-feasibility.md)
- [Draft preparation contract](stages/proposal-prep-contract.yaml)
- [Pre-meeting workflow](pre-meeting-workflow.md): step-by-step instructions for each role
