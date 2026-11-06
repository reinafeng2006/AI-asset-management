# AI Use, Finance, and Environmental Impact

Sustainability and Computing team project, team THE CHILI.

**Current focus (since 5 Nov, D25):** in cloud AI serving, which cuts idle-server energy most — a bigger forecaster, a cost-aware training goal, or sharing servers — and when is a bigger forecaster worth its own electricity? Start at [cloud-forecasting/](cloud-forecasting/README.md).

**Next deadline: proposal, 6 November 2026.** Draft: [cloud-forecasting/proposal.md](cloud-forecasting/proposal.md).

## Repository map

| Location | Purpose |
| --- | --- |
| [cloud-forecasting/](cloud-forecasting/README.md) | **Current project: start here** |
| [project/README.md](project/README.md) | Earlier work (Albert Heijn, bread), brainstorm and decision log |
| [project/artifacts/](project/artifacts/) | The proposal, shared inputs, and earlier work by stage |
| [project/schedule.md](project/schedule.md) | Deadlines and the plan by research stage |
| [project/decisions.md](project/decisions.md) | Decision history and next action |
| [project/stages/](project/stages/) | Project-specific contracts and approvals |
| [docs/](docs/) | Reusable workflow policies, one document per stage |
| [templates/](templates/) | Blank forms for creating project records |
| [AGENTS.md](AGENTS.md) | Agent operating instructions |
| [research-workflow.yaml](research-workflow.yaml) | Structured role and workflow configuration |

## Working together

Use English and keep live records in `project/`. Edit the relevant record instead of copying its contents into multiple documents. Templates are blank starting points, not project decisions.

The research question is decided (D25). Detailed method choices come in Step 2, under a contract that is still a draft. See the [decision log](project/decisions.md).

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
