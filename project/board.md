> **What this file is for:** the team task board, one line per task: who owns it, whether a human or an AI does it, which authority level decides it, what blocks it, and who checks it. It is the coordinator's single view of hand-offs and deadlines, and the data source for the workflow field log. **New (10 Nov 2026):** created with the H1 state backfilled. Six of the eight blocking walkthrough gaps are fixed. The H1 inputs from David and Steven are not yet visible in git.

# Task board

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
