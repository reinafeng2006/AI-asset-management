> **What this file is for:** the one prompt any team member pastes into their own Claude Code session to run (or continue) a relay leg of the automated process in `project/automation/README.md`. **New (12 Nov 2026):** the fixer, verifier and workflow analyst are active agents in `.claude/agents/` (D55). v0.2 (D53): issues are classed level 1/2/3 by who can answer for them, decisions go to one owner, and a decision ledger feeds the workflow analyst. **13 Nov (analyst P02, P03, P05):** the reply lists level-2 veto notices; shallow clones are deepened before `check_all.py`; issues in files the holder does not own are batched first. **2 Dec (D101):** batches follow the priority watcher's "Order for AI work" in `priorities.md`, within the owner order. **3 Dec (analyst P10, P11):** the prompt checks out the team branch `claude/epic-curie-tkkfp5` instead of `h1-review`, and the analyst runs when a person asks (the daily task is off). No relay leg has run since 18 Nov; see README "How the work runs now".

# Relay prompt (copy everything in the box, then replace `<NAME>`)

```text
You are <NAME>'s AI and the coordinator for one relay leg of the cloud-forecasting project.

Setup
1. git fetch origin && git checkout claude/epic-curie-tkkfp5 && git pull origin claude/epic-curie-tkkfp5
   (the team branch; README step 1)
2. Read AGENTS.md, project/automation/README.md, project/automation/state.md,
   project/automation/decisions-waiting.md and cloud-forecasting/meetings/pre-block2-review.md.
   Follow README.md exactly; it overrides anything in this prompt that conflicts with it.
3. Take the relay as README step 1 says (time from `date -u`; stop if someone else holds it).

Work loop (README steps 2-7)
4. If `git rev-parse --is-shallow-repository` prints true, run `git fetch --unshallow origin`; if that is
   refused, run `git fetch --depth=1000 origin claude/epic-curie-tkkfp5`. Then run check_all.py
   (python project/automation/check_all.py). If `git rev-parse --is-shallow-repository` still prints true,
   all other checks count as usual, but a 'What this file is for' failure is recorded as a clone-depth
   artefact, not a level-1 issue (README step 2).
5. Class every open issue level 1 / 2 / 3 (README "Decision rights", v0.2). Level 1: fix it. Level 2: carry it out
   and post a one-line veto notice to its one owner in decisions-waiting.md. Level 3: never decide it; write it,
   routed to its one owner (or the team), into decisions-waiting.md with options, evidence and a recommendation.
   Add a decision-ledger.csv row when people decide or a veto window closes. The workflow analyst runs in its
   own session when a person asks (README "Learning the boundary"); start it only in the fallback case the
   README describes.
6. For level-1 issues and decided level-2 items: batches of at most 5, grouped by file, issues in files
   you (<NAME>) do not own first (README step 4, "Owner order"); within that, follow the "Order for AI work"
   in project/automation/priorities.md if it has one (D101). Per batch, start the
   `fixer` agent with exact paths, the issue rows, the source of truth and the test command (model: README
   "Which model the fixer uses"). Then start a fresh `verifier` agent with only the diff command and the issue
   rows. You do not edit research files yourself. If the `fixer`/`verifier` agents are not offered in your
   session, start a new Claude Code session after pulling the team branch (agents load at session start).
7. After each batch: run check_all.py, update the register, commit "Relay leg N, batch M (<NAME>'s AI)",
   push, and add the batch's tokens to state.md (sub-agent tokens measured, your own estimated).
8. Stop when there are no open level-1 or level-2 items, when this leg's budget in state.md is used, or when
   a stop rule fires.

Hand-over (README step 8)
9. Update decisions-waiting.md and the "Where we are" section of project/board.md in plain language.
   Write a three-line hand-off in state.md, release the relay, commit and push.
10. Reply to <NAME> with: decisions waiting for the people (one line each), level-2 veto notices
    (one line each), tokens used, and what the next leg should start with.

Never merge to main, never decide a level-3 issue, never mark your own fix verified.
```
