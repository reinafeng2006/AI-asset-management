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

Current stage: Step 1 closing. The question is decided (D25); the proposal draft is at ../cloud-forecasting/proposal.md.
Next action: team review of the proposal draft, submit 6 November with the team's OK of the exact version. Then redraft the Step 2–3 contract for the cloud study.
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


D18 — User: “approve the prep contract”. PROPOSAL-PREP revision 1 is approved under **AUTH-PREP-01**, superseding the draft status recorded in D16. Authorized: the bounded evidence work in prep/ and drafting the two-page proposal. Approved scope is exactly the contract's `scope_and_exclusions` — one dataset inspected against real sample rows with one naive chronological baseline permitted as a feasibility demonstration; retrieval of the Knox et al. field experiment through the university library; one bread emission factor with its lifecycle boundary, surplus destination categories, several real bread SKU prices and weights, and a documented or bounded bread gross margin; S1 read in full with company claims separated from established effects. Approved budget is approximately 180 minutes of combined human working time with 240 hard, approximately 20,000 estimated assistant tokens, one cross-review ring and one fix round; human hours are self-reported and token telemetry is estimated, not metered. Five acceptance criteria apply, including that no proposal section is drafted before session-agenda.md items 8 to 10 are answered. Explicitly **not** authorized: model building or training, paid data, dataset downloads beyond a sample, national extrapolation, scope beyond the bakery forecasting/baking/markdown workflow, any parameter value fixed by one person alone, and all work after the proposal. The four group decisions remain open and are not settled by this approval.


D19 — User: “大范围查数据的可得性” (broadly check data availability), after role A asked whether the data needed for scope options B and C was genuinely unavailable or had simply never been looked for. This extends AUTH-PREP-01 to a desk scan of public sources for store counts, market share, national bread volume, Albert Heijn food-waste totals and bread supply. No paid data; one 143 KB public PDF parsed locally; no other downloads. Result: artifacts/proposal/data-availability-scan.md. It corrects an earlier assistant statement that the audit had established B and C data as unobtainable — the audit had never checked it. Findings include Albert Heijn's own-operation food-waste totals (a denominator for the 815,000 kg claim), an unreconciled 2023→2024 discontinuity in those totals, measured bread-specific 2023 results, a documented conventional markdown policy (Brood van Gisteren) usable for C0, and evidence that in-store baking is likely bake-off of industrially supplied product. The national Albert Heijn bread volume remains unpublished; the order-of-magnitude band in the scan is derived, not found. No scope option is chosen by this record.


D20 — User asks for the data scan to be rebuilt around the project rather than the single scope decision, so later decisions including method formulation can cite it directly, and permits further fetching. Under the D19 extension: further desk research of public sources, and one further public PDF (the 1.7 MB Ahold Delhaize performance-review extract) parsed locally. Result: artifacts/data-availability.md v2.0, organized by workflow stage and parameter row, with a source ledger (S7–S27), datasets, method precedents, constraints for method formulation, open gaps and proposed rows P33–P34. It supersedes and replaces artifacts/proposal/data-availability-scan.md; decision content from that file now lives in session-agenda.md SC1–SC6. Access levels are recorded per source: most new evidence was seen through summaries or abstracts and is orientation-only under the project rules until read in full. No decision is made by this record.

D21 — 2026-11-02. Steven (role C), for the team: "We will stick with … just looking at the relationship between the forecasting accuracy to bread waste." The study narrows to the forecasting arm: a ladder of forecasting methods on real sales data, with waste and stockouts computed from a bake rule, and the computing energy of each method metered. Markdown (C2/C3) leaves the modeled scope after the role C verdict "No" on price response (accounting-inputs.md §8), and is discussed qualitatively. The proposal draft is at artifacts/proposal/proposal.md. Teammates should confirm or amend this entry; team name, member names and emails in the proposal header are still placeholders.


D22 — 2026-11-02. Reina: "we just switched our focus" and "update everything with reference to the latest proposal, including our stages, and restructure the artifacts. keep the proposal file untouched", then "make the structure simple and easy to read … yet data all included, just don't repeat too much". Effects:
- **D21 confirmed** by Reina as the team's focus. David's confirmation is not recorded.
- **2 November agenda answers.** Kept: #0 (team name THE CHILI, members, emails; the focus changed since 23 October). Superseded where they conflict with the proposal: #1 (question), #5 (example store), #12 (shopper price response), #19 and #23 (break-even AI cost). Reina's in-meeting idea of national scale is not in the proposal; it is listed as an optional illustration in proposal-requirements.md.
- **Work together.** The A/B/C role split is retired; roles.md and prep/ are archived.
- **Layout.** artifacts/ is grouped by stage: proposal/ (proposal.md, unchanged), inputs/ (accounting-inputs.md, data-availability.md), step-1/ (company screen, bakery audit, framework v0.1). Superseded process files moved to archive/ (session-agenda.md, roles.md, prep/, team-discussion.md, screening-control.md). artifacts/proposal/README.md removed. Links updated; nothing deleted from history.
- **Records rewritten** to match the proposal: README, brief v0.8, schedule v2.0 (with the plan by stage), proposal-requirements v2.0 (with the fix list).
- **Stages.** Step 2–3 contract drafted at stages/step-2-3-contract.yaml with a proposed budget. **Not approved.** Model training, energy metering and full dataset downloads remain unauthorized.
- **Open check on PROPOSAL-PREP.** Criterion C4 required agenda items 8–10 to be answered before drafting; the proposal was drafted after D21 made those items moot. This is for the team to accept as an exception; it is not a pass. C3 (WUR 5.2% used once) matches the draft — it is used only as a plausibility check — but this has not been independently checked.


