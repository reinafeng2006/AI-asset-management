# Decision log

| ID | Source | Decision | Status and effect |
| --- | --- | --- | --- |
| D01 | User: “we are gonna simulate an actual European company” | Move to a real European company and AI's financial/environmental effects | accepted; old synthetic U.S. company settings do not apply |
| D02 | User: “we need to first explore the effect seperately” | Assess effects separately; do not assume an equilibrium exists | accepted |
| D03 | User: “different levels of AI use i'd say” | Compare multiple AI-use levels, not only a binary comparison | accepted; specific meaning remains open |
| D04 | User's repository initialization request | Ask one unanswered question at a time; no substantive research before contract approval | accepted; INIT-20261029 |
| D05 | Earlier assistant shortlist | KLM / Ingka / Albert Heijn / Holcim | proposed; neither selected nor verified under the new contract |
| D06 | User: “use english”; request to make the repo English or use en/ | English-first team navigation, English project records, reuse existing en/ workflow | accepted; language/layout only; no research approval |

Layout revision D07 (2026-10-29): the user requested reorganization without repetition. Promote the existing English workflow into root paths, remove duplicate en/ files and the now-unneeded translation manifest, retain originals in Git history at 9bf701b. This supersedes D06's directory choice, not its English-language preference. Brief and contract v0.3 change references only; no research scope or budget is approved.

Current stage: Step 1, bakery workflow input audit complete; proposal stage planned under D15 and D16. Proxy tolerance and detailed scope remain pending.
Next action: approve proposal-prep-contract.yaml, then hold the group session using session-agenda.md and decide proxy tolerance, scope, baseline, markdown treatment and dataset go/no-go.
Language revision: brief and contract v0.2 translate v0.1 without approving scope or filling unresolved budget fields.
Repository changes in this language update are intended for GitHub sharing. Publication of the repository documents does not authorize substantive research or external course submission.


D08 — Team discussion, tentative preference: combine B (autonomy) and C (model complexity/computing intensity), depending on how the company can use AI more efficiently. Source: user’s latest response. Exact levels, application and meaning of efficiency remain open; no investigation authorization granted.

D09 — Team clarification: AI use and efficiency should be company-dependent; model multiple plausible possibilities. Neither fixed output nor fixed resources is selected. B+C remain tentative dimensions. Activity breadth remains undecided. This is a scope preference, not authorization for substantive investigation.

D10 — User requests all remaining decisions in one document for team discussion, superseding the one-question-at-a-time interaction preference for this project. Use project/team-discussion.md; no substantive research or new budget is authorized.

D11 — User prioritizes selecting the company first, then modeling only one service/workflow for tractability. Prefer European SaaS companies, strong potential AI use, and extensive public data disclosure. SaaS is a priority, not an explicit absolute exclusion of other companies. No company chosen; candidate investigation contract remains unapproved.


D12 — User authorizes the bounded company screen with “do research (preferably the company has actual digital reports that we can go through)”. STEP1-FEASIBILITY v1 and AUTH-SCREEN-01 cover five candidates, two deeper inspections and independent verification.

Screening result (not a team selection): report v1.1 provisionally favors SAP/internal support, with TeamViewer/session documentation as an alternative. Independent review of v1.0 supports decision-readiness, not quantitative feasibility; v1.1 applies the two precision edits and simplifies one reserve-company page locator. Final company choice and model design remain open. See artifacts/company-screening/report.md and reviews/company-screening.md.


D13 — User: “we've chosen albert heijn”. Albert Heijn is the selected company. This supersedes the earlier SaaS preference and assistant company recommendations; the one-workflow boundary and separate financial/environmental outcomes remain. No workflow, geography, baseline, AI scenarios or method is selected by this decision. Prior SAP/TeamViewer verification does not establish Albert Heijn data feasibility. This update records the decision; no new substantive research or implementation is performed.


D14 — User says “ok, proceed” following the bakery workflow assessment and proposed four-input feasibility check. Proceed with bakery forecasting/baking plus markdown as the workflow direction for feasibility; audit sales/surplus, discount response, forecast errors and product costs. Exact numerical scenarios, representative-store scale and proxy acceptance remain open. Current inventory: artifacts/bakery-feasibility/input-inventory.md. No full-model execution or separately approved numeric resource budget is asserted.


D15 — Course requirements established from `Project-Guidelines-26.pdf` (Sustainability and Computing, Chien, Autumn 2026; 450 points). Proposal of two pages due 6 November 2026 (100 points); check-in presentation 19 November (50); project presentation 3 December, 15 minutes with all members participating (150); final writeup in the ACM conference template, approximately 10 to 15 pages, due 10 December (150). The team submission of 23 October (50) precedes this record. This supersedes the brief's earlier statement that required formats and dates were unknown and closes worksheet items T01 and T23. Required proposal content, the red-team methodology question and the creativity question are recorded in proposal-requirements.md; dates are in schedule.md. Outstanding administrative check: confirm the 23 October submission was made and whether its stated focus matches the Albert Heijn direction selected under D13. Establishing deliverables does not authorize substantive research.

D16 — Proposal-stage work division and sequence adopted: three functional roles (A framework and integration, B data and method, C outcomes and accounting), assigned by fit rather than seniority; one shared parameter table whose rows are added by A and whose cells are filled by B and C; six named overlaps each with a single decider; and the order recorded in schedule.md. Two verdicts are individually owned and may be reached before the group session: the dataset go/no-go and whether markdown response is identifiable. Four items remain group decisions and must not be pre-decided alone: proxy tolerance (T07), scope, baseline and markdown treatment. The WUR bread loss rate must serve as either a calibration anchor or a validation target, not both. The preparation work itself is scoped in stages/proposal-prep-contract.yaml, which is **draft and unapproved**; neither AUTH-SCREEN-01 nor D14 extends to it.


Layout revision D17 (2026-10-29): the user asked for a cleaner organization in which the schedule and each person's job are immediately clear, and for no time estimates in the preparation instructions. `proposal-plan.md` and `pre-meeting-workflow.md` are dissolved into purpose-named records: `README.md` as the index, `schedule.md` for dates and the stage sequence, `roles.md` for the split and the deciders, `prep/role-a.md`, `prep/role-b.md` and `prep/role-c.md` for per-person instructions, `session-agenda.md` as the fill-in meeting record, and `proposal-requirements.md` for required content, the focus statement and the word budget. Per-step and per-role time estimates are removed from the preparation instructions; the meeting agenda keeps no clock either, and dates remain only in the schedule and the contract's budget fields. This is an organization and presentation change. It alters no decision, scope, deliverable or authorization, and the originals remain in Git history at c0f9886.
