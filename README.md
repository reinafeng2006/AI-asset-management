# AI Use, Finance, and Environmental Impact

Sustainability and Computing team project, team THE CHILI.

**Current focus (since 5 Nov, D25):** in cloud AI serving, which cuts idle-server energy most — a bigger forecaster, a cost-aware training goal, or sharing servers — and when is a bigger forecaster worth its own electricity? Start at [cloud-forecasting/](cloud-forecasting/README.md).

**Proposal final (v1.3).** Next hard deadline: H1, 10 November 2026 (inputs and protocol frozen). See [cloud-forecasting/schedule.md](cloud-forecasting/schedule.md).

## Repository map

| Location | Purpose |
| --- | --- |
| [cloud-forecasting/](cloud-forecasting/README.md) | **Current project: start here** |
| [project/README.md](project/README.md) | Decision log and the brainstorm that led to the current question |
| [project/decisions.md](project/decisions.md) | Decision history and next action |
| [archive/](archive/README.md) | Outdated work: the Albert Heijn bread project and proposal-week notes |
| [docs/](docs/) | Reusable workflow policies, one document per stage |
| [templates/](templates/) | Blank forms for creating project records |
| [AGENTS.md](AGENTS.md) | Agent operating instructions |
| [research-workflow.yaml](research-workflow.yaml) | Structured role and workflow configuration |

## Working together

Use English. Live records are in `cloud-forecasting/` and `project/decisions.md`. Edit the relevant record instead of copying its contents into multiple documents. Templates are blank starting points, not project decisions.

The research question is decided (D25). Detailed method choices are settled in Block 1 (Step 2); the Step 2–3 contract is being redrafted for the cloud study. See the [decision log](project/decisions.md).

For agent initialization, read `AGENTS.md`, `research-workflow.yaml`, [shared controls](docs/shared-controls.md), and the current stage policy, then read existing project records and follow the current interaction preference in `AGENTS.md`.

## Workflow

1. [Define and select a question](docs/step-1.md)
2. [Compare methods and finalize the protocol](docs/step-2.md)
3. [Prepare implementation and validate a small run](docs/step-3.md)
4. [Execute and analyze](docs/step-4.md)
5. [Synthesize and finalize deliverables](docs/step-5.md)
6. [Deliver, archive, and close](docs/step-6.md)

The workflow is a specification, not an automatic agent runner or budget monitor. Independent review, execution controls, and telemetry depend on the host environment.

There is one maintained English version. The previous bilingual layout is preserved in Git history at commit `9bf701b`. See [document conventions](docs/language-policy.md) for editing rules.
