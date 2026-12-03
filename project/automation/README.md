> **What this file is for:** how the project's AI work runs automatically. One person's AI coordinates fixer and verifier agents until its token budget for the session is used, then hands over to the next person's AI through files in the repo, and people decide only what they can be responsible for. **New in v0.2 (12 Nov 2026, D53):** decisions are assigned by who can be responsible for them, not by impact. Each human decision goes to the one person whose expertise covers it. The boundary between AI and human decisions is learned from a decision ledger, and a separate workflow-analyst agent reviews it at each gate. **D55:** the three roles are active agents in `.claude/agents/`. **D54:** the analyst may change or abolish rules directly, except five that only people change, archiving each old version for 7 days; the fixer's model is chosen per batch. **13 Nov (first ledger review, P02, P03, P05):** v0.1 terms replaced by levels (R59); batches put issues in files the leg holder does not own first, so verifications count; shallow clones are deepened before `check_all.py`. **2 Dec (D101):** a priority-watcher agent, run on demand, compares what the team says matters with where its time goes (team level only) and may set the order of open AI work within the owner order (step 4). **3 Dec (analyst review 2, P10–P12):** the relay uses the team branch `claude/epic-curie-tkkfp5`, not `h1-review`; the analyst runs when a person asks, because the daily task never ran (FL-12); a new paragraph under "Where it runs" says how the work has run since the relay stopped after leg 15 (sprint list and runbooks) and which rules still apply.

# Automated relay (v0.2, adopted 12 Nov 2026, D53; v0.1: D51)

## Why

Most open issues are about internal consistency: code against spec, file formats, documents in sync, tests. An AI can find, fix and check those itself. The people's time goes only to choices that can change a result:
- how each model is built;
- where a parameter comes from and what value it has;
- how the data is obtained and processed;
- how results are measured and read;
- scope and budget.

## Who does what

The sub-agent roles are **active Claude Code agents** in `.claude/agents/` (`fixer`, `verifier`, `workflow-analyst`, activated 12 Nov, D55; `priority-watcher`, added 2 Dec, D101). Any Claude Code session on this branch loads them; start them by name. `project/automation/agents/README.md` explains them.

