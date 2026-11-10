> **What this file is for:** the one place where everyone sees, at the same level of detail, where the project stands, every important decision an AI made or proposed (in plain language, with the question it may raise at the presentation), and every task with its owner, executor, authority level and checker. **New (10 Nov 2026):** added the "Where we are" summary and the "AI decisions you need to know" list (AI-01 to AI-14, all still proposed), because AI-to-human handoffs were not reaching people clearly. The H1 inputs from David and Steven are not yet visible in git.

# Task board

**Page view:** https://claude.ai/artifact/WoXhAJ4m3YKEX7CnjrXHnH, a read-only snapshot of this file. This file is the source of truth. The page is republished when the file changes.

**Draft.** Proposed in `cloud-forecasting/notes/multi-agent-workflow.md` and not yet approved by the team. Until it is, it is Reina's tracking sheet.

## Rules

- **Writing the board.** The coordinator (Reina for Block 1) keeps the board. Anyone may update the `status` and `evidence` of their own tasks. Effort columns for David and Steven are filled only after they agree (`workflow-field-log.md`, "Consent").
- **Done.** A task is **done** only when its verifier has passed it. Until then the producer may only set `submitted`.
- **Status values:**
  - `todo`;
  - `doing`;
  - `blocked (by Tx)`;
  - `submitted (commit)`;
  - `done (check id / note)`;
  - `cut (decision id)`.
- **Executor:**
  - `H` = human;
  - `AI` = AI agent;
  - `H+AI` = human directing their AI;
  - `CI` = automatic check.
- **Authority** (proposal §4):
  - `A` = team or human decides;
  - `B` = coordinator or verifier agent within approved rules;
  - `C` = producer acting alone, logged.
- **Effort** = time and tokens, labelled `m` (measured, with source), `e` (estimated) or `–` (unavailable or not recorded).

## Where we are (plain language; every AI session updates this before it ends)

*Last updated: 10 Nov 2026, by Reina's AI session. H1 day.*

- **Stage.** The research question is final (proposal v1.3). We are at the end of **Step 2: writing the experiment rulebook**. No experiment has started; the only runs so far are two small feasibility checks.
- **Today's goal (H1).** Freeze the rulebook (protocol), the file formats (interfaces) and the work contract, then decide whether Block 2 can start tomorrow.
- **Ready:**
  - the rulebook draft (protocol v0.2);
  - the file formats (interfaces v0.3);
  - the contract (v0.2, test batch first);
  - the Chronos-2 code (tested on CPU only);
  - an independent review of all of these, which found 8 serious gaps. 6 are fixed; the fixes are proposals for the team to approve.
- **Not ready:**
  - Steven's parameter values and energy-measurement rules;
  - David's processed data, simulator and package list.

  None of these is visible on GitHub yet. Without them no experiment can start.