D23 — 2026-11-02. Steven: proposed adding a second case rather than switching topics: keep bread and add cloud AI serving (forecast accuracy → idle-server energy, kWh against kWh) as a contrast case, with the same forecasting ladder and without the supplier/factory order extension. **Proposed, not adopted.** Edits are listed for team review in artifacts/proposal/proposal-v2-changes.md, with a full preview at proposal-v2.md. proposal.md stays v1.0.


D24 — 2026-11-03. Instructor feedback, as summarised by Reina: we need to make the study interesting, so adding the cloud AI case is necessary at this point; whether it meets his expectation of "interesting" is unclear. The project is expected to be complicated, so assuming parameters from reasonable external sources is acceptable, but more importantly the question should be framed so that such guesses are minimised. Effect: each assumption must name its source and be labelled. Reina proposed to David and Steven that each person brainstorms separately, starting from the cloud case, and pushes each idea with its key variables; folder and template at brainstorm/. D23 is still proposed, not adopted; David's confirmation is not recorded.


D25 — 2026-11-05. Reina, for the team: "we will formally use combination-b, we'll work on the project in a new folder directly below main". Adopted: [combination B](brainstorm/combination-b.md), cloud only and staged — at equal reliability on the Azure LLM Inference Trace 2024, compare three levers for cutting idle-server energy (forecaster size up to Chronos-Bolt; accurate vs cost-aware quantile goal; separate vs shared servers) and report each forecaster's headroom (energy saved ÷ its own energy) across cluster sizes and efficiency gains. Stage 1 (Steven's idea 4) is the guaranteed deliverable. Bread, Albert Heijn and the supplier question are dropped; this supersedes D21's and D23's bread case and the D01 preference for a European company as the case. Work moves to the new top-level folder `cloud-forecasting/`; `project/` is kept as history. Proposal draft at cloud-forecasting/proposal.md (v0.1), not yet approved by the team. The draft Step 2–3 contract (stages/step-2-3-contract.yaml) no longer matches and must be redrafted before any downloads beyond the checked traces, model runs or metering.


D26 — 2026-11-06. Reina: cut the proposal to two pages and move the schedule earlier, because AI-assisted modelling should be fast and the team wants slack in case something goes wrong mid-way. Effect: cloud-forecasting/proposal.md v0.5. Wording is shortened and one redundant sentence is removed; no numbers, options, runs, or success criteria change. New milestones: data and model ladder running 10 Nov; stage 1 complete 13 Nov; stage 2 complete 18 Nov, so the 19 Nov check-in shows stages 1–2; stage 3 by 23 Nov only if stage 2 is done by 18 Nov; 24–30 Nov kept as buffer, with results frozen 30 Nov; full report draft by 7 Dec. Course dates are unchanged. Page fit was checked with an assumed format (Letter, 1-inch margins, 11 pt Liberation Serif, single spacing); it fills two pages with no slack, and the real submission format is not confirmed. David and Steven have not yet confirmed v0.5 or the new dates. Related-work claims still need checking against full texts.

D27 — 2026-11-06. Related-work check for proposal v0.5, done by Claude from the full texts online (arXiv HTML and the Epoch page). This is one producer's check, not an independent verification.
- Latif et al. (arXiv 2412.08602, a training study on an 8×H100 HGX node): Table 1 lists "Idle Node", median 1.86 kW. **Confirmed.** The paper does not say explicitly that this is whole-node power, but the row sits with the other node-level rows.
- Google Gemini (arXiv 2508.15734): the 33× fall is per median Gemini Apps text prompt, May 2024–May 2025. **Confirmed.** Provisioned idle machines are 10% of the 0.24 Wh. The old wording, "a large part of energy use", **overstated** this and is replaced with the 10% figure.
- DynamoLLM (arXiv 2408.00741, HPCA 2025): it says static provisioning for peak load causes "heavy underutilization" and that idle power dominates at low load. It gives no single share figure and no per-server request rate in the text. The proposal wording is changed to match. The requests-per-server value is marked "to be confirmed".
- Epoch AI ("Leading ML hardware becomes 40% more energy-efficient each year", R. Rahman, 23 Oct 2024; FP16 FLOP/s per watt, doubling about every 2 years). **Confirmed.**
- ML.ENERGY: the leaderboard page did not render, so this is **not checked**.
- Change-of-focus sentence against the 23 Oct submission: **not checked**, because the submission text is not in the repo.

