# Team discussion: decisions for the research project

Status: discussion worksheet, not an approved research plan · 2026-10-29

**Working focus:** How do different ways of using AI affect the financial and environmental outcomes of one workflow within Albert Heijn?

Use this document as the shared discussion agenda. Options are prompts, not commitments; combine them or write your own. Mark an item **decided**, **tentative**, **deferred pending evidence**, or **open**. Do not force an answer where a bounded feasibility investigation is needed. The decision log records accepted choices; the stage contract records authorized work.

## 1. What we have already established

| Topic | Current position |
| --- | --- |
| Company | Albert Heijn selected by the team; earlier SaaS preference superseded |
| Comparison | Multiple plausible AI-use scenarios within ONE selected service/workflow; bakery forecasting/baking plus markdown under feasibility assessment |
| AI dimensions | Tentative preference for autonomy and model/computing intensity; exact scenarios depend on the company's activity |
| Efficiency | Company-dependent; no fixed-output or fixed-resource comparison selected |
| Outcomes | Evaluate financial and environmental effects separately, then examine their relationship |
| Interpretation | Do not assume more AI is better, or that an equilibrium exists |
| Project context | Three-person Sustainability and Computing course project; team-facing materials in English |
| Current boundary | Bounded company screen authorized and completed; Bakery input audit completed; proxy acceptance, detailed design and implementation remain open |

The earlier synthetic U.S. CFD company is historical work, not the current company setting. Prior company suggestions are leads, not verified or selected cases.

## 2. Decisions to discuss before the first investigation

These choices define what we authorize researchers to investigate. We do **not** need to select the final company or numerical AI levels before investigating their feasibility.

| ID | Decision | Options / discussion prompts | Team answer |
| --- | --- | --- | --- |
| T01 | What should the project ultimately deliver? | A comparative case study; a reproducible scenario model plus analysis; or both. Confirm course-required report, presentation, code/data, and submission dates. | **Decided** on required outputs and dates under D15: two-page proposal 6 Nov, check-in 19 Nov, 15-minute presentation 3 Dec, ACM-format writeup 10 Dec. Whether the study is a case study, a reproducible model, or both still follows from the Block B decisions |
| T02 | How broad should the company model be? | One service/workflow from the selected company, to keep modeling manageable. | Decided |
| T03 | What does “European company” mean? | European operations only; a company headquartered in Europe with global operations; or one named European business unit/site. Decide whether EU-only is required. | Open |
| T04 | Which kinds of AI applications interest us? | Operational forecasting/optimization, employee/customer-facing generative AI, or both. Is a material physical environmental effect necessary, or is productivity versus added computing impact also worthwhile? | Open |
| T05 | Which candidates may the first investigation examine? | Prioritize actual European SaaS companies with strong potential AI use and substantial workflow-relevant disclosure. Earlier non-SaaS leads are historical, not the default shortlist. SAP, TeamViewer, Sage, Nemetschek and Dassault Systèmes screened; see the linked findings below. | Screen completed; selection open |
| T06 | What kind of result would answer our question? | Model plausible company scenarios; assess observed historical deployment effects; or use reported observations to calibrate scenarios. Causal claims require evidence beyond ordinary before/after comparisons. | Open |
| T07 | How much reliance on assumptions is acceptable? | Require company-specific values for key inputs; allow clearly identified external proxies; or allow bounded ranges for unavailable inputs. Decide when missing evidence means narrowing scope or changing company. | Open |
| T08 | What practical constraints apply? | Team time, skills, available compute, paid-data/API budget, permitted sources, privacy/licensing restrictions, and access to experts. Unknowns can remain explicitly open. | Open |
| T09 | First investigation scope and approval | Up to five candidates, strongest two deeper; public sources, independent review; 30 minutes and approximately 15,000 aggregate tokens. See screening-control.md. | Approved and completed; no implementation authority |

**Useful outcome of today's discussion:** agreed investigation boundaries, delivery constraints, an authorized candidate set (or bounded alternative-search scope), and enough information to draft an approvable feasibility contract. Uncertainty is an acceptable recorded outcome.

## 3. Decisions informed by the feasibility findings

Discuss preferences now if helpful, but finalize these after the approved evidence check. Do not choose arbitrary values just to complete the worksheet.

