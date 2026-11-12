> **What this file is for:** how the project's AI work runs automatically: one person's AI coordinates fixer and verifier agents until its token budget for the session is used, then hands over to the next person's AI through files in the repo. People see only the decisions that can change results. **New (12 Nov 2026):** adopted by the team at the H1 meeting (D51, board AI-27); it replaces the hand-run round-robin review from now on. The leg budget and model choice below are proposed defaults in force until the team sets others.

# Automated relay (v0.1, adopted 12 Nov 2026, D51)

## Why

Most open issues are about internal consistency: code against spec, file formats, documents in sync, tests. An AI can find, fix and check those itself. The people's time goes only to choices that can change a result:
- how each model is built;
- where a parameter comes from and what value it has;
- how the data is obtained and processed;
- how results are measured and read;
- scope and budget.

## Who does what

| Role | Who | Does | Never |
| --- | --- | --- | --- |
| **Coordinator** | The AI session of whoever holds the relay (one at a time) | Runs `check_all.py`, sorts issues by impact, sends batches to a fixer, sends each fix to a fresh verifier, commits after every batch, writes the people's digest, hands over | Fixes research files itself, or verifies its own work |
| **Fixer** | A sub-agent started by the coordinator for one batch | Fixes the listed `auto` issues and runs the tests | Touches issues outside its batch, or decides `decide` issues |
| **Verifier** | A **fresh** sub-agent with no fixer context | Checks each fix against the issue and the evidence: `verified` or `reopened` | Edits files |
| **People** | Reina, David, Steven | Decide `decide` issues from the digest; approve exact versions at gates; set budgets | Read every consistency fix (they may, but don't have to) |

**Where it runs:**
- **One machine at a time.** A relay leg needs no meeting.
- **When the holder's budget is used,** the next person starts the same prompt, and their AI continues from the files.
- **Nothing important lives only in a chat.** All state is in the repo.

## Impact test: who decides an issue?

| Class | Rule | Examples | Who |
| --- | --- | --- | --- |
| `auto` | Fixing it cannot change any number in a result, or it restores what an approved rule already says | Code that doesn't match the spec, wrong file formats, stale references, missing tests, documents out of sync | AI fixes and verifies; listed only in the run log |
| `notify` | An `auto` fix that does change numbers, because the code had a bug relative to the approved spec | A simulator bug that miscounted short minutes | AI fixes and verifies; **listed in the digest** so people know results moved |
| `decide` | It changes how a model is built, a parameter's value or source, how data is obtained or processed, how results are measured or read, or scope or budget | Season length for ETS/ARIMA, the demand measure, the reliability band, the device a model runs on | **People decide.** The AI writes plain-language options, evidence and a recommendation into the digest, and never decides |

**When unsure,** the issue is classed `decide`. An issue reopened twice also becomes `decide`.

## A relay leg, step by step

1. **Take the relay.**
   - Pull `h1-review`.
   - Read `state.md`. If another person holds it and their last update is under 2 hours old, stop.
   - Otherwise write your name and the time (from `date -u`, never typed by hand), then commit and push. If the push fails, someone else took it first: stop.
2. **Free checks.** Run `python project/automation/check_all.py`. Each failure becomes or refreshes an `auto` issue in the register.
3. **Sort.**
   - Class every open issue `auto`, `notify` or `decide` with the impact test.
   - Put `decide` issues in `decisions-waiting.md`.
4. **Fix in batches.**
   - Group the open `auto`/`notify` issues by file, at most 5 per batch.
   - Start one fixer per batch, giving it exact file paths, issue rows and the test command.
5. **Verify.** Start a fresh verifier for that batch with the diff and the issue rows only. Mark each issue `verified` or `reopened`.
6. **Save.**
   - Run `check_all.py` again.
   - Commit (`Relay leg N, batch M (<name>'s AI)`) and push.
   - Add the batch's tokens to `state.md` (sub-agent tokens as **measured** from the tool results; the coordinator's own as **estimated**).
7. **Repeat 4–6** until there are no open `auto`/`notify` issues, or the leg budget is used, or a stop rule fires.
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
- **Model choice (proposal, people decide):** a cheaper model for mechanical fixes and format checks; the strongest model for verifying `notify` fixes and for writing `decide` options.

## What the people read

- **`decisions-waiting.md`:** only `decide` issues and `notify` fixes. Each comes with a plain-language explanation, options, evidence and a recommendation.
- **The board's "Where we are"** and "AI decisions you need to know": unchanged.
- **Everything else** (the register, the run log in `state.md`, `last-check.md`) is there to audit, not required reading.

## Limits

- **Independence is between agents, not between companies.** The verifier is a separate agent with fresh context, but the same model family as the fixer. People still decide every `decide` item and approve exact versions at gates.
- **Budgets are self-reported.** An AI cannot see how much of a person's subscription quota is left. The budget is a self-imposed cap, and saving after every batch covers sudden cut-offs.
- **File ownership (needs a team decision).** Under this proposal, a fixer may fix `auto` issues in anyone's file, and the owner sees the change in the run log. `decide` issues stay with the owner's say.
