# Language and document conventions

## One maintained version

English is the working language for this repository. The former `en/` translations now occupy the root workflow paths. Do not recreate parallel language copies or duplicate live project records. The original bilingual rules and translation manifest are preserved in Git history at commit `9bf701b`; this layout change does not change research gates or grant execution authority. If a substantive ambiguity is discovered, consult that history and seek a human decision rather than silently changing a rule.

## Responsibilities of each location

- `README.md`: navigation and onboarding, not a copy of the research brief.
- `AGENTS.md`: operating instructions for agents.
- `research-workflow.yaml`: structured configuration and policy index.
- `docs/step-*.md`: detailed stage requirements; `docs/shared-controls.md`: cross-stage requirements.
- `templates/`: reusable blank records, never completed project decisions.
- `project/brief.md`: current goals, scope, inputs and open questions.
- `project/decisions.md`: human choices, changes, authorization boundaries and next action.
- `project/stages/`: versioned project contracts; drafts do not authorize execution.
- `project/reviews/` and `project/artifacts/`: create when needed; do not duplicate their contents elsewhere.

Link to the owning record instead of maintaining parallel copies. Preserve stable filenames, keys, IDs, status values and CSV headers. Update affected links and dependencies when moving documents.

## Evidence and status

Keep verification (checking evidence against criteria), validation (fitness for a stated purpose), and human authorization distinct. `pass`, `fail`, `not_verifiable`, `pending`, `draft`, and `proposed_not_authorized` retain their workflow meanings. An authorized exception is not a verification pass. Distinguish measured, estimated and unavailable resource usage.

Substantive rule or scope changes require the approvals specified in the workflow; English editing and document reorganization do not replace those approvals.
