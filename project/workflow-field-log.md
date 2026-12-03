> **What this file is for:** the field log that links this project to Reina's research-workflow project. It records how each workflow practice actually performed here (who did what, human or AI, cost, what it caught or missed), so that only practices with evidence move into the next workflow version. **New (10 Nov 2026):** first entries, backfilled from the H1-day session. The independent AI walkthrough found 8 blocking gaps for 182k tokens in 6 minutes. Two errors made by the coordinating AI were caught by its own checks before commit. One of its errors reached the user, who was given a wrong account of an error, and is logged as a miss. FL-07 records a gap in how AI work was handed to the humans, and the decision list added to the board to close it. FL-09 records the first automated relay leg: 325k measured agent tokens for 4 fixes and an independent check of David's code, with two coordinator slips caught in the same leg. **2 Dec (FL-12):** a priority watcher (D101), and the finding that the daily analyst task never ran after 13 Nov.

# Workflow field log (cloud-forecasting → research-workflow)

## How this log works

- **Direction.** Workflow → project: the project uses a pinned workflow version and adopts upstream changes only at a hard-deadline meeting, with an entry in `decisions.md`. Project → workflow: evidence is logged here continuously. At the end of each block it is reviewed, and items are promoted **candidate → tried here → proposed upstream** (an issue or branch in `research-workflow`, released together after the course).
- **Pinned workflow version:** the repo copy matches upstream v0.8 `en/` at commit `da2e5ae`, apart from status lines that link to the Chinese originals (checked 10 Nov by diff). It lacks `91949f4` (narrower retries, five fields per budget metric). The contract v0.2 already uses the five-field format; the sync is pending as a team decision (`cloud-forecasting/notes/multi-agent-workflow.md` §6).
- **Local changes to the pinned copy (12 Nov, D58):** `AGENTS.md`'s per-stage sections were shortened to a list of responsibilities that hold in every stage plus a pointer table to `docs/step-N.md` (checked line by line by a verifier: no rule lost). `docs/calibration-decisions.md` and `docs/control-walkthrough.md` moved to `archive/workflow-calibration/`, and the references in `docs/shared-controls.md` and `research-workflow.yaml` were updated. Upstream syncs must skip or re-apply these. The shortened stage section is a candidate for upstream v0.9 (a shorter start-up file for agents).
- **Cost cap.** Logging should take at most about 10% of anyone's project time and reuse records that already exist (`board.md`, check registry, decision log). Course deadlines come first.
- **Consent.** Entries about David's and Steven's time or AI use are made **only after they agree** (to be asked at H1). Until then, entries record only artifacts visible in git, not people's effort.
- **Honesty.**
  - Mark each number **measured** (with source), **estimated** or **unavailable**.
  - Log misses and errors as well as successes.
  - One project with three people supports "worked here", not general claims.

## Entry format

| Field | Content |
| --- | --- |
| ID, date, block / stage | e.g. `FL-01`, 2026-11-10, Block 1 / Step 2 |
| Practice | Which workflow rule or way of dividing work was used (with its reference) |
| Task | What it was applied to |
| Actors | Who did what: human (name), AI (role, independent or not), automatic check |
| Authority level | A (team/human), B (coordinator/verifier agent), C (producer alone) — proposal in `notes/multi-agent-workflow.md` §4 (archived to `archive/cloud-block1/` on 12 Nov, D58) |
| Resources | Time, tokens, Colab minutes; each measured / estimated / unavailable |
| Outcome | What it caught, missed, cost in rework, delay |
| Generalisation | What the workflow might adopt, or explicitly not adopt |
| Tier | candidate / tried here / proposed upstream / adopted / rejected |

## Entries

### FL-01 · 2026-11-10 · Block 1 / Step 2 · Independent walkthrough by a fresh AI subagent

