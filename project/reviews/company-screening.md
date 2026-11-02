# Verification report: company screening

Stage and contract version: Step 1, STEP1-FEASIBILITY v1; AUTH-SCREEN-01.
Artifact paths and exact versions: `project/artifacts/step-1/company-screening/report.md`, v1.0 draft, 2026-10-29 (reviewed before producer repairs).
Producer: root.
Verifier: separate agent `/root/verify_company_screen`.
Independence and review limitations: did not author or edit the producer report. Directly reopened linked primary sources for decision-critical SAP and TeamViewer claims, reading relevant passages and footnotes. This is a bounded review, not an audit of whole reports. Three reserve candidates were checked for scope and evidence-label consistency only; their substantive claims were not independently reverified. No additional companies or model tests.
Cycle number: 1.

| Criterion | Check performed | Evidence or reproduction command | Verdict | Defect severity | Observable repair condition |
| --- | --- | --- | --- | --- | --- |
| C1: approved scope | Compared contract to report: five European SaaS-oriented companies, two deeper, one workflow each; no modeling | STEP1-FEASIBILITY v1 and report v1.0 | pass | None | None |
| C2-SAP: internal support application | Read January article's Real-World Impact and SAP Advantage sections and September article's support-delivery section | [January article](https://news.sap.com/2025/01/transforming-customer-support-ai/), paragraphs describing routing, internal workflow and aggregate calls; [September article](https://news.sap.com/2025/09/proactive-autonomous-seamless-ai-customer-support/), support engineers' assistants | pass | Minor wording precision | Prefer “not established as LLM inference calls” over categorical “not LLM calls”; retain customer-facing scenario-call qualifier |
| C2-SAP: digital financial and environmental data | Inspected actual HTML income statement, energy rows/footnotes, GHG comparability note | [Financial data](https://www.sap.com/integrated-reports/2025/en/datahub/financial-data.html), consolidated income statement; [energy](https://www.sap.com/integrated-reports/2025/en/datahub/environmental-data/energy-consumption.html), footnotes 2 and 6; [GHG](https://www.sap.com/integrated-reports/2025/en/datahub/environmental-data.html), introductory comparability note | pass | None | No corporate-total division into per-ticket energy is justified |
| C2-TeamViewer: deployment and locators | Read p.28 R&D text and pp.62–65 environmental text/tables | [Annual report](https://ir.teamviewer.com/media/document/bf2a9306-0db4-4709-824e-068b26284f99/assets/TeamViewer_Annual_Report_2025.pdf?disposition=inline), printed p.28 = zero-based PDF index 27; environmental printed pp.63–65 = indexes 62–64 | pass | None | None; 1E explanation additionally at printed p.62 |
| C2-TeamViewer: documentation workflow | Read factsheet overview, customer testimonials and feature descriptions | [Factsheet](https://teamviewer.scene7.com/is/content/teamviewergmbh/teamviewer/central-image-hub/pdf/en/teamviewer-ai-powered-session-insights-fact-sheet-en.pdf), printed pp.2–3 | pass | Minor precision | Identify indicative manual-time statement as a customer testimonial, rephrased for clarity, rather than an empirical average |
| C3: scope of financial/environmental benefits | Checked provider/customer distinction and limits on causal attribution | Report's SAP pathways and TeamViewer boundary paragraphs; supporting source texts above | pass | None | Keep labor capacity distinct from payroll savings and remote-work effects distinct from AI summary effects |
| Scientific feasibility: workflow-level costs, quality and energy | Inspected whether critical-source passages establish matched inputs | None of inspected passages establishes a matched dataset of all such quantities | not_verifiable | Scientific gap, candidly disclosed | Future evidence or bounded assumptions are needed; this is not a finding that no public evidence exists |

## Findings and source checks

SAP's January article reports more than 50 use cases and over one million average daily customer calls of AI support scenarios. It does not define that aggregate as tickets, resolutions, or backend inference counts. The September article explicitly discusses tools used by SAP support engineers. This supports the internal-workflow selection rationale, not observed efficiency magnitudes. The financial table separates service and software categories but supplies no ticket-workflow budget. Energy footnotes exclude hyperscale-service consumption from the organizational total and describe colocation reclassification; the GHG page warns about cross-year comparability. These cautions in the draft are justified.

TeamViewer's annual report confirms the cumulative adoption figures and launch date cited in the draft. The environmental tables and uncertainty discussion support the draft's acquisition-boundary and estimated-input caveats. Its factsheet supports the documentation workflow, but customer testimonials do not constitute a controlled benefit measurement. Thus the source-access claims pass while application-level effects remain unresolved.

## Challenger position

SAP is a defensible provisional choice if the team prefers benefits inside the modeled provider. It is not demonstrated to have the most complete workflow-level data. TeamViewer has a simpler product boundary but its customer productivity benefits cannot be booked as provider cost savings. The draft states both qualifications and makes selection conditional, so there is no blocking inference defect. A company-grounded scenario study and an empirical company-impact evaluation remain materially different projects.

Checks rerun after repairs: none at issuance; recommendations above are nonblocking precision edits. No automatic approval of changed substantive text.
Unresolved challenger objections: neither leader is yet shown ready for a company-calibrated quantitative model; strong corporate disclosure does not solve missing workflow evidence.
Resources used: approximately 5 minutes elapsed and approximately 4,000 tokens estimated for reviewer activity; exact aggregate token/cost telemetry unavailable. No paid data, execution, or downloads.
Progress since last cycle: initial critical-source verification completed; no major or critical defects found.
Decision-readiness verdict: **pass for presenting the bounded shortlist and its limitations**, within this review's two-candidate critical-source scope. This is not a verification pass for quantitative feasibility or a human company selection.
Evidence verification outcomes remain separate: source availability and reported statements checked above pass; causal effects and complete modeling inputs remain not_verifiable. Reserve candidates are producer-inspected, not independently reverified here.
Human-authorized exceptions: none asserted.
Next action: coordinator may apply precision edits and present options; user selects company/workflow and subsequent scope. No Step 2 or model implementation authorization follows from this review.

## Shared record references

Authorization IDs and covered versions/actions: AUTH-SCREEN-01; STEP1-FEASIBILITY v1; draft report v1.0 only.
Check IDs: C1, C2-SAP, C2-TeamViewer, C3 new and applicable; scientific-input feasibility remains applicable/not_verifiable.
Role assignments and independence: root producer; separate verifier above; no producer-report authorship by verifier.
Task launch reservations: parent assignment reserved up to eight minutes and approximately 4,000 estimated tokens inside shared budget; cumulative project accounting belongs to coordinator.
Unresolved items and human decisions: company selection, precise workflow, operational geography, measurement assumptions, and next-stage authority remain open.
