> **What this file is for:** a proposal, for team decision, on how to run this project from Block 2 onward with coordinated AI agents and a clearer split between people and machines. **New (10 Nov 2026):** the built-in research workflow (v0.8) still applies but is one upstream commit behind. NeuriCo shows that a few mechanical checks and three explicit authority levels do more than extra agent roles. Recommendation: add a thin project-level agent layer now (a verifier first), sync the workflow to upstream, and leave a v0.9 workflow release until after the course. Draft; nothing here is approved or active.

# Multi-agent workflow for the cloud-forecasting project (proposal)

**Status:** draft v0.1 by Reina's AI session, 10 Nov 2026. Not approved. It changes no protocol, contract, criterion or budget. Adopting any part is a project-control decision for the team (AGENTS.md, "Calibrated controls").

**Sources read directly:**
- this repo's workflow: `research-workflow.yaml`, `docs/`, `templates/`;
- Reina's upstream [research-workflow](https://github.com/reinafeng2006/research-workflow) at commit `91949f4`;
- [ChicagoHAI/NeuriCo](https://github.com/ChicagoHAI/NeuriCo), `main` on 10 Nov 2026: `docs/HITL_AUTORESEARCH.md`, `docs/AUTORESEARCH.md`, `config/manager.yaml`, `templates/hitl/*`, `templates/agents/eval_verifier.txt`.

Statements about NeuriCo describe its documents and prompts. Its code was not run.

## 1. Is the built-in research workflow still suitable?

**Yes, as the rulebook.** It is not an engine. The repo copy is v0.8, English, promoted to root paths (D07). Compared with upstream `en/` at `91949f4`, the templates are identical except two. The policy differs in one commit, "Narrow temporary-failure retries and require five fields per budget metric":

| Upstream change missing here | Effect on this project |
| --- | --- |
| A "single transient fault" retry covers only the *same* command failing from a timeout, rate limit or brief outage. Switching tool, library or approach counts as a deviation, not a retry | Relevant to Colab runs (disconnects, GPU quota). Prevents an agent from calling an approach change a "retry" |
| Every budget metric must state source, measured/estimated/unavailable status, scope, check frequency and action on breach (`task-launch.yaml` `budget_admission`) | The Step 2–3 contract budgets are estimates. The five fields make that explicit |

The remaining diffs are language-policy and status-line text, which are irrelevant to the English-only repo.

**Where it fits less well:**

1. **Three people, each with their own AI.** The workflow assumes one coordinator dispatching agents. Here David, Steven and Reina each drive a separate AI (the commit history shows Claude and Codex). `schedule.md` already supplies the missing layer: file owners, hand-offs with fallbacks, and checks by someone other than the author. That is a project adaptation, not a workflow defect.
2. **Nothing enforces anything.** Upstream says so itself: no orchestration, no live budget monitor. Here only git, PR review and the hard-deadline meetings can enforce rules. Section 3 adds cheap mechanical checks.
3. **Process weight compared with a 4-week course project.** Steps 2–4 are compressed into Blocks 1–3. That is allowed if each block records which stage gate it closes (H1 = Step 2 protocol-ready plus Step 3 authorization; H3 and H4 = Step 4 checkpoints; H5 = Step 4 → 5).
4. **Telemetry.** Token use of teammates' AIs is not visible to anyone, so budgets must be labelled "estimated" or "unavailable", never "controlled".

## 2. What to borrow from NeuriCo and what not to

| NeuriCo idea | Borrow? | How, here |
| --- | --- | --- |
| **Three authority levels.** A = human, B = manager, C = worker acting alone but logging non-routine choices. A worker escalates only for scope, evaluation meaning, protected artifacts, budget or risk, or access | **Yes**: the core of the split between people and machines | Section 4 |
| **Judgment separate from mechanism.** Runtime checks files, schemas and protected paths and never judges science | **Yes** | GitHub Actions and tests check interfaces and leakage; people and agents judge (section 3) |
| **A worker cannot advance its own phase.** It requests review; the manager approves or returns feedback | **Yes** | A PR into `main` is the only "finish". It needs a verifier report plus a human approval from a non-author |
| **Sealed, isolated scoring.** The evaluator is fixed before experiments, and producers cannot edit it | **Yes, strongly** | The runner gives `forecast()` only data before `decision_time`. The simulator and margin tuner are owned by David and frozen at H1. Producers never compute their own test-day metrics |
| **Living plan per stage** under `plans/`, updated rather than duplicated | Yes, lightly | One plan section per block in each person's `notes/blockN-<name>.md` |
| **Background-job contract.** No phase finish while a job you started is still running unmonitored | Yes | Colab runs: the person who starts a job owns monitoring it, saves checkpoints, and reports before claiming done |
| **Engagement levels** (hands-off / balanced / hands-on) | Yes | Default "balanced"; "hands-on" for protocol amendments and interpretation (H3, H5) |
| **Cap on manager turns per request** | Yes | Each review gets at most 2 repair rounds, then it escalates to a human |
| **AutoResearch loop:** propose a change, score it, keep it if better | **No** | Keeping changes because the test score improved breaks T3 and T5 and the result-viewing rule. Our ladder is pre-declared |
| Full autonomous pipeline, paper finder, Docker runtime | No | Out of scope for the time left. The cost of installing it exceeds the benefit |

## 3. Proposed architecture

```text
             Team (A-level): Reina · David · Steven, meetings at H1–H5
                     │ approves scope, protocol, budgets, merges, interpretation
        ┌────────────┴──────────────┐
  Coordinator agent (B)        Mechanical checks (no judgment)
  - project/board.md ledger    - CI: interface schemas, column names
  - gate-meeting packets       - CI: leakage tests (T1–T6)
  - hand-off and deadline      - CODEOWNERS: file ownership
    tracking, cut-order alerts - runs.csv append-only, commit recorded
        │ dispatches bounded tasks (task-launch.yaml)
  ┌─────┼─────────────┬───────────────┐
 Producer agents (C)  Verifier agent   Challenger agent
 one per person/module (fresh context, (at H3, H5, and on
 (stat, ML, Chronos,   never the       a disputed result)
  headroom, simulator) author)
```

**Roles (project cards):**

| Role | Run by | Does | Must not |
| --- | --- | --- | --- |
| **Producer** | each person's own AI, on their own branch | write the owner's files; self-check against the interfaces; open a PR with the evidence | edit others' files, tune on test days, approve its own PR |
| **Verifier** | a fresh agent with no design context, started by someone **other than the author**; or the other person's AI | check one PR against a fixed checklist: interfaces conform, T1–T6 hold, one row reproduced from a clean checkout, energy labelled measured or estimated; write `results/reviews/<pr>-verification.md` | fix the code it reviews, or add new criteria midway |
| **Coordinator** | one agent, run by whoever chairs the next gate (rotating) | keep `project/board.md` (task, owner, status, blocking hand-off, budget used, est./measured); flag late hand-offs and apply the pre-approved fallbacks; draft the gate packet (the standard 4-point check from `schedule.md`) | approve gates, change budgets or criteria, merge |
| **Challenger** | a fresh agent at H3 and H5 | rival explanations and wording limits for headline claims, using only authorized results | request new analyses (it can only propose them) |
| **Methods specialist** | ad hoc | e.g. a quantile-regression or energy-measurement question | — |

**Mechanical layer (cheapest automation with the most effect)** — owners in brackets:
1. `src/tests/test_interfaces.py` (David): every file in `data/processed/`, `results/forecasts/`, `results/energy/` and `results/runs.csv` has the frozen columns, UTC timestamps and no NaNs where forbidden.
2. `src/tests/test_leakage.py` (David, with Reina): feed a series whose future values are poisoned (e.g. NaN or 1e12 after `decision_time`). Every `forecast()` must return finite values identical to a run without the poison.
3. `.github/workflows/checks.yml` (David): run 1–2 on each PR. `CODEOWNERS` maps the owner table in `schedule.md`, so GitHub asks the right person.
4. `results/runs.csv`: the runner appends rows and records `code_commit`, and nobody edits rows by hand. A changed row is a new row with a reason.

## 4. Who decides what: people and machines

| Level | Who | Decides | Examples in this project |
| --- | --- | --- | --- |
| **A** | team (or the file owner where marked) | anything that changes the meaning or scope of the study, budgets or authority | outstanding choices (A1, C1, C3, band); protocol and contract amendments; cut order applied; merging to `main`; looking at test results before H1; anything said outside the team |
| **B** | coordinator or verifier agent, within approved rules | accept, return or route work, with no scientific change | return a PR that fails a check; apply a pre-approved fallback; reorder tasks within a block; open an issue for an owner |
| **C** | producer agent, alone, logged | routine implementation within the approved plan | library calls, debugging, refactoring own files, batching, plots of tune-day data |

**Escalation rule for producers** (adapted from NeuriCo's worker escalation policy): continue alone unless the next step would change the research scope, the meaning of a metric, a frozen interface, a protected file, the budget or risk, or data access or licensing. In those cases stop, write the issue in your notes and in `project/board.md`, and ask your human.

**What only people can do:**
- start Colab GPU runs (the agents cannot reach your Colab);
- approve gates;
- the team-level decisions above.

**Where people should stop doing work by hand:**
- format and leakage checks (CI);
- first-pass review (verifier agent);
- tracking hand-offs and deadlines (coordinator);
- drafting gate packets.

**Recommended engagement level:**
- **Balanced** by default: people see a packet at each gate plus immediate pings for A-level issues.
- **Hands-on** for protocol amendments and result interpretation.

## 5. Should we create agents and update the workflow version now?

| Option | Recommendation | Why | Cost |
| --- | --- | --- | --- |
| **Sync the repo's workflow to upstream `91949f4`** (two policy edits, two template edits) | **Yes, now**, with a decision-log entry | Non-substantive; tightens retry and budget rules just before Colab runs | ~15 min |
| **Create a project-level agent layer** (role cards above, the verifier checklist, `project/board.md`) | **Yes**: verifier from Block 2 day 1 (11 Nov), coordinator from H2, challenger at H3 | The schedule already requires a non-author check for every deliverable, and a verifier agent makes that cheap | ~1–2 h setup; ~one review per PR |
| **Mechanical checks (CI, tests, CODEOWNERS)** | **Yes**, but they are David's files: propose them to him | They do most of the enforcement for the least effort | ~2 h for David |
| **Tool-specific agent files** (`.claude/agents/*.md`, Codex `AGENTS.md` sections) | After the team approves the cards | Claude Code loads `.claude/agents/` automatically in every session; adding them before approval would activate an unapproved control | ~30 min |
| **Bump the upstream research workflow to v0.9** (authority levels, multi-person ownership, mechanical layer) | **Not now**, after the course | Needs evidence from Blocks 2–3 that the additions help, and the workflow's own calibration step | — |

## 6. Decisions needed (proposed for H1 or the first Block 2 check-in)

1. Sync the workflow to upstream `91949f4`: yes / no.
2. Adopt the A/B/C authority table (section 4): yes / amend.
3. Verifier agent on every PR into `main` from 11 Nov; who starts it (proposal: the PR's non-author reviewer).
4. Ask David to own the mechanical layer (section 3), or descope it to the leakage test only.
5. Coordinator rotation and `project/board.md`: yes / no.

Until these are approved, the existing rules in `AGENTS.md`, `schedule.md` and `block1/README.md` stay in force unchanged.
