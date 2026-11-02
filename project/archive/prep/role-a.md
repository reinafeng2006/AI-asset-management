# Role A — framework and integration: preparation

Your objective: define what the study can answer, so that every quantity the other two go looking for has a stated purpose.

## Before you start

1. [The preparation contract](../../stages/proposal-prep-contract.yaml) is **approved** at revision 1 under AUTH-PREP-01, so this work is authorized. Stay inside its scope: no model building, no paid data, no dataset download beyond a sample. Anything outside it needs its own approval.
2. Read [the brief](../../brief.md), [the bakery input inventory](../../artifacts/step-1/bakery-feasibility/input-inventory.md) and [its verification report](../../reviews/bakery-feasibility.md). The source labels S1 to S6 used below come from the inventory's access ledger.
3. Note the rule that governs all three roles: a number without a source is an assumption, and must be written down as one.
4. Work in `../artifacts/proposal/framework-v0.1.md`.

**Steps 1 to 3 unblock the other two. Do them before your own reading, and finish them the same day.**

## 1. Draw the workflow

Draw four stages and the decisions inside each: demand forecast → baking quantity and the within-day re-bake decision → markdown timing and depth → disposition of what is still unsold.

Mark three things on the drawing:

- where an AI configuration could change a decision
- where money enters or leaves — revenue, procurement, labor, disposal, technology
- where physical mass leaves the system — sold, discounted, donated, animal feed, discarded

A photograph of a hand drawing is acceptable. **Deliverable: one figure.** Wrong is acceptable; absent is not, because the other two are describing quantities that attach to this picture.

## 2. Build the parameter-table skeleton

Walk every arrow in the diagram and ask what number the model needs to traverse it. Write one row per quantity with only the first two columns filled:

| parameter | definition and unit | source | company data / proxy / assumption | limitation | owner |
| --- | --- | --- | --- | --- | --- |

Expect fifteen to twenty-five rows. Leave columns three to six empty — those are B's and C's cells, and filling them yourself is the mistake this structure exists to prevent. Assign an owner per row: data-side quantities to B, money and emissions quantities to C.

## 3. Circulate

Send the diagram and the table to B and C, and say explicitly that the value columns are theirs to fill. **This is the step that unblocks the other two; do not delay it to polish steps 1 and 2.**

## 4. Read S1 in full

The [4 May 2026 Albert Heijn announcement](https://nieuws.ah.nl/albert-heijn-zet-ai-in-op-de-broodafdeling-om-voedselverspilling-tegen-te-gaan/) is in Dutch; browser translation is fine. Build a claims table:

| What the company states | Where | Company claim or established effect | What it licenses us to say |
| --- | --- | --- | --- |

Cover at least: the Bak application, within-day baking adjustment, the bakery markdown rollout, the 815,000 kg reduction in bread waste in own stores in H2 2025, and the expectation of over 2 million kg per year.

Every row in column three should read "company claim." The audit found no baseline, no denominator and no causal identification behind the waste figures. **Do not add the two figures together, and do not divide either by a store count to get a per-store effect.**

## 5. Write three scope options

One short paragraph each, as store scale × assortment breadth × geography. For example: one representative store with a narrow bread assortment in the Netherlands; a store cluster with the full bakery assortment; national with bread only.

For each, state what becomes possible, what becomes unsupportable, and which input it most depends on. **Do not pick one** — that is a group decision, [agenda](../session-agenda.md) #7.

## 6. Draft the baseline statement

Three to four sentences. The non-AI comparator is a **modeled counterfactual**, because S1 shows Albert Heijn already deploys AI in this workflow, so "current practice" is not a non-AI state. Name what the comparator consists of: conventional statistical forecasting plus a fixed markdown schedule.

Write this before anyone drafts prose. It is the single most likely point of attack from a reader.

## 7. Draft the red team and the creativity answer

List the three strongest attacks on the methodology and your response to each. Start from the real vulnerabilities rather than inventing comfortable ones: proxy inputs standing in for company-specific values, a modeled rather than observed counterfactual, and markdown response possibly not identifiable at all.

Then answer the guidelines' creativity question in two sentences. The honest answers are probably inferring latent demand when stockouts censor sales, and allocating computing impact to a single workflow.

## 8. Collect the questions for the instructor

Write the list to ask in class on 5 November. Include the proxy-tolerance question; an instructor's view on acceptable proxying is worth more than a long internal debate.

## 9. Prepare the session

Open [the agenda](../session-agenda.md). Confirm who is bringing the laptop that will hold the answers. Remind the other two that both external lookups must be in flight before discussion starts.

## Bring to the session

Workflow diagram · parameter-table skeleton · S1 claims table · three scope options · baseline statement · red-team list · creativity answer · instructor questions.

## Do not

Pre-decide proxy tolerance, scope, baseline or markdown treatment on your own. Bring options; [the session](../session-agenda.md) exists to settle them.