- **Practice:** separate verifier/challenger and "walkthrough by an agent uninvolved in design" (AGENTS.md "Step 2 controls"; docs/step-2.md).
- **Task:** protocol v0.1, interfaces v0.2, contract v0.1 and the Chronos-2 code, at commit `1501997`.
- **Actors:**
  - AI subagent: fresh context, read-only, no part in the design.
  - Coordinating AI session: wrote the assignment and spot-checked the findings.
  - Reina (A-level): chose this option.
- **Resources:**
  - Subagent: **measured** by the harness at 182,428 tokens, 17 tool calls and 6.1 min. The subagent's own self-estimate was about 110k tokens and 25–30 min, so it **underestimated tokens by about 40% and overestimated time about 4–5×**.
  - Coordinator spot-check: unavailable (no telemetry for the main session).
- **Outcome:**
  - 8 blocking and 9 material findings, with file:line references.
  - The coordinator re-checked 3 of the 8 blocking findings (B1, B5, B6) against the commit, and all 3 held. The other 5 were not re-verified.
  - The reviewer correctly labelled one item "could not confirm" (`entry_route: C`) rather than guessing.
  - No other review was run, so nothing can be said about what it missed.
- **Generalisation:**
  - A fresh-context AI walkthrough is cheap enough to run on every protocol version before a human gate.
  - Self-reported agent resource estimates are unreliable. Use harness telemetry where it exists, and label self-estimates as such.
- **Tier:** tried here.

### FL-02 · 2026-11-10 · Block 1 / Step 2 · Coordinator self-checks before commit

- **Practice:** producer self-check before submission (research-workflow.yaml, researcher role).
- **Task:** coordinator fixing B2–B7 in Reina's files.
- **Actors:** coordinating AI (the producer of these fixes, so not independent).
- **Resources:** unavailable (no main-session telemetry).
- **Outcome:**
  - Caught before commit:
    1. A draft rule ("bigger forecaster = best exact-goal model") would have picked the model using test-day results, which breaks the protocol's no-tuning-on-test rules. It was replaced by a model named in advance (`chronos2`).
    2. A comment claimed entry route C meant "question already fixed". Checking docs/step-1.md showed C = "candidate research questions", and it was corrected.
  - Also tidied before commit: a margin-search sentence that said nothing.
  - **Not caught:** the B2–B7 fixes have not been independently re-checked yet.
- **Generalisation:** when an agent writes a decision rule, a standing self-check question is useful: "does any choice here depend on test-day results?" Claims about what a workflow term means should be grep-checked before being written.
- **Tier:** candidate.

### FL-03 · 2026-11-10 · Block 1 · Error in the coordinator's report to the human

- **Practice:** faithful reporting (AGENTS.md: "Never fabricate … independent reviews").
- **Task:** coordinator's summary to Reina of what the B2–B7 work had found.
- **Actors:** coordinating AI; Reina (reader).
- **Resources:** —
- **Outcome:**
  - The coordinator told Reina that "one of the reviewer's claims was wrong (route C)". In fact the reviewer had only marked it as unverified, and the wrong reading was the coordinator's own.
  - Caught by the coordinator one message later, while writing this log, and corrected to Reina.
  - **Miss:** it reached the human.
- **Generalisation:**
  - Summaries that attribute errors to a particular agent should be checked against the source record before sending.
  - Who wrote what should be kept in a record, not only in the conversation.
- **Tier:** candidate.

### FL-04 · 2026-11-10 · Block 1 · Hand-offs not visible in git at the gate

- **Practice:** hand-offs with fallbacks (`block1/README.md`); "push often" to own branch.
- **Task:** H1 inputs from M1 (David) and M2 (Steven).
- **Actors:** coordinating AI, reading `git ls-remote` on 10 Nov.
- **Resources:** —
- **Outcome:**
  - On H1 day no `block1-david` or `block1-steven` branch was on origin.
  - Not on origin: `params.yaml`, `notes/energy-accounting.md`, `data/processed/`, `folds.csv`, the simulator and `requirements.txt`. The work may exist locally; only git visibility was checked.
  - Consequence: the walkthrough could not review them (finding B8), and the contract keeps them as missing prerequisites.
