# Proposal requirements and focus

Version 1.0 · 2026-10-29 · requirements taken from the course guidelines, recorded as D15. Dates are in [the schedule](schedule.md).

## Objective of this stage

Establish a credible plan, not a finished model. A proposal that states honestly what the study can and cannot answer is a stronger submission than one implying a calibrated result we do not have.

## Required content

Taken directly from the guidelines:

- Team members with email addresses
- Team name
- Project idea in one paragraph, with background and related work, and why we think it is possible
- Project plan covering:
  - what data we need
  - how we will get it
  - what analysis or study we will do
  - whether we need new ideas or creativity, and in what area
  - how we will know when we have succeeded, and what benefit we expect
  - how we will execute: major steps, timeline with milestones and dates
  - what the result will look like — study and conclusions as a skeleton

The guidelines also ask what a red team would say about the methodology. [The agenda](session-agenda.md) assigns that at item 17, because it is a graded prompt rather than an optional reflection.

The ACM conference template applies to the 10 December writeup, not to this proposal.

## Project focus

> Our project examines the financial and environmental effects of different AI-use configurations in Albert Heijn's bakery forecasting, baking and markdown workflow. We ask how changes in forecasting and markdown decisions affect operating profit, store-level food losses and the associated upstream greenhouse-gas emissions, including a bounded estimate of the added computing cost and energy. We will develop a scenario model grounded in company disclosures and public retail data, distinguish company-specific evidence from external proxies, and use sensitivity analysis to assess how uncertain inputs affect the findings.

Two wording constraints behind this version:

- The computing term is a **bounded estimate** rather than a full account, because the four-input audit did not quantify compute energy and noted that demand forecasting is not necessarily an LLM or token workload.
- The environmental term names **store-level losses and associated upstream emissions** rather than lifecycle emissions generally, because [the verification report](reviews/bakery-feasibility.md) found that the WUR footprint-of-lost-food indicator is an accounting convention and not a causal estimate of emissions avoided by markdowns.

## Two-page budget

Proposals overrun here, so the allocation is explicit: roughly 1,130 words plus one compact table and one small figure.

| Section | Words | Author |
| --- | --- | --- |
| Header: team name, three members, email addresses | 40 | A |
| Project idea, background and related work, why it is possible | 300 | A |
| Data needed and how it will be obtained | 180 | B |
| Analysis and method | 150 | B |
| Outcome metrics and accounting boundaries | 150 | C |
| Where creativity is needed | 60 | A |
| Success criteria | 80 | A with C |
| Milestones, as a table | table | A |
| Results skeleton | 80 | A |
| Risks, fallback and red team | 90 | B and A |

Roles are defined in [roles.md](roles.md).
