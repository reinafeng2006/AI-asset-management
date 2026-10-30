# AI Use, Finance, and Environmental Impact

Sustainability and Computing team project. **Start with the [project brief](project/brief.md)** for the research goal, scope, and unanswered questions.

**Selected company: Albert Heijn.** Current direction: bakery forecasting/baking plus markdown. Read the [input-feasibility inventory](project/artifacts/bakery-feasibility/input-inventory.md); the next decision is acceptable use of proxies and assumptions.

**Next deadline: two-page proposal, 6 November 2026.** Open [project/README.md](project/README.md) — it indexes the schedule, the role split and each member's own preparation instructions. The [decision worksheet](project/team-discussion.md) remains the register of longer-term open items; the [earlier company screen](project/artifacts/company-screening/report.md) is background, not the current selection.

## Repository map

| Location | Purpose |
| --- | --- |
| [project/README.md](project/README.md) | **Index of all project records; start here** |
| [project/brief.md](project/brief.md) | Current project definition and open questions |
| [project/schedule.md](project/schedule.md) | Course deadlines and the proposal-stage sequence |
| [project/roles.md](project/roles.md) | Three-way work split, overlaps and who decides each |
| [project/prep/](project/prep/) | Step-by-step preparation, one file per role |
| [project/session-agenda.md](project/session-agenda.md) | Fill-in worksheet for the group decision meeting |
| [project/proposal-requirements.md](project/proposal-requirements.md) | Required proposal content, focus statement, two-page budget |
| [project/decisions.md](project/decisions.md) | Decision history and next action |
| [project/stages/](project/stages/) | Project-specific contracts and approvals |
| [project/sources.json](project/sources.json) | Input provenance; historical local paths may require the original workspace |
| [docs/](docs/) | Reusable workflow policies, one document per stage |
| [templates/](templates/) | Blank forms for creating project records |
| [AGENTS.md](AGENTS.md) | Agent operating instructions |
| [research-workflow.yaml](research-workflow.yaml) | Structured role and workflow configuration |

## Working together

Use English and keep live records in `project/`. Edit the relevant record instead of copying its contents into multiple documents. Templates are blank starting points, not project decisions.

The bounded company screen is complete under the approved Step 1 contract. Albert Heijn bakery is the current direction; detailed scope and model design remain open. See the [decision log](project/decisions.md) and [independent review](project/reviews/company-screening.md).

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