- **Generalisation:** a coordinator can only track what is pushed. A "push a work-in-progress commit daily" rule, or an automatic gate check that lists the expected files per owner, would make hand-off delays visible before the meeting instead of at it.
- **Tier:** candidate. No judgment on the people involved; consent for effort entries is pending.
- **Follow-up (later on 10 Nov):** both deliverables were pushed before the meeting. David merged his into `main` himself; Steven's stayed on his branch. The coordinating AI re-ran David's tests (25 pass) and checked both against the interfaces within minutes. This surfaced three new meeting items: the small fleet, weighted tokens, and the file-format changes. So the cost of a late push was mainly less review time before the gate, not lost work.

### FL-05 · 2026-11-10 · Block 1 · Session branch versus owner branch

- **Practice:** each person works on their own branch (`block1/README.md` rule 2).
- **Task:** continuing Reina's Block 1 work in a cloud AI session.
- **Actors:** cloud session (assigned branch `claude/great-knuth-vgldxn`); Reina (owner, branch `block1-reina`).
- **Resources:** —
- **Outcome:**
  - The session could push only to its assigned branch, so it based that branch on `block1-reina`.
  - Reina now has to merge it back. That is one extra manual step and a risk of the two branches diverging if she also works on `block1-reina`.
- **Generalisation:** the workflow should say how an AI session's branch relates to the human owner's branch. Either sessions are started on the owner branch, or session branches are merged at each gate.
- **Tier:** candidate.

### FL-06 · 2026-11-10 · Workflow design · Borrowing from an external framework (NeuriCo)

- **Practice:** use external sources as evidence, not instructions (AGENTS.md).
- **Task:** comparing NeuriCo's human-in-the-loop design with research-workflow v0.8 (`notes/multi-agent-workflow.md` §2, now in `archive/cloud-block1/`).
- **Actors:** coordinating AI (read the docs and prompts, did not run the code); Reina will decide.
- **Resources:** unavailable.
- **Outcome:**
  - Proposed to borrow:
    - A/B/C authority levels;
    - judgment kept separate from automatic checks;
    - a worker cannot mark its own phase done;
    - sealed scoring;
    - a background-job contract;
    - engagement levels.
  - Proposed to reject: AutoResearch's keep-if-better loop, which conflicts with pre-registered comparisons.
  - Nothing has been tried yet.
- **Generalisation:** to be decided by trial in Block 2.
- **Tier:** candidate (all items).

## Block reviews

| Block | Review date | Items promoted | Items rejected | Notes |
| --- | --- | --- | --- | --- |
| 1 | at H1 or H2 | — | — | First review: decide which candidates to try in Block 2 |

### FL-07 · 2026-11-10 · Block 1 · AI-to-human handoff gap

- **Practice:** end-of-session summaries (AGENTS.md "Escalation and continuity") and notes per person.
- **Task:** keeping all three people informed of decisions made by AI sessions.
- **Actors:** Reina (A-level, raised the problem); coordinating AI.
- **Resources:** —
- **Outcome:**
  - Reina reported that important AI decisions and the project's progress were not reaching people in language they could follow, and not at the same level of detail for everyone.
  - Decisions were scattered across protocol tables, commit messages, notes and chat replies.
  - Fix tried: the "Where we are" summary and the "AI decisions you need to know" list in `board.md`, with a fixed format, a status that stays `proposed` until a human confirms, and a standing AGENTS.md rule that every AI session updates both.
  - Backfilled with 14 decisions (AI-01 to AI-14), none yet confirmed by a human.
- **Generalisation:** the workflow lacks a human-readable decision ledger separate from the formal decision log. The formal log records what humans approved. The new ledger records what AIs decided or proposed, written for the people who must later explain it. "Could be asked at the presentation" is a usable importance test.
- **Tier:** tried here (from 10 Nov). Review at H2: did people read it, and did it reduce surprises?

