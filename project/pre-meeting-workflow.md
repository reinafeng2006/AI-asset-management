# Pre-meeting workflow: step-by-step instructions

Version 1.0 · 2026-10-29 · prepares the group session in [proposal-plan.md](proposal-plan.md) section 6.

**Prerequisite.** [The preparation contract](stages/proposal-prep-contract.yaml) is draft and unapproved. Approve it, or agree an alternative scope, before starting step 1 of any role. The earlier screening authorization and D14 do not cover this work.

**Who does what.** Role A is framework and integration, role B is data and method, role C is outcomes and accounting. See [the work split](proposal-plan.md) section 3. Assign by fit.

**Record as you go.** Each role writes into its own file so concurrent work never collides:

- A → `project/artifacts/proposal/framework-v0.1.md`
- B → `project/artifacts/proposal/data-go-no-go.md`
- C → `project/artifacts/proposal/accounting-inputs.md`

## Step 0 — everyone, before anything else (~30 min)

1. Read [the brief](brief.md), [the bakery input inventory](artifacts/bakery-feasibility/input-inventory.md), [its verification report](reviews/bakery-feasibility.md), and the course guidelines PDF.
2. Note the source labels S1 to S6 in the inventory's access ledger. The instructions below refer to them.
3. Note the one rule that governs all three roles: a number without a source is an assumption, and must be written down as one.

Then start your own role. Roles B and C cannot begin before A circulates the input list in step A3, so A goes first and should finish A1 to A3 the same day.

---

## Role A — framework and integration

Estimated 2.5 to 3 hours. Steps A1 to A3 unblock the other two, so do them before your own reading.

### A1. Draw the workflow (30 min)

Draw four stages and the decisions inside each: demand forecast → baking quantity and the within-day re-bake decision → markdown timing and depth → disposition of what is still unsold.

Mark three things on the drawing:

- where an AI configuration could change a decision
- where money enters or leaves (revenue, procurement, labor, disposal, technology)
- where physical mass leaves the system (sold, discounted, donated, animal feed, discarded)

A photograph of a hand drawing is acceptable. **Deliverable: one figure.** Wrong is acceptable; absent is not, because the other two are describing quantities that attach to this picture.

### A2. Build the parameter table skeleton (45 min)

Walk every arrow in the diagram and ask what number the model needs to traverse it. Write one row per quantity with only the first two columns filled:

| parameter | definition and unit | source | company data / proxy / assumption | limitation | owner |
| --- | --- | --- | --- | --- | --- |

Expect 15 to 25 rows. Leave columns 3 to 6 empty — those are B's and C's cells, and filling them yourself is the mistake this structure exists to prevent. Assign an owner per row: data-side quantities to B, money and emissions quantities to C.

### A3. Circulate (5 min)

Send the diagram and the table to B and C, and say explicitly that the value columns are theirs to fill. **This is the step that unblocks the other two; do not delay it to polish A1 or A2.**

### A4. Read S1 in full (30 min)