| ID | Decision | What needs to be established | Team answer |
| --- | --- | --- | --- |
| T10 | Final company and activity | Albert Heijn bakery forecasting/baking plus markdown. Confirm product coverage and representative-store versus national scope. | Company decided; bakery direction accepted for feasibility |
| T11 | Specific AI scenarios | Define the task, autonomy, model/compute requirements, human oversight and exceptions for each scenario. Treat autonomy and computing intensity as separate dimensions; they need not increase together. Decide which combinations are realistic. | Deferred pending evidence |
| T12 | Comparison baseline | Actual current practice, conventional non-AI software/statistics, manual workflow, or more than one comparator. If current practice already includes AI, identify how a non-AI counterfactual can be supported. | Deferred pending evidence |
| T13 | Comparable output and quality | What is held comparable: demand, service quality, accuracy, safety, or deadline? Can AI change throughput or output? If so, report those changes rather than interpret raw cost differences as equivalent-service savings. | Open |
| T14 | Financial boundary and metrics | Application-level cost/profit changes or company-level effects? Include implementation, integration, human review, failures/rework, operations and any supported revenue effects. Distinguish released staff time from actual payroll savings. | Open |
| T15 | Environmental boundary and metrics | Greenhouse-gas emissions only, or also energy/waste/water where relevant? Include direct computing impacts and affected business operations; decide equipment lifecycle allocation and treatment of outsourced services. Avoid claiming “overall environmental benefit” from one indicator alone. | Open |
| T16 | Study period and scale | Historical baseline year(s), implementation versus mature operation, annual or multi-year comparison, and site/activity scale. Match dates and organizational boundaries across financial and environmental inputs. | Deferred pending evidence |
| T17 | Uncertain AI costs and impacts | Observed-price baseline plus ranges, break-even analysis, or another justified approach. Also address uncertain operational improvements, compute energy, electricity emissions and adoption. Do not equate lower prices with lower energy use. | Open |
| T18 | Changes in demand and behavior | Hold demand fixed for an initial comparison, model AI-induced growth/rebound, or compare both separately. Identify evidence for demand responses rather than assume them. | Open |

## 4. Decisions before building and running the model

These belong to the later method/protocol stage; they are not prerequisites for the initial evidence audit.

| ID | Decision | What must be specified | Team answer |
| --- | --- | --- | --- |
| T19 | Modeling method | Accounting model, process simulation, statistical evaluation, or a justified combination. Choose based on the question and obtainable evidence. | Deferred |
| T20 | Credibility and acceptance | Source quality, baseline checks, calibration/validation, sensitivity checks, reproducibility, and what would count as an inconclusive result. Keep observed, company-reported and modeled findings separate. | Deferred |
| T21 | Financial/environmental comparison | Present both outcomes without ranking; identify dominated alternatives or trade-offs; or introduce an explicitly chosen decision criterion. No automatic weighting, carbon price, optimal balance, or equilibrium assumption. | Open |
| T22 | Execution and team ownership | Name one owner per artifact, independent reviewer, handoff requirements, milestones and execution budget. Coordinator maintains shared context; authors cannot independently approve their own outputs. | Deferred |
| T23 | Final delivery and sharing | Required format, audience, deadline, citation/data/code packaging, limitations, and permission for actual submission or publication. Record known course requirements under T01 now and refine later. | **Partly decided** under D15: formats, audience and deadlines established from the course guidelines. Data and code packaging, limitations wording and permission for actual submission remain open |

## 5. Record the discussion

Copy a row for each choice the team makes; leave unresolved items visible. Accepted answers will be incorporated into the brief, decision log and contract without turning proposals into approvals.

| Decision ID | Status | Team choice | Reason / accepted limitation | Evidence or follow-up needed | Owner |
| --- | --- | --- | --- | --- | --- |
| | | | | | |

**Next checkpoint:** review the [company-screening findings](artifacts/company-screening/report.md), use the team’s Albert Heijn selection to identify one workflow, and decide how much reliance on estimated inputs is acceptable. The initial screen was authorized under AUTH-SCREEN-01; subsequent design and implementation require their own scope and approval.

Company-selection update: D13 supersedes the provisional shortlist recommendation. Before choosing a workflow, establish what data are specific to Albert Heijn versus broader group reporting; neither availability nor allocation is assumed verified.

Current evidence checkpoint: [bakery input inventory](artifacts/bakery-feasibility/input-inventory.md). Resolve T07 (proxies/ranges) before treating the case as quantitatively calibrated. Four comparison configurations are proposed, not a finalized protocol.

Proposal-stage update (D15, D16): course deliverables are established and the two-page proposal is due 6 November 2026. Use the ordered session worksheet in [proposal-plan.md](proposal-plan.md) section 6 rather than this worksheet for the next meeting; it folds T07, scope, baseline, markdown treatment and the dataset decision into one sequence with the evidence each needs. This worksheet remains the register of longer-term open items T10 to T23.
