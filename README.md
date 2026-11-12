> **What this file is for:** the front door of the repository: what the team is studying, where to start reading, and where every kind of record lives. **New (12 Nov 2026, D57):** rewritten after the repo restructure; `project/README.md` was folded in here, and outdated material moved to `archive/`.

# AI Use, Finance, and Environmental Impact

Sustainability and Computing team project, team THE CHILI (David, Steven, Reina).

**The question (D25):** in cloud AI serving, which cuts idle-server energy most — a bigger forecaster, a smarter 99% goal, or sharing servers — and when is a bigger forecaster worth its own electricity?

**Where we are:** see the [board](project/board.md) ("Where we are"), or its [page view](https://claude.ai/artifact/WoXhAJ4m3YKEX7CnjrXHnH).

## Start here

| You are… | Read, in order |
| --- | --- |
| A team member catching up | [board](project/board.md) "Where we are" → your rows in [decisions-waiting.md](project/automation/decisions-waiting.md) → [cloud-forecasting/README.md](cloud-forecasting/README.md) (file map) |
| Working on method | [protocol.md](cloud-forecasting/protocol.md) → [models.md](cloud-forecasting/models.md) → [interfaces.md](cloud-forecasting/interfaces.md) |
| An AI running a relay leg | [relay-prompt.md](project/automation/relay-prompt.md) → [automation README](project/automation/README.md) → [state.md](project/automation/state.md) → [decisions-waiting.md](project/automation/decisions-waiting.md) → open rows of the [issue register](cloud-forecasting/meetings/pre-block2-review.md) |

## Repository map

| Location | What is there |
| --- | --- |
| [cloud-forecasting/](cloud-forecasting/README.md) | The study: protocol, models, interfaces, data, code, parameters, schedule |
| [project/board.md](project/board.md) | Where we are, and every important AI decision in plain language |
| [project/decisions.md](project/decisions.md) | Every decision by ID, with an index at the top |
| [project/automation/](project/automation/README.md) | The relay: how AI agents fix and verify work, what waits for people, the zero-token checks |
| [project/stages/](project/stages/) | The Step 2–3 contract and its check registry |
| [project/workflow-field-log.md](project/workflow-field-log.md) | Evidence for Reina's research-workflow project: how each practice performed here |
| [.claude/agents/](.claude/agents/) | The three relay agents (fixer, verifier, workflow analyst) |
| [archive/](archive/README.md) | Finished or superseded material, kept for reference. Nothing there guides current work unless a live file says so |
| [AGENTS.md](AGENTS.md), [research-workflow.yaml](research-workflow.yaml), [docs/](docs/), [templates/](templates/) | The calibrated six-stage research workflow this project follows |

## Rules that hold everywhere

- Use English. Keep one live copy of each record; link to it instead of copying.
- Work that produces evidence needs an approved contract ([project/stages/](project/stages/)).
- A decision is never edited after it is recorded; IDs (D, R, T, AI) are never reused.
- Moved files go to `archive/` with `git mv` and a row in [archive/README.md](archive/README.md); `project/automation/check_all.py` fails on any broken relative link.

## The workflow

1. [Define and select a question](docs/step-1.md)
2. [Compare methods and finalize the protocol](docs/step-2.md)
3. [Prepare implementation and validate a small run](docs/step-3.md)
4. [Execute and analyze](docs/step-4.md)
5. [Synthesize and finalize deliverables](docs/step-5.md)
6. [Deliver, archive, and close](docs/step-6.md)

The workflow is a specification, not an automatic runner. The bilingual originals are in Git at commit `9bf701b` (D07); editing conventions are in [docs/language-policy.md](docs/language-policy.md).