The [4 May 2026 Albert Heijn announcement](https://nieuws.ah.nl/albert-heijn-zet-ai-in-op-de-broodafdeling-om-voedselverspilling-tegen-te-gaan/) is in Dutch; browser translation is fine. Build a claims table:

| What the company states | Where | Company claim or established effect | What it licenses us to say |
| --- | --- | --- | --- |

Cover at least: the Bak application, within-day baking adjustment, the bakery markdown rollout, the 815,000 kg reduction in bread waste in own stores in H2 2025, and the expectation of over 2 million kg per year.

Every row in column 3 should read "company claim." The inventory found no baseline, no denominator and no causal identification behind the waste figures. Do not add the 815,000 kg and the 2 million kg figures together, and do not divide either by a store count to get a per-store effect.

### A5. Write three scope options (30 min)

One short paragraph each, as store scale × assortment breadth × geography. For example: one representative store with a narrow bread assortment in the Netherlands; a store cluster with the full bakery assortment; national with bread only. For each, state what becomes possible, what becomes unsupportable, and which input it most depends on. **Do not pick one** — this is group worksheet item 4.

### A6. Draft the baseline statement (15 min)

Three to four sentences. The non-AI comparator is a **modeled counterfactual**, because S1 shows Albert Heijn already deploys AI in this workflow, so "current practice" is not a non-AI state. Name what the comparator consists of: conventional statistical forecasting plus a fixed markdown schedule.

This is the single most likely point of attack from a reader, so write it before anyone drafts prose.

### A7. Draft the red team and the creativity answer (30 min)

List the three strongest attacks on the methodology and your response to each. Start from the real vulnerabilities rather than inventing comfortable ones: proxy inputs standing in for company-specific values, a modeled rather than observed counterfactual, and markdown response possibly not identifiable at all.

Then answer the guidelines' creativity question in two sentences. The honest answers are probably inferring latent demand when stockouts censor sales, and allocating computing impact to a single workflow.

### A8. Collect the questions for the instructor (10 min)

Write the list to ask in class on 5 November. Include the proxy-tolerance question, since an instructor's view on acceptable proxying is worth more than a long internal debate.

### A9. Prepare the session (10 min)

Print or open [the worksheet](proposal-plan.md) section 6. Confirm who is bringing the laptop that will hold the answers. Send a one-line reminder that the two external lookups must be in flight before discussion starts.

---

## Role B — data and method

Estimated 3 to 4 hours. You own the go/no-go decision outright; you are not writing a recommendation for someone else to adjudicate.

### B1. Set up (15 min)

Python with `pandas` and `datasets`. Create `project/artifacts/proposal/data-go-no-go.md` and keep notes in it as you work, not afterwards.

### B2. Load a real sample (30 min)

[FreshRetailNet-50K](https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K), CC BY 4.0. Load one split, keep it small. Record: row count, column names and dtypes, date range, and the first twenty rows.

Work from rows, not from the dataset card. The card has already been read; what is missing is verification against actual data.

### B3. Audit the fields against a checklist (45 min)

Record an actual number or an explicit "absent" for each:

1. Is there a discount or price field? Name it, give its range and its missing rate.
2. Stockout flags: which columns, what fraction of rows are flagged, and are they per hour or per day?
3. Granularity: hourly, daily, or both, and how the two relate.
4. Category encoding: how many distinct categories, and can anything bakery-like be identified at all?
5. Store identifiers: how many stores, and how many observations per store?
6. Missing values per column.

Item 1 is the one C is waiting on. Answer it first and send it as soon as you have it, because it feeds the markdown decision.

### B4. Write the normalization statement (15 min)

Sales are multiplied by a global normalization coefficient. In your own words, state what that **forbids** — recovering absolute loaves or kilograms, and converting quantities directly to euro revenue — and what it still **permits**: comparing forecasting methods by relative error, the shape of within-day and weekly demand, and stockout incidence.

This paragraph is what prevents C from pricing per-item euros against scale-free sales.

### B5. Run one naive baseline (45 min)

Hold out the last N days chronologically; never shuffle. Use a trivial predictor such as same weekday last week. Report one error metric (MAE or WAPE) plus bias, and write down the split definition alongside it.

Do not tune anything. The purpose is to prove the pipeline runs end to end, which is the most persuasive single fact you can bring.

### B6. State a position on censored demand (15 min)

Sales during a stockout understate demand. Choose one treatment — exclude those periods, mask them, or treat them as a lower bound — and justify it in three sentences. Record it as a method decision, since it will reappear in the final writeup.

### B7. Check the fallback from metadata only (20 min)

Read the [Zenodo README](https://zenodo.org/records/19139261/files/README.md?download=1) and [source and license note](https://zenodo.org/records/19139261/files/source_and_license.txt?download=1) for the TU Wien release. Confirm whether it has the same absolute-scale limitation. **Do not download the 820 MB archive.**

Then write the trigger condition as an if-then sentence, for example: if no usable discount field exists and stockout flags cover less than some stated fraction, switch to synthetic demand anchored to the WUR loss rate.

### B8. Specify the compute cost and energy method (30 min)

Name the likely model family first. Demand forecasting of this kind is usually gradient-boosted trees or a classical time-series model, not an LLM, and assuming tokens would overstate the computing footprint.

Then specify how you would measure or estimate: wall-clock time plus hardware power draw, or a cited per-inference figure. Separate training, inference and hosting. Finally, state what you will **not** claim — most likely the embodied impact of hardware you do not control.

### B9. Write the go/no-go memo (30 min)

One page, in this order: verdict (go or no-go) · fields inspected with the numbers from B3 · the normalization limitation · the baseline error number and its split · the censoring position · the fallback and its trigger · the compute method · technical risks with mitigations.

**Stop conditions.** Do not download the large archive, do not tune a model, and do not extend past four hours. If you run out of time, bring partial findings labelled as partial; an honest incomplete audit is usable at the session and a rushed complete-looking one is not.

---

## Role C — outcomes and accounting

Estimated 3 to 4 hours. Step C1 goes first regardless of how you order the rest, because it is the only item whose turnaround you do not control.

### C1. File the library request now (15 min)

Knox et al. (2026), *Navigating the Waste-Markdown Tradeoff: A Field Experiment*. [University record](https://research.tilburguniversity.edu/en/publications/navigating-the-waste-markdown-tradeoff-a-field-experiment-compari/), SSRN abstract 7048139. The full text returned 403 during the earlier audit, so request it through the UChicago library proxy or interlibrary loan.

Record the time you filed the request. This is a field experiment on exactly our question and is the highest-value missing document in the project.

### C2. Verify the WUR figures yourself (45 min)

Open [the 2025 retail monitor](https://backend.wur.nl/sites/default/files/2026-07/WFBR%20Monitor%20Voedselverspilling%20NL%20retail%202025%20rapport%20v2.pdf) and confirm three things directly, recording the printed page and the exact wording:

1. Table 2, printed page 6: bread 5.2%, pastries 5.5%.
2. Printed page 3 footnote: procurement volume equals sales plus food losses.
3. Pages 1 to 4: the destination categories, and how loss is distinguished from waste, noting that animal-feed diversion is excluded from waste but can remain within losses.

Verify rather than inherit. Also note for the group that this is a participating-retailer sector rate, not an Albert Heijn rate and not a non-AI baseline.

### C3. Write the profit identity (30 min)

Full-price revenue + markdown revenue − procurement or production cost − incremental labor − disposal cost − technology cost.

Write the two no-double-count rules underneath it explicitly:

- Do not subtract lost-sales revenue if lower realized revenue already captures it.
- Do not add avoided write-offs on top of a procurement saving that is already counted.

Then list which terms you have a source for and which are currently empty.

### C4. Write the emissions and loss accounting (30 min)

Keep two separate results: store-level food losses in kilograms, and upstream emissions. Do not blend them into one score.

State the boundary question you want the group to answer: cradle to store gate, or further downstream. Note the distinction that matters for interpretation — avoiding production of bread that was never needed is not the same consequence as selling at a discount bread that already exists.

### C5. Find one bread emission factor (30 min)

Candidates include the RIVM Dutch food footprint data, Poore and Nemecek, or Agri-footprint. Record value, unit, **lifecycle boundary**, source and date. The boundary matters more than the number; a factor without a stated boundary is unusable.

### C6. Handle surplus destinations (20 min)

List the destinations: discounted sale, donation, animal feed, disposal. Note that WUR provides sector shares, and that transferring them to Albert Heijn requires a sensitivity check rather than a point assumption. Propose a range to test instead of a single split.

### C7. Record real SKU prices (30 min)

Five bread SKUs from the Albert Heijn site, for example [Volkoren heel](https://www.ah.nl/producten/product/wi112356/volkoren-heel). For each: product name, URL, price in euro, weight in grams, the date you looked, and whether a promotion was active.

Label the set clearly: these are shelf prices, not procurement costs.

### C8. Look for a margin (20 min)

Search for a documented Dutch supermarket bread gross margin. If you cannot find one, record a bounded range with whatever sources you do have and label it an assumption. Note in your file that the group's net margin cannot stand in for a bread gross margin.

### C9. Reach the markdown verdict (20 min)

Answer in one word, yes or no: can a markdown price response be identified for this setting? Then justify it in three sentences. Observational price-sales correlation is confounded by freshness, inventory level and time of day, so co-occurrence of discounts and sales in a dataset is not identification.

If the Knox paper has not cleared the library in time, that is a real answer: **not established in time**, which moves markdown into bounded sensitivity analysis. It does not stall the session.

### C10. Fill your cells and rank the uncertainties (30 min)

Take A's parameter table and fill columns 3 to 6 for every row you own. Classify each as company data, proxy or assumption — a row with no honest classification stays an assumption.

Then rank the five parameters that most move the result, with one sentence each on why. This drives the sensitivity section of the proposal.

---

## Bring to the session

| Role | Brings |
| --- | --- |
| A | Workflow diagram · parameter table skeleton · S1 claims table · three scope options · baseline statement · red-team list · creativity answer · instructor questions |
| B | Go/no-go memo with a verdict · the B3 field numbers · normalization statement · one baseline error number and its split · fallback trigger · compute method |
| C | Verified WUR figures with page numbers · both accounting identities · emission factor with its boundary · five SKU prices · margin range · markdown verdict · filled parameter cells · top five uncertainties |

## Do not do these before the session

- **Do not pre-decide the four group items alone:** proxy tolerance (T07), scope, baseline, markdown treatment. Bring options; the session exists to settle them.
- **Do not write proposal prose.** Worksheet items 8 to 10 can still change the configurations, which would invalidate all three members' sections at once.
- **Do not fill a parameter value you cannot source.** An honest "assumption" is worth more than a plausible number, and the verification report already records which quantities cannot be established.
- **Do not download the 820 MB archive** unless the fallback trigger has actually fired.

Two verdicts are expected to arrive settled, because they are individually owned: B's dataset go/no-go, and C's markdown-response verdict. Everything else is the group's.
