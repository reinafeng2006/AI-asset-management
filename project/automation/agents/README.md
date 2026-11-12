> **What this file is for:** the three relay roles (fixer, verifier, workflow analyst) written as Claude Code agent definition files, so every team member's AI starts them with the same rules and tool limits instead of each coordinator writing the prompts on the spot. **New (12 Nov 2026, D54):** the analyst may now change or abolish workflow rules (with an archive and roll-back), and the fixer's model is chosen per batch. Drafts by Reina's AI session; **not active** until the people approve and copy them into `.claude/agents/`.

# Relay agent definitions (drafts)

| File | Role | Tools | Model | Can edit files? |
| --- | --- | --- | --- | --- |
| `fixer.md` | Fixes one batch of at most 5 level-1 issues (or decided level-2 items) | Read, Edit, Write, Grep, Glob, Bash | sonnet by default; opus for code, repairs of reopened issues and text about code state (D54) | Yes, only the files the coordinator names |
| `verifier.md` | Checks a batch it did not write: verified or reopened, with file:line evidence | Read, Grep, Glob, Bash | opus (strongest; correctness) | No. It has no edit tools; Bash is for reading, tests and `check_all.py` |
| `workflow-analyst.md` | Reads the decision ledger and logs at each gate; changes or abolishes workflow rules with evidence, archiving the old version first (D54) | Read, Grep, Glob, Edit, Write | opus | Workflow files, except the rules only people may change |

## Why

- **Same role on every machine:** prompts no longer drift between Reina's, David's and Steven's sessions.
- **Limits by tools, not only by words:** the verifier cannot edit files.
- **Lessons built in:** the drafts write the relay's lessons into the roles: no typed timestamps or test counts, quoted heredocs, no test-day metrics, and no self-estimated tokens.

## Limits to know

- **The verifier's Bash could still change files** (for example by running a script). The rule is in its instructions, and `git status` after each batch shows any change. Only removing Bash would make it impossible, and then it could not run the tests.
- **Model names** follow Claude Code's agent settings (`sonnet`, `opus`, or `inherit`). Whether a team member's plan offers each model is not checked here.
- **The coordinator is not an agent file.** It is the session of whoever holds the relay, started with `relay-prompt.md`.

## How to activate (after approval)

```bash
mkdir -p .claude/agents && cp project/automation/agents/{fixer,verifier,workflow-analyst}.md .claude/agents/
```

Then commit `.claude/agents/` to `h1-review`. The relay prompt and README would then say "start the `fixer` / `verifier` / `workflow-analyst` agent" instead of describing each prompt. From then on, every Claude Code session on that branch loads the agents automatically.