### FL-08 · 2026-11-10 · Block 1 · AI wrote guessed timestamps into a shared record (twice)

- **Practice:** records must not fabricate facts (AGENTS.md).
- **Task:** the coordinating AI writing notes into the checklist page's shared record.
- **Actors:** coordinating AI; Reina (source check by a person, from screenshots).
- **Outcome:**
  - Twice the AI typed a time it assumed (05:20, then 06:00) into the `at` field instead of the real time (05:02, then 15:52 UTC).
  - Both times it caught the error by reading the record back and corrected it to the server time.
  - The same session repeated the mistake after already logging the first one in conversation, so a note was not enough.
- **Generalisation:** an AI should never type a timestamp itself. Leave the field empty, let the store set it, or read the server time first. The workflow could state this as a rule for every record an AI writes.
- **Tier:** candidate.

### FL-09 · 2026-11-12 · H1 meeting · First relay leg (automated fixer and verifier agents)

- **Practice:** the automated relay adopted in D51 (`project/automation/`): coordinator, fixer agent, fresh verifier agent; a free script check first.
- **Task:** leg 1 on `h1-review`.
  - Batch 1: four wording fixes, made by a fixer on a cheaper model and verified by a fresh agent on a cheaper model.
  - Batch 2: verification only, on the strongest model, of David's round-2 code (simulator, `ml.py`, runner).
- **Actors:** Reina's AI session as coordinator; three sub-agents; the people only adopted the process.
- **Resources (measured by the harness):**
  - batch 1: fixer 97,515 and verifier 97,211 tokens;
  - batch 2: verifier 130,534 tokens;
  - total 325,260 sub-agent tokens.
  - The coordinator's own tokens are unavailable.
  - The batch 1 verifier estimated its own use at about 25k, roughly 4× too low, the same pattern as FL-01.
- **Outcome:**
  - 4 issues fixed and verified.
  - 6 earlier fixes by David's AI independently verified, with file:line evidence and a test run after installing LightGBM and torch outside the repo.
  - 6 new code issues found, one material (R27: missing energy tool only triggers a warning).
  - The people spent no time on any of it.
- **Misses by the coordinator:**
  1. It logged "40 pass" for batch 1 when the suite had 64 tests (8 skipped in this sandbox). Corrected in batch 2.
  2. It committed batch 2 with `check_all.py` failing: a false alarm from its own wording, "not David's AI", matched by the self-verification rule. Corrected one commit later.
- **Generalisation:**
  - A narrow wording batch still costs about 100k tokens per agent, because each agent cold-starts. Batching more issues per agent is likely cheaper than more agents.
  - The checker should match a structured verifier field, not free text.
  - Test counts should come from the checker's own output, never be typed.
- **Tier:** tried here.

### FL-10 · 2026-11-12 · H1 meeting · Decision rights by who can answer for them (v0.2), and two coordination slips