| Role | Who | Does | Never |
| --- | --- | --- | --- |
| **Coordinator** | The AI session of whoever holds the relay (one at a time) | Runs `check_all.py`, sorts issues by impact, sends batches to a fixer, sends each fix to a fresh verifier, commits after every batch, writes the people's digest, hands over | Fixes research files itself, or verifies its own work |
| **Fixer** | A sub-agent started by the coordinator for one batch | Fixes the listed level-1 issues (and carries out level-2 decisions) and runs the tests | Touches issues outside its batch, or decides level-3 issues |
| **Verifier** | A **fresh** sub-agent with no fixer context | Checks each fix against the issue and the evidence: `verified` or `reopened` | Edits files |
| **People** | Reina, David, Steven | Decide level-3 issues routed to them; may veto level-2 decisions; decide go/no-go, Phase B, interpretation and final claims; set budgets | Read every consistency fix (they may, but don't have to) |
| **Workflow analyst** | Its own session, never inside a fixing leg. The daily scheduled task (D69) never ran (14–30 Nov, FL-12) and Reina had it switched off on 2 Dec (D102; state.md note); until she decides decisions-waiting #50, it runs only when a person asks, or in the fallback (step 3) | Reads the ledger and logs; changes or abolishes workflow rules with evidence, archiving the old version first (D54) | Changes the rules only people may change (see "Changing the rules") |
| **Priority watcher** | Any session, only when a person asks (D101) | Compares what the team says matters with where its time actually goes, at team level; keeps `priorities.md`, the team-level inferred items in `goals.md` and the order of open AI work | Profiles or compares individuals; adds, cuts or changes work; overrides gates, dependencies, the protocol's time and result-viewing rules, the owner rule or a person's stated order; changes any other rule |

**Where it runs:**
- **One machine at a time.** A relay leg needs no meeting.
- **When the holder's budget is used,** the next person starts the same prompt, and their AI continues from the files.
- **Nothing important lives only in a chat.** All state is in the repo.

**How the work runs now (since 30 Nov; analyst P12, 3 Dec).** No relay leg has run since leg 15 (ended 18 Nov). From 19 Nov the AI work ran as single sessions recorded in the hand-off notes in `state.md`; since 30 Nov it follows the sprint list (`cloud-forecasting/meetings/sprint-2026-11-30.md`) and runbooks such as `cloud-forecasting/data/burstgpt/RUNBOOK.md`. Each person's AI works on its own tasks on the team branch or a branch made from it, Reina's AI merges, and each task names its checker.
- **Still in force in that mode:** levels 1–3 and `decisions-waiting.md`; a ledger row for every level-2 or level-3 decision ("Learning the boundary"); owner verification as D95 (#22 (a)) and the hand-off notes apply it: a check made or started by the author's own AI is advisory, and counts once another person's AI makes or starts it; the board hand-off (AGENTS.md); the protocol's time and result-viewing rules.
- **Not used in that mode:** the relay holder table, the leg budget, the batch log and leg-numbered commits. Token use is written in hand-off notes, measured where tool results show it.
- **If a relay leg runs again,** follow "A relay leg, step by step" below.

## Decision rights (v0.2): who can be responsible?

A decision belongs to whoever has the information to make it and can answer for it. People are not asked to sign off choices they cannot judge from the information they have.

| Level | Who decides | What falls here | Examples |
| --- | --- | --- | --- |
| **1. AI decides and fixes** | The AI; a separate verifier agent checks | Internal consistency: logic, variables, results complete, code matching an approved rule, formats, references, wording that contradicts a decision already made | A stale "proposed" marker; protocol text that contradicts D52; a counting mix-up in a record |
| **2. AI decides, one owner informed, can veto** | The AI recommends and carries it out. **One** person whose expertise covers it gets a one-line notice in `decisions-waiting.md` and may veto within 48 hours or before the next gate, whichever comes first | Technical choices with one clear best answer, and choices that follow logically from a human decision | A file-format detail; the Alibaba conversion following from "weighted tokens" |
| **3. People decide** | The named owner, or the whole team for goals, scope and conclusions | Goals and scope; trade-offs between values; anything stated in the report or presentation; budget and time; consent and data ethics; spending real compute (go/no-go, Phase B); interpreting results | The demand measure; Phase B go; the RQ2 headline wording |

**Routing by expertise** (from `schedule.md` roles and `goals.md`):
- **David:** data, code, ML design.
- **Steven:** parameters, energy accounting, statistical models.
- **Reina:** method, interpretation, workflow.
- **Team:** goals, scope, conclusions, budget.

**When unsure:**
- Between levels 1 and 2, choose level 2.
- Between levels 2 and 3, choose level 3, and record that in the ledger.
- A level-2 decision that is vetoed becomes level 3.

**Gates (v0.2).** People approve **decisions**, not the documents that write them down. A document that only implements approved decisions passes once a fresh verifier and `check_all.py` have passed it. People's gates remain for:
- go/no-go and Phase B (real compute);
- interpreting results;
- the final claims.

## Learning the boundary

- **Decision ledger** (`decision-ledger.csv`): one row per decision taken at level 2 or 3. It records:
  - the options and the AI recommendation;
  - what was chosen;
  - whether the person followed the recommendation, objected or brought a new idea;
  - time spent, when known;
  - whether the decision was later reversed.

  The coordinator adds rows when people decide and when a veto window closes.
- **Goals** (`goals.md`): each person's stated goals, what they can answer for, risk tolerance, and preferences inferred from the ledger. Inferred items are marked as inferred until the person confirms them.
- **Workflow analyst** (a separate agent, started in its own session):
  - **When:** in its own session, never inside a fixing leg. D69 (Reina, 13 Nov) set a daily scheduled **quick check** (about 40k tokens) and a **full review** at each gate H2–H5 (about 80k). That task stopped within seconds on every run from 14 to 30 Nov (no copy of the repo, old branch) while reporting success, so no review ran between 13 Nov and 3 Dec (FL-12); Reina had it switched off on 2 Dec (D102; state.md note). **Now (analyst P11, 3 Dec):** the analyst runs when a person asks (a full review on 3 Dec), until Reina decides decisions-waiting #50; the only gates left are the 3 Dec talk and the 10 Dec report. Whoever runs it writes a dated row in `workflow-proposals.md`, so a missing run is visible there. Fallback: if 20 or more ledger rows are unreviewed and no analyst session ran in the last 24 hours, a leg's coordinator may start a quick check.
  - **Reads only:** the ledger, `goals.md`, the leg log in `state.md`, issue-register counts and `project/workflow-field-log.md`.
  - **Writes:** rule changes, each logged in `workflow-proposals.md`, plus proposals for the rules only people may change. Each proposal names the evidence counts, for example "12 of 12 decisions in category X followed the recommendation, 0 objections, 0 reversals". Proposals can:
    - move a category up or down a level;
    - change routing;
    - change a budget;
    - drop or add a gate;
    - suggest a check without the recommendation shown, to tell real agreement from rubber-stamping;
    - mark a field-log entry ready for the research-workflow project.
  - **May change or abolish rules directly** (D54), archiving the old version first. See "Changing the rules".
  - **Budget:** about 80k sub-agent tokens per review (measured). It is a fresh agent each time, separate from the coordinator, so the process is not graded by the agent that runs it.
- **Blind check:** when the analyst proposes it and the owner agrees, a level-3 question is sometimes shown without the AI recommendation, and the person is asked what they would choose and why. Matching answers support moving the category down; different answers keep it with people.

## Changing the rules (D54)

The workflow analyst may change or abolish any rule that no longer helps. It works in the README, the relay prompt, the fixer and verifier files, the routing, batch sizes, the model rule, gates that only implement approved decisions, and the per-person inferred items in `goals.md`. The team-level inferred items in `goals.md` belong to the priority watcher (D101).

**Only the people may change:**
1. the level-3 list (goals, scope, conclusions, budget and time, consent and data ethics, real compute, interpreting results). The analyst may lower a leg budget, never raise it;
2. independence: no agent verifies its own fix, and the verifier cannot edit files;
3. research integrity: the protocol's time rules and the result-viewing rule;
4. this procedure and the archive rule;
5. the analyst's own file, and the priority watcher's (`.claude/agents/priority-watcher.md`, D101).

**Procedure for every change:**
1. Archive each affected file unchanged in `project/automation/archive/<YYYY-MM-DD>/<same path>`.
2. Make one change at a time, keeping the README, the relay prompt and the agent files consistent.
3. Log it in `workflow-proposals.md` as `applied`, with the evidence, expected effect, risk and how to roll it back.
4. A fresh verifier checks that the change is consistent and inside the analyst's authority.
5. Reina, as workflow owner, is notified in `decisions-waiting.md` and may roll it back at any time.

**Roll-back and clean-up.**
- While the archive copy exists, restore it from there; after that, from git history, which keeps every version.
- Archive folders older than 7 days are deleted by the next relay leg. `check_all.py` lists them.

## Which model the fixer uses (D54)

The coordinator picks the fixer's model per batch and records it in the leg log ("Fixer model" column), so the analyst can learn which choice needs fewer repairs.

| Cheaper model (sonnet, the default in `fixer.md`) | Strongest model (opus, passed as an override) |
| --- | --- |
| Failures from `check_all.py` (formats, references) | Code changes |
| Wording fixes where the issue gives the exact text | Repairs of anything a verifier reopened |
| | Text that must state what the code actually does |
| | Anything reopened once already |

Evidence behind the rule (12 Nov):
- Sonnet on mechanical wording (leg 1): 4 of 4 verified first time.
- Sonnet writing D52 into the documents (leg 3): reopened with 13 corrections, mostly about what the code does; its repair then put two citations on the wrong items (R48).

## A relay leg, step by step

1. **Take the relay.**
   - Pull the team branch, `claude/epic-curie-tkkfp5` (the branch the sprint list names; `h1-review` is no longer used, analyst P10, 3 Dec).
   - Read `state.md`. If another person holds it and their last update is under 2 hours old, stop.
   - Otherwise write your name and the time (from `date -u`, never typed by hand), then commit and push. If the push fails, someone else took it first: stop.
2. **Free checks.** If `git rev-parse --is-shallow-repository` prints true, run `git fetch --unshallow origin`; if that is refused, run `git fetch --depth=1000 origin claude/epic-curie-tkkfp5`. Then run check_all.py (`python project/automation/check_all.py`). If `git rev-parse --is-shallow-repository` still prints true, all other checks count as usual, but a 'What this file is for' failure is recorded as a clone-depth artefact, not a level-1 issue (on a shallow clone that check sees every file as newly added; leg 8). Each failure becomes or refreshes a level-1 issue in the register.
3. **Sort.**
   - Class every open issue level 1, 2 or 3 (see "Decision rights"). Level 1: fix in a batch. Level 2: carry it out, then post a one-line veto notice to the one owner in `decisions-waiting.md`. Level 3: write it, routed to its one owner (or the team), into `decisions-waiting.md` with options, evidence and a recommendation.
   - Add a ledger row when people decide a level-3 item or a level-2 veto window closes.
   - The workflow analyst runs in its own session when a person asks (see "Learning the boundary"), not in a leg. Only if 20 or more ledger rows are unreviewed and no analyst session ran in the last 24 hours, start the `workflow-analyst` agent in quick mode (~40k tokens), give it today's date from `date -u`, then start a `verifier` on any rules it changed, and continue the leg if budget remains.
4. **Fix in batches.**
   - Group the open level-1 issues and decided level-2 items by file, at most 5 per batch.
   - **Owner order (13 Nov, analyst P03).** A fix to a person's file counts as verified only when another person's AI verifies it (AGENTS.md: every deliverable is checked by someone other than its author; applied this way since leg 6). So batch first the issues in files the leg holder does **not** own (owner column of the register). Leave issues in the holder's own files to the next leg held by someone else. Only when nothing else is open, fix them, mark them `fixed` and write "awaiting non-owner verification" in the register's "Verified by" column, for the next leg to verify in its first batch.
   - **Priority order (2 Dec, D101).** Within the owner order, take the open items in the order given under "Order for AI work" in `priorities.md`, if it sets one. That order never overrides gates, dependencies, the protocol's time and result-viewing rules, the owner rule or an order a person has stated.
   - Start the `fixer` agent once per batch, giving it exact file paths, issue rows, the source of truth and the test command. Pick its model by "Which model the fixer uses".
5. **Verify.** Start a fresh `verifier` agent for that batch with the diff command and the issue rows only. Mark each issue `verified` or `reopened`.
6. **Save.**
   - Run `check_all.py` again.
   - Commit (`Relay leg N, batch M (<name>'s AI)`) and push.
   - Add the batch's tokens to `state.md` (sub-agent tokens as **measured** from the tool results; the coordinator's own as **estimated**).
7. **Repeat 4–6** until there are no open level-1 or level-2 items, or the leg budget is used, or a stop rule fires.
8. **Hand over.**
   - Update `decisions-waiting.md` and the board's "Where we are" in plain language.
   - Write a three-line hand-off in `state.md` and release the relay.
   - Commit and push.
   - **Board page.** The board page (https://claude.ai/artifact/WoXhAJ4m3YKEX7CnjrXHnH) belongs to Reina's account, so only an AI session in her account can republish it. A holder who cannot publish writes **"board page out of date"** as the first line of its hand-off note. At the end of each leg, or at the latest before the next people's decision, Reina's AI session republishes the page from `board.md` and deletes that line (added 12 Nov, after leg 2).

A leg that is cut off (quota ends, laptop closes) loses at most one batch. Every batch is pushed, and a relay held for more than 2 hours without an update may be taken over.

## Budgets and saving tokens

- **Leg budget:** proposed 400k sub-agent tokens per leg (measured), plus the coordinator's own (estimated). The people set the real figure.
- **Cheapest first:** `check_all.py` costs no tokens. AI is used only for what it cannot decide.
- **Small, exact batches:** each sub-agent gets file paths and issue rows, not "read the whole repo". A cold-start review of the whole package cost 182k tokens on 10 Nov (measured), so batches should stay narrow.
- **Model choice:** the coordinator picks the fixer's model per batch, as in "Which model the fixer uses (D54)"; the verifier runs on the strongest model (`verifier.md`).

## What the people read

- **`decisions-waiting.md`:** only level-3 items routed to you, level-2 veto notices addressed to you, and fixes that moved numbers. Each comes with a plain-language explanation, options, evidence and a recommendation.
- **The board's "Where we are"** and "AI decisions you need to know": unchanged.
- **Everything else** (the register, the run log in `state.md`, `last-check.md`) is there to audit, not required reading.

## Limits

- **Independence is between agents, not between companies.** The verifier is a separate agent with fresh context, but the same model family as the fixer. People still decide every level-3 item and approve exact versions at gates.
- **Budgets are self-reported.** An AI cannot see how much of a person's subscription quota is left. The budget is a self-imposed cap, and saving after every batch covers sudden cut-offs.
- **File ownership (decided in D51).** A fixer may fix level-1 issues in anyone's file, and the owner sees the change in the run log. Level-3 issues stay with the owner's say; level-2 items go to the one owner with a veto window.
