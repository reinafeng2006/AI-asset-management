# Project brief

Status: bakery workflow feasibility checked; course deliverables established; proxy boundary pending · v0.7 · 2026-10-29
Starter repository: reinafeng2006/AI-asset-management
Starter commit: 18608d8f9a70783935662f82df8951d9db2f0e3a; workflow v0.8
Working language: English; use root workflow paths and keep shared records in project/.
Project: Financial and environmental effects of different levels of AI use.
Entry route: C — candidate questions; coordinator assessment, not an approved specific question.
Entry stage: Step 1 — candidate refinement.
Existing inputs: conversation through the AI-level clarification and repository initialization; historical local files indexed in sources.json.
Missing prerequisites: definition of AI levels, analysis boundaries, proxy-data tolerance, and next-stage budget. Delivery requirements are now established under D15.
Deliverables/deadline: three-person Sustainability and Computing course project (Chien, Autumn 2026; 450 points). Two-page proposal due 6 November 2026; check-in presentation 19 November; 15-minute project presentation 3 December; final writeup in the ACM conference template, approximately 10 to 15 pages, due 10 December. Source: `Project-Guidelines-26.pdf` under D15. Dates and the proposal-stage sequence are in [schedule.md](schedule.md); required content is in [proposal-requirements.md](proposal-requirements.md).
Resources: public disclosures preferred; GitHub, persistent files, and separate agents available. Exact aggregate token/cost telemetry is unavailable; do not claim technically enforced limits.

## Goals

| ID | Intended outcome | Beneficiaries/context | Evidence of success | Boundary | Human decision status |
| --- | --- | --- | --- | --- | --- |
| G1 | Compare financial and environmental effects across AI-use levels, assessing each dimension separately first | Three-person course team | Traceable comparison; specific acceptance criteria require approval | Do not assume AI is beneficial or an equilibrium exists | accepted |
| G2 | Study an actual European company, prioritizing sufficient disclosure | More defensible company setting | Verified suitability of company/application data | European operations versus global operations remains open | accepted |
| G3 | Address uncertain AI prices through scenarios or sensitivity analysis | Professor's concern about price changes | Findings do not depend on one future price forecast | Method not selected | proposed |

No goal ranking is assumed. Policy analysis, equilibrium optimization, and computing-asset management are not automatically included as current goals.

## Options

Approved screening: up to five European SaaS-oriented companies, strongest two inspected more deeply; 30 minutes elapsed and approximately 15,000 aggregate tokens including independent review. The bounded screen is complete; see [findings](artifacts/company-screening/report.md).
Selected company: **Albert Heijn**, by explicit team decision. This supersedes the earlier SaaS preference and provisional SAP/TeamViewer recommendations. Selected direction for feasibility: bakery demand forecasting, within-day baking and markdowns, treated as one workflow. The completed SaaS screen does not verify Albert Heijn data feasibility.
Candidate question: how do different forecasting and markdown configurations affect operating profit, food losses and lifecycle emissions in an Albert Heijn bakery workflow? Exact product/store scope and scenarios remain proposals.
Proposed comparison: conventional baseline, forecasting change only, markdown change only, combined. Detailed design not frozen.

Current evidence: [bakery input inventory](artifacts/bakery-feasibility/input-inventory.md). Public sources support the workflow and sector proxies; AH-specific demand, price response, forecast errors and unit costs remain unverified.
Feasibility contract: stages/step-1-contract.yaml v1, approved for screening only under AUTH-SCREEN-01. Proposal preparation contract: stages/proposal-prep-contract.yaml v1, approved under AUTH-PREP-01 for the bounded evidence work in prep/ and the two-page proposal; no model implementation is authorized.

## Team discussion and open decisions

Use [the consolidated discussion worksheet](team-discussion.md) as the single agenda for open choices. The user requested all decisions in one document instead of one-question-at-a-time initialization.

Current preference: multiple company-dependent AI scenarios, with autonomy and computing intensity as tentative dimensions. Activity breadth is now one service/workflow. Efficiency definition, proxy acceptance and later investigation budgets remain open. See the worksheet for choices and the decision log for accepted answers.

## Completion and shared records

Specific question: not frozen.
Evidence/review: [bakery source review](reviews/bakery-feasibility.md) verifies selected proxy-source claims; AH-specific quantitative feasibility remains unverified. Earlier company-screen review is historical.
Unresolved critical claims: whether Albert Heijn discloses adequate application-level financial, environmental, and AI-use data. Do not assume this is established.
Human decisions: see decisions.md. Next-stage execution is not authorized.
Authorization INIT-20261029 covered initialization; AUTH-SCREEN-01 additionally covered the completed bounded screen. D14 authorizes the subsequent bakery input-feasibility check; no numeric budget or implementation approval is inferred.
Coordinator/producer: root. Independent verifier: /root/verify_company_screen. Company selection is confirmed under D13; model implementation is not authorized.
Checks: source-based producer screening and independent critical-source review of SAP and TeamViewer; reserve candidates not independently reverified.
Resource use: estimates and reservations are recorded in screening-control.md; exact token/cost telemetry is unavailable.
Recipient requirements: course instructor and three-person team. Required outputs, formats and dates are established under D15 from the course guidelines; grading criteria beyond the point allocation and the listed required content remain open. User and coordinator own clarification.