D28 — 2026-11-06. Merge. Steven's v0.5 (main, 02d873a: the two AI options defined, a no-AI hour-of-day control, 27 runs, and review-notes-steven.md) was written in parallel with Reina's v0.5 branch (D26–D27: two-page cut, earlier schedule, related-work fixes). They are merged as **cloud-forecasting/proposal.md v0.6**. Steven's content is kept in full. To fit two pages, it is shortened, and two lines were removed:
- the separate "starting point" item, now folded into the first rung of the model ladder;
- the critic line "Services can't always share servers", which remains a stated assumption of the sharing option.

With the assumed format (D26), the draft fits two pages with no slack. Steven's five open points in review-notes-steven.md are **not resolved** by this merge. Epoch's 40% figure is now checked in full (D27). The team has not yet approved v0.6.

D29 — 2026-11-06, 7:52 pm. Reina: "改". Proposal v0.7 applies the results of Steven's data checks (data-review-checklist.md, items 1, 3, 6, 7 and 15). Changes:
- **Chronos-Bolt** cannot output a 99% quantile; it outputs 0.1–0.9 only (item 1). The smarter-goal version is now its 90% output plus a small tuned margin (Steven's option a).
- **BurstGPT dropped** as training data: about 170× smaller than Azure chat, burstier, and mostly API traffic (item 6). Models now train on the earlier Azure days; margins are tuned on earlier days and tested on later ones (A5 and A6 defaults).
- **Lead time:** decisions are made 10 min ahead, citing SageServe; 5 and 15 min are checks (A2 default, item 15).
- The **backup plan** no longer relies on BurstGPT.
- To keep two pages: shorter wording and table labels, and the inventory-management clause in related work is cut.

The A2, A5 and A6 choices and Chronos option (a) are Claude's recommended defaults, written in at Reina's request. Steven and David have not confirmed them. Still open before submission: item 2 (the 23 Oct focus sentence) and item 4 (an independent re-check of the related-work numbers). David's freed-capacity issue (spare server-hours vs saved electricity) is not yet reflected in the proposal.

D30 — 2026-11-06. Reina: add the generalisation assessment to the kickoff brief, then change the proposal. Proposal v0.8 scope: one provider's real demand (Azure chat and coding), varying service type, lead time, capacity and fleet size. Smaller providers are simulated by randomly subsampling Azure requests.
- **Not claimed:** generalisation to other companies' demand. All checked data is Microsoft-related.
- **Optional later:** BurstGPT as a small-provider check; Mooncake as a second company, only after inspection and team approval.
- **Proposal changes:** headroom sentence (subsampling) and the conclusions sentence; still two pages in the assumed format.

Steven and David have not yet confirmed this; it is kickoff item 3.

D31 — 2026-11-06. Reina: write David's issue into the proposal, and leave out the 23 Oct sentence because the professor already knows about the change of focus from several discussions. Proposal v0.9:
- §2.3 now says results are reported as spare server-hours. These count as saved electricity only if spare servers are switched off, which we assume; if spare servers are lent to other work, the result is freed capacity instead.
- Headroom is stated under the switch-off assumption.
- The change-of-focus paragraph is removed. Checklist item 2 is closed as not needed.

Still two pages in the assumed format. David's fuller reporting proposal (B1/B2, a capacity-freed outcome, counterfactual) goes into definitions.md for the protocol. The team has not yet approved v0.9.

D32 — 2026-11-06. Independent re-check of the related-work claims (checklist items 4–5) by a fresh subagent session that did not see earlier findings: all six claims are supported by the full texts. Reina approved applying the suggested wording fixes. Proposal v0.10:
- **Latif:** an idle 8×H100 *node* in a *training* study.
- **Google:** "about 10%" per median text prompt, cited as Elsworth et al. 2025; the 33× drop dated May 2024 to May 2025.
- **DynamoLLM:** "instances / resources", not GPUs.
- **Epoch AI (2024):** "ML hardware" and "energy efficiency".
- **SageServe:** 10 min is the time to *redeploy a model* (a simulation setting), not server start-up; cited as Jaiswal et al. 2025.

Still open: whether Epoch's 40% is still current (a later 3-year-doubling figure was seen but not opened), and the reference list format at finalisation.

D33 — 2026-11-06. Team, in discussion (via Reina): variation across companies "really makes sense": each company's demand structure differs, so the conclusions may change. Reina approved option A: change the proposal, and search for and check non-Microsoft traces (descriptive only).

**Trace results** (cloud-forecasting/other-traces.md):
- **Alibaba ServeGen:** 14 days of 10-min request rates per client; the only usable candidate. Its demand is less regular from day to day and more volatile than Azure's.
- **Mooncake:** about one hour only, so unusable for training forecasters.
- **FineServe and Chutes:** unchecked.

**Proposal v0.11:**
- The research question adds "does the answer change with the demand structure?"
- §2.1 adds Alibaba ServeGen and BurstGPT as other demand structures.
- §2.3 adds step 4: the same pipeline on five demand series, with methods fixed and data-forced adjustments fixed in advance.
- Success criterion (4), stage 3 and Fig. 5 are added, and the conclusions sentence is widened.

Not independently verified (checklist item 16). The team has not approved v0.11.

D34 — 2026-11-06. Reina: "用 Chronos-2，ARIMA 也加进去". Proposal v0.12:
- **Chronos-2** replaces Chronos-Bolt as the large model. Its config lists a 0.99 quantile, so the smarter-goal version uses its 99% output directly.
- **ARIMA** is added to the ladder as a reference for industry practice; SageServe uses hourly ARIMA for Office 365. ARIMA predicts the exact number with a fixed margin and has no smarter-goal version.
- **Runs:** 3 series × 10 versions = **30** (6 exact-number models + 3 smarter-goal + 1 no-AI control).
- **Backup:** if Chronos-2 cannot be run or measured, use Chronos-Bolt (0.9 output + tuned margin) or the neural network.

Not yet checked: Chronos-2's size, speed and energy on our hardware (forecasting-tools.md). combination-b.md still says 24 runs and is now out of date.

D35 — 2026-11-06. Reina: "做". She applied all eight review fixes to the proposal (v0.13) and saved the formal workflow as cloud-forecasting/workflow.md.

**Fixes 1–2 (the experiment could not run without them):**
1. The baseline and the no-AI control become "copy yesterday", because one week of data has no "last week".
2. Reliability is checked at 1-minute resolution, while decisions stay every 5 minutes, and test days rotate. For a 7-day series this gives 3 test days, so 1% ≈ 43 short minutes.

**Fixes 3–8:**
3. The proposal now counts 30 core runs; other demand structures are extra and may use the buffer week.
4. Three outside settings (idle power, tokens per server, lead time) instead of "two".
5. Capacity must come from the same hardware as idle power.
6. SageServe is added to related work.
7. Forecaster electricity is measured where hardware allows, otherwise labelled as estimated.
8. A critic line on the missing reactive layer.

The team has not yet approved this.

D36 — 2026-11-06. Reina: run both rolling designs, with option A as the main result. The rolling split uses a minimum of 2 training days, giving four folds per 7-day series (test days 4–7) and two folds for the 5-day shared pool.
- **Main result:** all folds.
- **Pre-declared check:** drop fold 1, which has only 2 training days. If the ranking changes, report that very little data changes the answer.

Both summaries come from the same runs. The core is now 100 fits. This also corrects workflow.md, which said the pool had 2 folds under a 3-day minimum; that design gives only 1.

D37 — 2026-11-06. Reina: "按照这个 finalize 我们的proposal". Proposal **v1.0 (final candidate)**, from v0.13 + D36:
- **Removed:** the draft banner. Its version history lives in this log (D26–D36) and in git.
- **Added:** a references list of 9 entries. Authors and IDs were checked by search: Chronos-2 arXiv 2510.15821; ML.ENERGY arXiv 2505.06371; ServeGen arXiv 2505.09999, Xiang et al.; the others as re-checked in D32. Inline citations were added for the datasets and tools.
- **Tightened:** wording throughout, with no change in content. The milestone table became one line. "Periods short" became "short minutes".

Layout uses the assumed format (Letter, 1-inch margins, 11 pt Liberation Serif, single spacing): the body fills two pages, and the references are on page 3. The real format is unconfirmed, as is whether references count toward the two pages.

Submission files: cloud-forecasting/submission/THE-CHILI-proposal.pdf and .docx. **Not yet approved by Steven and David; not submitted.** Submitting needs the team's explicit OK on this exact version.

D38 — 2026-11-06. Reina asked to read the comments in a Google Doc and revise. The doc (docs.google.com/document/d/1rJT1OVD…) needs a sign-in, and this session has no Google Drive connector, so **the comments are not yet read or addressed**. Done meanwhile, as Reina asked: the references were condensed so the whole proposal, references included, fits two pages in the assumed format.
- **Citations:** numbered inline [1]–[9] instead of author–year.
- **References:** one compact paragraph.
- **Tightening:** table labels and a few sentence ends shortened. "Not Microsoft's actual waste" was cut from the conclusions line; the scope limit "traffic like that tested" and the switch-off caveat in §2.3 remain.

The submission PDF and DOCX are updated. Still not approved by Steven and David, and not submitted.

D39 — 2026-11-06. Reina: read David's comments (on the D37 version, uploaded as a .docx) and revise as needed. All six were addressed in proposal.md (v1.1):
- **#0, units and rounding.** Servers on = ⌈(forecast tokens + margin) ÷ (benchmark tokens/s × 300 s)⌉. The margin is added to demand, in tokens. *Spare* means whole idle servers: servers on − ⌈actual ÷ capacity⌉. This settles **B1** provisionally as whole servers.
- **#1, reliability.** A margin tuned on one day cannot guarantee ≤1% on unseen days. The text now says margins are tuned *toward* 1% short minutes on the tuning day; the achieved rate on test days is reported; and electricity is compared at *comparable* reliability, also in the research question and §2.5. Minute evaluation: servers are fixed for each 5-min interval, and a minute is short if its demand exceeds 60 s × capacity of the servers on.
- **#2, pooling window.** Sharing and separate servers are compared on the same test days (15–16 May), using prior data only.
- **#3, headroom.** Headroom is now *incremental*: extra idle electricity saved ÷ extra forecasting electricity, both relative to the named baseline (copy yesterday + fixed margin) and per test day (one daily retraining plus that day's forecasts), under the switch-off assumption. This settles **B4/B5** provisionally.
- **#4, run count.** "30 core runs" becomes "30 core configurations", and the text notes that test days, lead times and fleet sampling multiply the runs. Demand structures are marked as an **extension**. Stage 1 is the minimum deliverable. Stop rule: stage 3 only if stage 2 is done by 18 Nov; extensions only if stage 3 is done by 23 Nov; anything unfinished on 30 Nov is dropped and reported.
- **#5, page policy.** References now fit inside two pages (D38), so the proposal complies either way. Confirming the policy with the instructor is still advisable.

To stay at two pages, other wording was tightened; the critic lines and the Chronos-2 backup were shortened, and no content was removed. Not yet re-reviewed by David; not approved by the team; not submitted.

D40 — 2026-11-06. Reina: remove "What a critic would say"; use the space for the required sections, especially project value; add to the creativity section the idea of a forecast-management method (a supervisor model, or step-by-step instructions for managers, depending on the conclusion); make the format more reader-friendly; and produce DOC, PDF and LaTeX versions. Proposal **v1.2**:
- **Removed:** the critic paragraph.
- **§1:** the three options as bullets; research questions numbered RQ1–RQ3, with RQ3 marked as an extension.
- **§2.3:** step 1 split into Decision / Shortage / Waste / Fair comparison.
- **§2.4:** three bullets, including the new **forecast-management method**: a supervisor model that picks forecaster and margin, or step-by-step guidance for managers, depending on findings.
- **§2.5:** split into Success and Value; value is stated for providers, for sustainability accounting and for managers.
- **§2.6:** bullets, and the management method is added to the extensions.
- **References:** shortened further (titles dropped for arXiv entries).
- **Formats:** LaTeX source (submission/THE-CHILI-proposal.tex) compiled with tectonic to the submission PDF: 2 pages, references included, 0.9-inch margins (changed from the assumed 1 inch to fit), 11 pt Times. The DOCX is built from proposal.md and is also 2 pages in LibreOffice.

No new analysis or claims beyond the management-method idea, which is stated as conditional on the findings. Not yet approved by Steven and David; not submitted.

D41 — 2026-11-06. Reina: make the phrasing less abstract, with more full sentences. Proposal **v1.3**: the whole text is rewritten in plain full sentences, in LaTeX first. proposal.md is regenerated from the LaTeX with pandoc, and the DOCX is built from it.
- §2.3 now has five numbered steps: simulate, compare fairly, test the options, decide whether a bigger model is worth it, extension.
- §2.4–§2.7 are prose paragraphs.

To stay within two pages, some details now appear only in the protocol documents (workflow.md, definitions.md):
- the exact rounding formula, now described in words;
- the check that drops fold 1;
- the "7 Dec full draft" milestone;
- the half/double sensitivity mention under "why it is possible", which remains in the data table.

No new claims. PDF (tectonic) and DOCX (LibreOffice) are both 2 pages, references included. Not yet approved by Steven and David; not submitted.

D42 — 2026-11-06. Reina: "this would be the final version". Proposal **v1.3** (commit b2b48e5; cloud-forecasting/submission/THE-CHILI-proposal.pdf, .docx and .tex) is the team's final proposal. Whether and when it was submitted to the course is not recorded here. Next: plan the schedule from proposal to final report.

D43 — 2026-11-06. Reina asked for a first schedule: hard deadlines with deliverables and task order per milestone; a work split with clear boundaries and no names, where each person handles a different topic with concrete deliverables and formats (not forced where splitting is inefficient); and suggested meeting times. Draft written: cloud-forecasting/schedule.md.
- **Blocks:** five large blocks (protocol and setup 7–10 Nov; core experiments 11–18 Nov; full grid, variations and extensions 19–30 Nov; presentation 1–3 Dec; report 4–10 Dec).
- **Modules:** three per block, linked only through interfaces frozen on 10 Nov.
- **Review:** cross-review between modules.
- **Deadlines and cut order:** latest-start dates and a pre-declared cut order.
- **Meetings:** 14 meetings, 7 of them gates.

Team reaction (via Reina): prefers large blocks of time and per-person modules rather than everything together. This would replace the "everything together" preference in AGENTS.md for execution work **once the team approves the schedule**. Not yet approved. The machine choice is still open.

D44 — 2026-11-06. Reina: assume everyone works with AI and can finish several tasks in one sitting. Keep only truly hard deadlines, those fixed by data fetching or by model run order and compute time; at most 4 before 19 Nov; drop perfectionist detail; blocks are fine. schedule.md v2:
- **Hard deadlines before 19 Nov (3):** H1 10 Nov inputs and protocol frozen; H2 14 Nov long jobs started and statistical/ML done on chat; H3 18 Nov Stages 1–2 complete.
- **After 19 Nov:** H4 23 Nov Stage 3 (stop rule) and H5 30 Nov results frozen, plus the course dates (19 Nov, 3 Dec, 10 Dec).
- **Simplified:** four blocks with one module per person; short interfaces; 7 meetings. Dropped: per-task ordering, daily status file, soft internal deadlines (13 Nov, 1 Dec, 7 Dec), detailed review matrix.

Still a draft for team approval; the machine choice is still open.

D45 — 2026-11-06. Reina: hold a meeting on each hard-deadline date to align the level of detail. schedule.md v2.1 adds alignment meetings on H1 10 Nov, H2 14 Nov (new), H3 18 Nov, H4 23 Nov and H5 30 Nov. Each meeting uses the same standard check: units and definitions, interface formats, one fold end to end per module, and go / no-go with the cut order. There are 8 meetings in total. Still a draft for team approval.

D46 — 2026-11-06. Reina approved schedule v2.1 ("ok, perfect") and asked for a very brief start-up instruction document per Block 1 role, for each person's AI to read. Written in cloud-forecasting/block1/:
- **README.md:** shared rules. Own files only; one branch per role; proposed decisions go in notes files and M3 collects them; units; no fabrication; only two small model runs, each after kickoff approval.
- **M1-data-simulator.md**, **M2-parameters-measurement.md**, **M3-protocol-contract.md:** each gives ownership, what the role does not decide, tasks in order, deliverables and "done when".

Fold test days (from D36): chat 15–18 May, coding 13–16 May, pool 15–16 May. Module-to-person assignment is still open (kickoff, 7 Nov).

D47 — 2026-11-06. Reina: move useless or outdated files into an archive folder. New top-level `archive/` (index: archive/README.md):
- **bread-albert-heijn/:** the former project/artifacts, reviews, brief, proposal-requirements, schedule, sources.json, stages (proposal-prep, Step 1 and the bread Step 2–3 draft) and project/archive (renamed process-files).
- **cloud-proposal-prep/:** kickoff-meeting.md and review-notes-steven.md.

Files were moved with `git mv`, so history is preserved, and 33 relative links were rewritten; a link check finds 0 broken links. The root, project and cloud-forecasting READMEs are updated. The M3 block-1 doc now says to write a new Step 2–3 contract rather than redraft the archived one.

Kept live: project/decisions.md, project/brainstorm/, docs/, templates/, and everything else in cloud-forecasting/.

D48 — 2026-11-07. Reina: assign the CS student to David and the economics student to Steven, subdivide so that Reina also takes CS/ML work, and state every dependency between people's files so nobody does wasted work or gets stuck.

**Assignment:**
- **David:** data, simulator, environment and runner; ML models; full grid and sharing.
- **Steven:** parameters and energy-accounting rules; statistical models; variations.
- **Reina:** interfaces, protocol and contract; Chronos-2 from the Block 1 trial on; headroom; extensions and the management method.

The Chronos-2 trial moves from M2 to Reina, `requirements.txt` from M2 to David, and Steven gains the energy-accounting rules plus evidence for B3 and C3.

**Updated files:**
- block1/README.md now has a hand-off table: what, from → to, needed by, fallback.
- The three role docs each list "You need" and "Others need from you".
- schedule.md v3 has who-does-what per block, a code and file owner table, and a hand-off table for Blocks 2–3.
- AGENTS.md: the interaction preference now points to cloud-forecasting/README.md, and execution work is split by person with cross-review. This replaces "everything together".

The machine choice is still open (kickoff).

D49 — 2026-11-07. Reina: "我们直接用colab吧". Every model run whose energy we report runs on **Google Colab with a GPU**, so that all energy numbers come from the same machine. Code may be written and debugged anywhere.
- **Measured vs estimated:** NVML gives measured GPU power; CodeCarbon's CPU and RAM figures are estimates.
- **GPU type:** each energy log records the GPU type Colab assigns. Comparisons use runs on the same type.
- **Updated files:** the block1 docs (README machine note; M2 task 1 changed from a machine comparison to a Colab measurement check; M3's Chronos-2 trial on Colab) and schedule.md.
- **Risk:** sessions time out, so long runs must save outputs as they go. Re-check after Reina's Chronos-2 trial whether free Colab is fast enough for H2.

D50 — 2026-11-11 (recorded 23:26 UTC). **Chronos-2 feasibility trial on Colab approved by the team.** Reina reported that David and Steven agreed in the team chat; the chat itself is not in the repo.
- **Scope:** `src/trials/chronos2_trial.py` at commit `7e47507`; chat fold 1 tune day (14 May) only; the script refuses test days; 3 repeats; Colab T4 GPU (the same type as Steven's energy check).
- **Budget:** about 10 Colab minutes. One retry of the unchanged command is allowed after a disconnect.
- **Output:** feasibility only (run time, memory, energy method), not a result (protocol §6). Written to `results/trials/`.
- **Runner:** Reina.
- **Not covered:** this does not approve the earlier Block 1 CPU runs (H1 item D-AP2), Phase A, or any test-day output.
- H1 meeting outcomes will be recorded as D51–D53.

D51 — 2026-11-12. **H1 meeting: the team adopts the automated relay** (Reina, for the team). It replaces the hand-run round-robin review after rounds 1 (Steven's AI) and 2 (David's AI).
- **How it works:** one person's AI at a time coordinates fixer and fresh verifier agents. People decide only `decide` issues, listed in `project/automation/decisions-waiting.md`.
- **Process and files:** `project/automation/` (README v0.1, relay prompt, state, digest, `check_all.py`); board AI-27.
- **File ownership:** fixers may fix `auto` issues in anyone's file; owners see every change in the leg log.
- **Defaults in force until the team sets others:** 400k sub-agent tokens per leg; a cheaper model for mechanical fixes and the strongest for checking `notify` fixes and writing decision options.
- **Not decided here:** the other H1 items, recorded as D52–D53 when decided.

D52 — 2026-11-12 (recorded 2026-11-12T02:34:48Z). **H1 meeting: method and input decisions.** Reina chose at the meeting, one item at a time, from the options in `project/automation/decisions-waiting.md` and the checklist page. Each choice was the AI-recommended option. David and Steven are asked to confirm or object; an objection becomes a recorded amendment.
- **Phase A (R20):** staged start. Steven writes copy-yesterday first; the chat fold-1 test batch then runs with copy-yesterday, LightGBM, the NN and Chronos-2. ETS/ARIMA join once written.
- **Demand measure (A1, D-M1, R01; resolves R19):** weighted, 0.47 × input + output. Input-only and output-only are checks. `data/processed` is rebuilt for it before any forecast.
- **ETS/ARIMA season (R21):** subtract an hour-of-day profile computed from the training days, fit non-seasonal ETS/ARIMA to the rest, add the profile back. The same in every fold.
- **LightGBM/NN design (R23):** David's design in `ml.py` is approved. A 99% version takes its point forecast from its exact twin's saved file, so no model is fitted twice.
- **File formats (D-IN5, R03):** all three of Steven's changes are accepted (component column, separate tune phase, weighted capacity).
- **Device (R06, T34):** copy-yesterday, the control, ETS, ARIMA and LightGBM on CPU; the NN and Chronos-2 on GPU; all on the same Colab T4 runtime.
- **Counting waste (D-M10):** whole spare servers are the headline; fractional unused capacity is a check.
- **Reliability band (D-M4):** set from a pre-test check (tune 13 May, measure 14 May) before any test-day result is read. Fallback 0.75–1.5%.
- **Winner rule (D-M5):** lower total AND lower on at least 3 of 4 days (2 of 2 for the pool), otherwise inconclusive. The same rule applies to headroom > 1.
- **"Add up" (D-M2, C1):** the interaction number plus its 2×2 table, against copy-yesterday on separate servers.
- **"AI more efficient" (D-M3, C3):** only forecaster energy is divided by 2 and 10, with a note that scaling idle power too cancels out.
- **New observations (D-M6, T2/T4):** fit once, then filter forward.
- **Margin and control (D-M7):** the proposed rule in interfaces §6, with David's always-feasible search.
- **Development data (D-M9):** no test-day metric before a model's settings are committed.
- **Capacity variations (Block 3, T40):** a 5-point grid (×2, ×1, ½, ¼, 1/10), with the margin re-tuned at each.
- **Company traces (Block 3, R35):** the same three setups (H100 TP2 / H100 TP8 / H200 TP4) for every trace.
- **Inputs (D-IN1–D-IN4):** Steven's parameters and energy rules and David's data, folds and simulator are accepted. Capacity and w stay labelled "estimate" with their ranges; the ML.ENERGY latency-factor source has been read only by AI.
- **Minor items:** all 13 pass.
- **Block 1 runs (D-AP2):** approved after the fact, as feasibility checks only.
- **Test-day exposure (D-AP1), Reina's side:** only run times were seen, no forecast values or accuracy numbers. David's part (the copy-yesterday check) is still to be answered.
- **Not yet decided:**
  - approval of the protocol and interfaces on an exact commit, and the contract for Phase A only (D-AP3–D-AP6), all after these choices are written into the documents;
  - go/no-go;
  - field-log consent (D-P5, David and Steven);
  - D-P items that the relay (D51) has replaced are marked so.

D53 — 2026-11-12. **Relay v0.2: decisions go to whoever can answer for them, and the boundary is learned in practice** (Reina, confirmed for the team; David and Steven asked to confirm).
- **Why (Reina):** people and AIs never share the same level of detail. People cannot answer for consistency choices they cannot judge, and pushing those to people wastes time without adding responsibility. Which decisions belong to people should be learned from where people follow the AI, object or bring new ideas.
- **Rules** (project/automation/README.md v0.2):
  - **Three levels:** (1) AI decides and fixes; (2) AI decides, and one owner is informed and may veto within 48 h or before the next gate; (3) people decide.
  - **Routing:** level-3 items go to the one person whose expertise covers them (David: data, code, ML; Steven: parameters, energy, statistical models; Reina: method, interpretation, workflow; the team for goals, scope, conclusions and budget).
  - **Approvals:** documents that only implement approved decisions pass on an independent verifier plus check_all; people keep go/no-go, Phase B, interpretation and final claims.
- **Learning:**
  - a decision ledger (`project/automation/decision-ledger.csv`, backfilled with D52's 20 rows: 19 of 19 recommendations followed, none blind);
  - `goals.md`;
  - a separate workflow-analyst agent at each gate (or after 10 new ledger rows), about 80k tokens, writing proposals only to `workflow-proposals.md`;
  - blind checks to tell agreement from rubber-stamping.
- **Applied at once (P01):**
  - #9 (headroom across folds) is level 1: the total rule, as D52 says "the same rule applies to headroom > 1"; the relay corrects protocol.md:104 (R39).
  - #10 is level 1: D52's "all 13 minor items" is correct; the list was D-m1 to D-m14 without D-m6 (R52 closed).
  - #8 is level 2: Alibaba demand uses the weighted form, superseding D-m14; Reina may veto (R50).
- **Numbering:** approvals and go/no-go, earlier planned as D53, will be D54.

D54 — 2026-11-12. **The workflow analyst may change rules, not only propose; the fixer's model is chosen per batch** (Reina; David and Steven asked to confirm).
- **Why (Reina):** the analyst exists to keep the workflow improving, so it may abolish rules that no longer help. For safety, every old version is archived for a week so it can be retrieved if something goes wrong.
- **Rule changes:**
  - The analyst may change or abolish any workflow rule except five that only people change: (1) the level-3 list, where the analyst may lower but not raise a leg budget; (2) independence, meaning no self-verification and a verifier that cannot edit; (3) research integrity, meaning the time rules and the result-viewing rule; (4) the change procedure and archive rule; (5) the analyst's own file.
  - **Procedure:** archive each changed file to `project/automation/archive/<date>/`; one logged change at a time, with evidence, effect, risk and roll-back in `workflow-proposals.md`; a fresh verifier checks consistency and authority; Reina, as workflow owner, is notified and may roll back at any time.
  - **Retention:** archives are deleted after 7 days; git history keeps every version.
- **Fixer model:** sonnet for `check_all.py` failures and wording with the exact text given. Opus for code changes, repairs of reopened issues, text that must state what the code does, and anything reopened once. The model is recorded per batch, so the analyst can tune the rule. Evidence: sonnet on wording verified 4 of 4 (leg 1); sonnet writing D52 into the documents needed 13 corrections and mis-placed two citations (leg 3).
- **Files:** `project/automation/README.md` (sections "Changing the rules" and "Which model the fixer uses"); `agents/workflow-analyst.md`, `agents/fixer.md` (drafts, still not active); `archive/README.md`; `check_all.py` (archive-age check).
- **Numbering:** approvals and go/no-go will be D55.

D55 — 2026-11-12. **The three relay roles are active Claude Code agents** (Reina; David and Steven asked to confirm).
- **What:** `fixer`, `verifier` and `workflow-analyst` moved from the drafts folder to `.claude/agents/`, the only copy, so drafts and active files cannot drift apart. Every Claude Code session on `h1-review` (and on `main` after the merge) loads them at start.
- **Limits:**
  - the verifier has no edit tools;
  - the fixer edits only the files it is given, and its model is chosen per batch (D54);
  - the analyst may change workflow rules except the five people-only rules (D54).
- **Process:** the relay prompt and README now start the agents by name. `project/automation/agents/README.md` explains them, and `check_all.py` validates their frontmatter.
- **Numbering:** decision numbers are no longer reserved in advance. Approvals and go/no-go will take the next free number when they happen.

D56 — 2026-11-12. **Results are read as net energy saving first, then headroom; both are computed** (Reina, method owner; David and Steven asked to confirm).
- **Why (Reina):** the three options should be compared by what is saved after the forecaster's own electricity, so the net saving comes first. Headroom (saved ÷ extra) stays, because the study looked at it to avoid a dull "the bigger forecaster always wins": the ratio shows by how much, and where it stops paying. Adding one number costs little.
- **Order for every comparison:**
  1. net energy saving under the switch-off assumption = idle kWh saved against copy-yesterday − extra forecaster kWh;
  2. headroom = saved ÷ extra, with the break-even point across the capacity grid;
  3. spare server-hours, which do not depend on the switch-off assumption.

  The winner rule (D52) applies to the net saving.
- **To implement (R53, level 1):**
  - `src/headroom.py` adds a `net_saved_kwh` column (per efficiency scale and energy basis);
  - interfaces §8;
  - protocol §5 (the order above).
- **Model specification:** `cloud-forecasting/models.md` is created as the single model specification, checked against the code by `check_all.py` (Reina's request, same day).
