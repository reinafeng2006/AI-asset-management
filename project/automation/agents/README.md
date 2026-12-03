> **What this file is for:** explains the relay agents (fixer, verifier, workflow analyst; since D101 the priority watcher), which live in `.claude/agents/` so every team member's Claude Code starts them with the same rules and tool limits. **New (12 Nov 2026, D55):** activated: the files moved from this folder to `.claude/agents/`, the only copy, so the two cannot drift apart. Earlier the same day (D54), the analyst was allowed to change or abolish workflow rules with an archive and roll-back, and the fixer's model became a per-batch choice. **2 Dec (D101):** a fourth agent, the priority watcher, runs on demand at team level only; only people change its file. **3 Dec (analyst P10, P11):** agents load on the team branch `claude/epic-curie-tkkfp5` (not `h1-review`); the analyst runs when a person asks.

# Relay agents (active since 12 Nov, D55)

| File (in `.claude/agents/`) | Role | Tools | Model | Can edit files? |
| --- | --- | --- | --- | --- |
| `fixer.md` | Fixes one batch of at most 5 level-1 issues (or decided level-2 items) | Read, Edit, Write, Grep, Glob, Bash | sonnet by default; opus for code, repairs of reopened issues and text about code state (D54) | Yes, only the files the coordinator names |
| `verifier.md` | Checks a batch it did not write: verified or reopened, with file:line evidence | Read, Grep, Glob, Bash | opus (strongest; correctness) | No. It has no edit tools; Bash is for reading, tests and `check_all.py` |
| `workflow-analyst.md` | Reads the decision ledger and logs when a person asks (the daily task of D69 is off since 2 Dec (D102); decisions-waiting #50); changes or abolishes workflow rules with evidence, archiving the old version first (D54) | Read, Grep, Glob, Edit, Write | opus | Workflow files, except the rules only people may change |
| `priority-watcher.md` | On demand only (D101): compares the team's stated priorities with where its time goes, at team level; orders open AI work | Read, Grep, Glob, Bash, Edit, Write | opus | Only `priorities.md` and the team-level inferred items in `goals.md`. Bash is for reading git history |

## Why

- **Same role on every machine:** prompts no longer drift between Reina's, David's and Steven's sessions.
- **Limits by tools, not only by words:** the verifier cannot edit files.
- **Lessons built in:** the drafts write the relay's lessons into the roles: no typed timestamps or test counts, quoted heredocs, no test-day metrics, and no self-estimated tokens.

## Limits to know

- **The verifier's Bash could still change files** (for example by running a script). The rule is in its instructions, and `git status` after each batch shows any change. Only removing Bash would make it impossible, and then it could not run the tests.
- **Model names** follow Claude Code's agent settings (`sonnet`, `opus`, or `inherit`). Whether a team member's plan offers each model is not checked here.
- **The coordinator is not an agent file.** It is the session of whoever holds the relay, started with `relay-prompt.md`.

## Using them

- **Any Claude Code session on the team branch `claude/epic-curie-tkkfp5`** (or a person's branch made from it, or `main` after a merge) loads them at session start. Pull first, then start a new session if they don't appear.
- **The coordinator starts them by name:** `fixer`, `verifier`, `workflow-analyst`. For a code batch, a repair or text about code state, it passes the strongest model as an override (D54).
- **Changing them:**
  - the workflow analyst may change `fixer.md` and `verifier.md` within its authority (D54);
  - only people change `workflow-analyst.md`, `priority-watcher.md` (D101) and the verifier's independence (no edit tools).
