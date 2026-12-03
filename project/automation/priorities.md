> **What this file is for:** what the team as a whole is actually putting its time into, compared with what it says matters, and the order of open AI work that follows from it, kept by the priority-watcher agent (`.claude/agents/priority-watcher.md`) on demand, so drift toward AI-proposed work is visible to people. **New (2 Dec 2026, D101):** created by Reina's decision. Team level only, no per-person profiles; the agent runs only when a person asks. **First run (3 Dec, asked by Reina):** the 10 Dec report has owners on paper (schedule.md Block 4) but no outline, task or commit; the last three days went mostly to the talk, and new explorations keep being aimed at the report. No AI work order set yet (three questions for the team).

# Team priorities: stated and revealed

**How to run it:** ask any Claude Code session on this repo to "run the priority watcher". The session gives the agent the date, records the run here and on the board, and starts a fresh verifier if the agent changed `goals.md` or the order below.

## Current picture

*Run 1, 3 Dec 2026 (window 1 Nov to 3 Dec). E = evidence (count or file), I = inference.*

1. **The report (10 Dec) has stated owners but no started work.** E: `schedule.md` Block 4 gives each person report sections and a 9 Dec sign-off meeting. E: no report outline or draft in `cloud-forecasting/` or `cloud-forecasting/meetings/` (53 files; `submission/` holds only the proposal and the F1 metrics sheet); the sprint list (`meetings/sprint-2026-11-30.md`) ends at the 3 Dec talk and has no report task. E: 0 of 498 non-merge commit subjects (1 Nov to 3 Dec) are report writing; the 4 that say "report" are decisions about what gets reported (D84, D85), the S6 cross-check and the demand-shift proposal. E: items deferred "to the report": S3 cross-check, D99 (BurstGPT Chronos-2), D105 items 2–3, the demand-shift proposal.
2. **Attention by topic.** E (keyword classification of non-merge subjects, first match wins): November 358 commits: method and runs 158, workflow and records 76 (45 by keyword plus 31 board, ledger or hand-off commits), talk and check-in 43, carbon 24, data 18, report 3 (none writing), other 36. 1–3 Dec 140 commits: talk and deck 51, method and runs 45, records 30, data 10, carbon 2, report 1 (the proposal). I: reliability is low to moderate; "method" is inflated because decision IDs (D9x) match it, and many commits touch several topics.
3. **Who sets the agenda.** E: of 76 ledger rows, 67 were decided in one coordinator channel (37 "Reina", 27 "Reina for the team" variants, 3 other Reina rows), 5 by the team, 4 by other members (2 of them delegated to an AI, D98). The ledger cannot show discussion before a decision. I: decisions flow through one coordinator channel. This is a team pattern, not a judgment of anyone; open item #3 (confirm D52, since 12 Nov) is the oldest still waiting. E: D105, D106 and the demand-shift proposal all began as AI proposals, each after a person's question; D101 is the opposite case (0 of 3 recommendations followed).
4. **Engagement by category.** E: method and scope rows draw new ideas or changes (D87, D88, D96, D97, D101); presentation rows D103–D110 were followed, with people's own edits in D107–D110; 26 rows are "followed, no objection". I: the team cares most about method and the talk; whether quiet rows mean low priority or overload cannot be told.
5. **Stated against revealed.** The stated cut order (extensions first; `schedule.md`:20, repeated in `protocol.md` §8) predates D90; the v0.6 amendment sets none for F1. I: adding post-result explorations close to deadlines runs against "time before completeness" (goals.md, inferred).

## Order for AI work

*No order set (run 1).* Coordinators use the relay README's own order (step 4). Why: the main gap (no report plan) needs a decision by people about scope, not a reordering. Also, the open AI work after the talk is not yet listed anywhere I could check, and the demand-shift work is not approved.

The order covers open AI work only. It never overrides gates, dependencies, the protocol's time and result-viewing rules, the owner rule, an order a person has stated, or people's own tasks.

## Questions for the team

Questions also go to `decisions-waiting.md` as team items.

- **Q1 (report scope).** The report is due 10 Dec with no outline or task, while three explorations (D105 items 2–3, D106 follow-up, demand-shift) are aimed at it. (a) Outline and core sections first, explorations only after a draft exists; (b) run one exploration alongside the draft; (c) keep adding explorations, accepting a thinner core.
- **Q2 (cut order for F1).** The cut order (`schedule.md`:20, repeated in `protocol.md` §8) predates D90; v0.6 sets none for F1. (a) Reaffirm "explorations first to cut" for the report; (b) write a new F1 cut order; (c) no cut order.
- **Q3 (who decides).** 67 of 76 recorded decisions went through one channel. (a) Keep as is; (b) give each report section's owner the decisions in their area; (c) discuss at the 9 Dec sign-off.

## Run history

| Date (UTC) | Window read | Evidence base | Changes | Questions raised | Sub-agent tokens (measured) |
| --- | --- | --- | --- | --- | --- |
| 2026-12-03T18:50Z | 1 Nov – 3 Dec 2026 | 498 non-merge commits (537 total), 76 ledger rows, open waiting items #3, #5, #47, #51; schedule, sprint list, D100–D110, demand-shift proposal | Current picture written; one team inferred item added to goals.md (risk tolerance); no order set | Q1 report scope, Q2 F1 cut order, Q3 who decides | 67,658 (harness) |