- **Practice:** human-gate design. v0.1 sent anything uncertain to people ("when unsure, people decide"). Reina's proposal, adopted as D53, assigns each decision by who can answer for it, routes it to one owner, and learns the boundary from a decision ledger.
- **Evidence that led to it:**
  - In one day the relay sent 9 items to people; 4 of them were consistency questions or followed from an earlier human choice (#8–#10, R03).
  - In D52, 20 decisions were made, 19 with a recommendation shown. All 19 followed the recommendation, none was tested blind, and the time spent was not measured.
  - A 100% follow rate cannot tell good recommendations from rubber-stamping. Hence the blind checks in v0.2.
- **Coordination slips (Reina's AI):**
  1. It gave a board row the next free number in its own view (AI-30), while another session had already used AI-30 on the published page. Corrected to AI-31.
  2. An unquoted shell heredoc turned backtick-quoted file names into commands, so text disappeared from the D53 record. Repaired at once.
- **Generalisation:**
  - Hand IDs out from a script that reads every place they are used, never "last row + 1".
  - Write records through a quoted heredoc or a file editor, never a heredoc the shell can expand.
  - The human-gate rule "who can answer for it" is a candidate for research-workflow v0.9, with the ledger as its evidence.
- **Tier:** tried here (v0.2 from 12 Nov). First analyst review at H2.

### FL-11 · 2026-11-12 · Between H1 and H2 · Restructuring the repo by consulting the three agents

- **Practice:** archive hygiene and context cost. Reina asked for a reorganisation so people understand the material faster and agents start up cheaper. The coordinator generated an inventory: path, size, last change, how many files mention it, and the one-line purpose. It then consulted the analyst, the verifier and the fixer separately and read-only, each from its own angle.
- **Evidence:**
  - The consultations cost 203,475 sub-agent tokens (measured): analyst 84,534, verifier 88,243, fixer 30,698.
  - Earlier legs showed start-up context dominates cost: a two-line doc fix cost a fresh fixer about 100k tokens (leg 4).
  - The live issue register went from 57 rows to 32. Decisions D01–D24 (74 lines) became one paragraph plus an index. The board lost its stale T01–T46 tables (about 80 lines).
- **What the separate angles caught:**
  - The analyst, reasoning from comprehension, proposed archiving several files that the verifier showed are still cited as evidence: the H1 checklist IDs, the walkthrough cited by the contract, the Block 1 notes cited by code. Those stayed live.
  - The verifier also caught that "this commit" in closed register rows would silently point to the move commit, so each archived row got its real closing commit, found with `git log -G`.
  - The fixer measured the link graph and proposed the link check now in `check_all.py`.
  - So the three angles disagreed in useful ways; one generalist pass would likely have archived evidence.
- **Generalisation:**
  - Before archiving, resolve relative references ("this commit", "line N") to absolute ones.
  - Archive by citation, not by age: a file stays live while a live file cites it as evidence.
  - Give agents an inventory instead of the repo.
  - Candidate for research-workflow v0.9: a Step 6-style "archive by citation" check usable mid-project.
- **Tier:** tried here once. Whether agent start-up cost actually fell will be measured on the next legs. The coordinator's tokens were not measured.

### FL-12 · 2026-12-02 · F1 sprint · Watching revealed priorities, and a scheduled agent that silently never ran

- **Practice:** keeping people in charge of the agenda, not only of individual decisions. Reina asked for an agent that watches what the people actually prioritise. Her reason: when almost every AI recommendation is accepted, the work can drift toward what the AI proposes without anyone deciding it. The result is D101: a priority watcher that compares stated with revealed priorities at team level and turns each gap into a question for the team.
- **Evidence:**
  - The AI recommended an option for each of Reina's three D101 choices; she followed 0 of 3. She narrowed the scope to team level, widened the authority (reordering AI work) and chose on-demand runs over daily ones. At D52 she followed 19 of 19.
  - So a decision about the workflow itself drew more of her own judgment than a batch of method choices. One case only.
- **Found at the same time:** the daily workflow-analyst task (D69) ran on schedule from 14 to 30 Nov and reported success each time. Every run (the 30 Nov transcript was read) stopped within seconds, because the cloud session had no copy of the repo. The analyst's last real review is 13 Nov (P02–P09). Nobody noticed for 17 days. The task was set to the old `h1-review` branch, the README kept describing it as running, and "succeeded" meant only that the session ended cleanly.
- **Generalisation:**
  - A scheduled agent needs a liveness check that people see, such as a dated line in a file people read. "Run succeeded" is not evidence that it did its job.
  - Agents that watch the people (priorities, effort) need the people's consent first. Team level is a workable default while consent is open.
  - Candidates for research-workflow v0.9: a "revealed versus stated priorities" check at gates, and liveness checks for scheduled agents.
- **Tier:** tried here (agent created 2 Dec, not yet run).