- **Next three steps:**
  1. H1 meeting: decide 40 items ([checklist page](https://claude.ai/artifact/S9KGvD9GMLGEoCDKok4Gsy)).
  2. If go: a test batch on chat fold 1 by 12 Nov.
  3. If the test batch passes: a team decision to run folds 2–4.
- **Biggest risk.** If the missing inputs slip past 11 Nov, Block 2 starts late and the cut order may apply (extensions → variations → neural network → fold 1).

## AI decisions you need to know

**What goes here.** Every choice an AI made or proposed that does either of these:
- changes the project's progress or direction;
- is part of the research method, or could be asked about in the presentation.

**What does not go here:** routine coding, wording and formatting.

**Format.** One entry per decision, in plain language, at the same level of detail:
1. what was decided;
2. why;
3. what it changes;
4. a question we may be asked and the short answer.

**Status:**
- `proposed`: no human has accepted it yet;
- `confirmed`: by a named person, with the decision ID;
- `changed`;
- `reversed`.

Every human should be able to explain each `confirmed` entry. The team reviews all `proposed` entries at the next meeting.

| ID | Date | Decision (what, why, what it changes) | Likely question → short answer | Status | Where |
| --- | --- | --- | --- | --- | --- |
| AI-01 | 7 Nov | **Forecast 3 steps ahead, not 2.** At decision time the newest complete 5-min interval ends at that moment, so a target 10 min later is the 3rd interval ahead. Every model and the simulator must use this | "How far ahead do you forecast?" → 10 min of lead time = 3 five-minute steps after the last observed interval | proposed | interfaces §4, protocol §3.4 |
| AI-02 | 7 Nov | **Chronos-2 setup:** model revision pinned; its "exact" forecast is the median, and its 99% forecast is the 0.99 quantile from the same call, so both share one energy log | "Why the median, when the other models predict the mean?" → Chronos-2 outputs quantiles; margins are tuned afterwards anyway, so the difference is small and stated | proposed | protocol Outstanding choices, notes/block1-reina.md |
| AI-03 | 7 Nov | **Proposed answers to the open method choices.** Demand measured in input tokens (output as a check); "options add up" defined as saving(A+B) − saving(A) − saving(B); "AI more efficient" reported two ways; runs comparable if the shortage rate is 0.5–2%. *Partly superseded by AI-15 (band, C1, C3).* | "Why input tokens?" → in the coding service output is tiny (median 8 tokens), and Microsoft's own capacity forecasting (SageServe) uses input tokens | proposed (decided at H1) | protocol "Outstanding choices" |
| AI-04 | 10 Nov | **Commissioned an independent AI review** of the rulebook. It found 8 blocking and 9 material gaps; the coordinator re-checked 3 of the 8 and they held | "How did you check your design?" → an independent reviewer with no part in the design walked through it before freezing, and the fixes were re-checked by a non-author | proposed (as a practice) | notes/h1-protocol-walkthrough.md |
| AI-05 | 10 Nov | **Rule for "which option wins", fixed before any results are seen.** Add up spare server-hours over the 4 test days, compare only versions at similar reliability, and call it a win only if A is lower in total *and* on at least 3 of 4 days; otherwise "inconclusive". The same rule applies to "is a bigger forecaster worth its electricity" | "With only 4 test days, how do you know a difference is real?" → we make no significance claims; a win needs consistency across days, and mixed results are reported as inconclusive | proposed | protocol §5 |
| AI-06 | 10 Nov | **Chronos-2 is named in advance as "the bigger forecaster"** in the headline comparison. Picking the best model after seeing test results would bias the answer | "Why Chronos-2 and not your best model?" → choosing after seeing results would bias the comparison; every model is still reported | proposed | protocol §5 rule 4 |
| AI-07 | 10 Nov | **"Fit once, then filter forward."** Each model learns its parameters from the training days only, but at forecast time it may use all data observed up to that moment, as a real system would. Without this, trained models would forecast up to 2 days ahead while Chronos-2 forecasts 10 minutes ahead, which is unfair | "Do your models see the test day?" → only data before each decision time, as in real operation; no parameter is re-learned on the tune or test day | proposed (David and Steven to confirm feasibility) | protocol T2/T4, interfaces §4 |
| AI-08 | 10 Nov | **How the safety margin is set.** On a separate tuning day, find the smallest extra capacity that keeps short minutes to at most 1% (14 of 1,440). The margin may be negative if a model over-forecasts. The no-AI control uses an hour-of-day margin whose shape comes from training days, with only its level tuned | "How do you make models comparable?" → each gets its own margin tuned to the same 1% shortage target on a day that is never used for testing | proposed | interfaces §6 |
| AI-09 | 10 Nov | **Test batch before the real runs.** First run everything on one fold (chat fold 1) by 12 Nov. The team then decides whether to run folds 2–4. This catches pipeline bugs before most of the compute budget is spent | "How did you avoid wasted runs?" → a small end-to-end batch first, then a recorded go decision | proposed | contract v0.2 phases |
| AI-10 | 10 Nov | **Compute budget split per person:** Colab minutes, expected / hard limit: David 300/750, Steven 150/350, Reina 100/250, repair 50/150. AI tokens and people-hours are estimates only, because nobody can measure teammates' AI usage | "How much compute did this take?" → reported from logs against this budget, labelled measured or estimated | proposed | contract v0.2 |
| AI-11 | 10 Nov | **What counts as a valid result.** Parameters with a sourced estimate count; placeholders do not. At least 80% of versions must reach the agreed reliability band, or we pause. Reruns must reproduce exactly (neural networks within 1%) | "Are your results reproducible?" → yes; each result row records its code version, and a non-author reruns one fold per model | proposed | contract C1–C7, project/stages/step-2-3-checks.yaml |
| AI-12 | 10 Nov | **Who checks whose work:** stat.py by David; ml.py by Reina; simulator by Steven; chronos.py by Steven; headroom by David | "Who verified the code?" → every module was checked by someone other than its author | proposed | contract assigned_roles |
| AI-13 | 10 Nov | **Proposed way of working with AI:** humans decide scope, methods, budgets and merges (A); AI coordinators and verifiers handle routine checks and routing (B); AI producers handle routine coding alone but log it (C). Includes automatic checks and a verifier AI on every merge | "How did you use AI in the project?" → AI wrote and checked code under rules; every method decision was taken by the team and logged | proposed | cloud-forecasting/notes/multi-agent-workflow.md |
| AI-14 | 10 Nov | **The task board, the field log and this decision list were created.** The field log records team members' effort only with their consent | — (process) | proposed | project/board.md, project/workflow-field-log.md |
| AI-15 | 10 Nov | **Recommendations for the H1 choices, three of which change earlier AI proposals.** (1) Reliability band: set it from a check on pre-test days only (tune on 13 May, measure on 14 May), falling back to 0.75–1.5%, instead of 0.5–2%, which lets a less reliable model win. (2) "AI more efficient": scale only the forecaster's energy and note that scaling idle power too cancels out, instead of reporting both. (3) "Options add up": the interaction number plus the 2×2 table behind it. Other recommendations follow the protocol v0.2 proposals | "Why not scale idle power too?" → if both fall by the same factor, saved ÷ used electricity does not change, so that variant shows nothing | proposed (decided at H1) | [checklist page](https://claude.ai/artifact/S9KGvD9GMLGEoCDKok4Gsy) |

## Block 1 (7–10 Nov) → H1

| ID | Task | Owner | Executor | Authority | Status | Depends on | Due | Verifier | Evidence | Effort |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T01 | `interfaces.md` | Reina | H+AI | A to freeze | submitted (v0.3, `c1dc30d`) | — | 10 Nov | re-check of changed parts: not assigned | — | – |
| T02 | `protocol.md` | Reina | H+AI | A to approve | submitted (v0.2, `c1dc30d`) | T05, T06, T07 | 10 Nov | re-check of changed parts: not assigned | walkthrough `notes/h1-protocol-walkthrough.md` | – |
| T03 | Step 2–3 contract and check registry | Reina | H+AI | A to approve (Phase A only) | submitted (v0.2, `c1dc30d`) | T05, T06 | 10 Nov | re-check: not assigned | — | – |
| T04 | Independent walkthrough of T01–T03 (v0.1/v0.2) | Reina (commissioned) | AI (fresh subagent) | B | done (report, cycle 1; 3 of 8 blocking findings spot-checked) | — | 10 Nov | coordinator spot-check | `notes/h1-protocol-walkthrough.md` | m: 182k tokens, 6.1 min (harness) |
| T05 | `params.yaml` (capacity, w, idle power, sources) | Steven | – | C to produce; A for values that change results | not visible in git (10 Nov) | — | 9 Nov | Reina | — | – |
| T06 | `notes/energy-accounting.md` (walkthrough B1) | Steven | – | C to produce; A to adopt | not visible in git (10 Nov) | — | 8 Nov | Reina | — | – |
| T07 | Data, `folds.csv`, simulator, `requirements.txt` (B8) | David | – | C | not visible in git (10 Nov) | T05 | 10 Nov | Steven (simulator, CHK-06) | — | – |
| T08 | Chronos-2 trial on Colab GPU | Reina | H (Colab) | A to approve the run | todo; blocked by kickoff approval and T06 | T06 | 10 Nov | Steven (energy labels) | CPU check done: 23–49 s per fold | – |
| T09 | Decide Outstanding choices (A1, C1, C3, band, decision rule, T2 rule, margin search, Phase A/B) | Team | H | A | todo (H1 meeting; checklist `cloud-forecasting/meetings/h1-2026-11-10.md`) | T02 | 10 Nov | — | — | – |
| T10 | Record whether test-day output was seen before H1 (M4) | Reina | H | A | todo | — | 10 Nov | — | — | – |
| T11 | Merge `claude/great-knuth-vgldxn` → `block1-reina` → `main` | Reina | H | A | todo | T09 | 10 Nov | — | — | – |
| T12 | Decide on the multi-agent proposal and workflow sync (proposal §6) | Team | H | A | todo | — | H1 or H2 | — | `notes/multi-agent-workflow.md` | – |
| T13 | Ask David and Steven for consent to field-log effort entries | Reina | H | A | todo | — | H1 | — | — | – |

## Block 2 (11–18 Nov), first tasks once H1 approves

| ID | Task | Owner | Executor | Authority | Status | Depends on | Due | Verifier | Evidence | Effort |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T20 | Phase A: chat fold 1, all 10 versions end to end | all | H+AI | C within approved Phase A | todo | T01–T03, T05–T07, T09 | 12 Nov | per contract pairs | — | – |
| T21 | Leakage and schema tests (CHK-02, CHK-07) | David (with Reina) | H+AI, CI | C | todo | T07 | 12 Nov | non-author reads output | — | – |
| T22 | Phase A report and formal-execution proposal | Reina (coordinator) | AI drafts, H approves | B drafts, A decides | todo | T20, T21 | 12 Nov | — | — | – |
| T23 | Phase B decision recorded in `decisions.md` | Team | H | A | todo | T22 | 12 Nov | — | — | – |

## Open walkthrough findings not yet assigned to tasks

M1–M10 and the minor items in `notes/h1-protocol-walkthrough.md` §6 each have a suggested owner there. Turn them into board tasks at H1.
