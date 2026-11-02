# Role B — data and method: preparation

Your objective: decide, with inspected evidence, whether available data supports the forecasting and inventory analysis, and name the fallback if it does not. **You own the go/no-go decision outright** — it is not a recommendation for someone else to adjudicate.

## Before you start

1. [The preparation contract](../../stages/proposal-prep-contract.yaml) is **approved** at revision 1 under AUTH-PREP-01, so this work is authorized. Stay inside its scope: no model building, no paid data, no dataset download beyond a sample. Anything outside it needs its own approval.
2. Read [the brief](../../brief.md), [the bakery input inventory](../../artifacts/step-1/bakery-feasibility/input-inventory.md) and [its verification report](../../reviews/bakery-feasibility.md). The source labels S1 to S6 used below come from the inventory's access ledger.
3. Note the rule that governs all three roles: a number without a source is an assumption, and must be written down as one.
4. You need role A's parameter-table skeleton before step 3 is meaningful. Steps 1 and 2 can start without it.

## 1. Set up

Python with `pandas` and `datasets`. Create `../artifacts/proposal/data-go-no-go.md` and keep notes in it **as you work**, not afterwards.

## 2. Load a real sample

[FreshRetailNet-50K](https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K) [S3], CC BY 4.0. Load one split and keep it small. Record: row count, column names and dtypes, date range, and the first twenty rows.

Work from rows, not from the dataset card. The card has already been read; what is missing is verification against actual data.

## 3. Audit the fields

Record an actual number or an explicit "absent" for each:

1. Is there a discount or price field? Name it, give its range and its missing rate.
2. Stockout flags: which columns, what fraction of rows are flagged, and are they per hour or per day?
3. Granularity: hourly, daily, or both, and how the two relate.
4. Category encoding: how many distinct categories, and can anything bakery-like be identified at all?
5. Store identifiers: how many stores, and how many observations per store?
6. Missing values per column.

**Item 1 is what role C is waiting on. Answer it first and send it as soon as you have it**, because it feeds the markdown decision.

## 4. Write the normalization statement

Sales are multiplied by a global normalization coefficient. In your own words, state what that **forbids** — recovering absolute loaves or kilograms, and converting quantities directly to euro revenue — and what it still **permits**: comparing forecasting methods by relative error, the shape of within-day and weekly demand, and stockout incidence.

This paragraph is what prevents C from pricing per-item euros against scale-free sales.

## 5. Run one naive baseline

Hold out the last N days chronologically; never shuffle. Use a trivial predictor such as same weekday last week. Report one error metric — MAE or WAPE — plus bias, and write down the split definition alongside it.

**Do not tune anything.** The purpose is to prove the pipeline runs end to end, which is the most persuasive single fact you can bring to the session.

## 6. State a position on censored demand

Sales during a stockout understate demand. Choose one treatment — exclude those periods, mask them, or treat them as a lower bound — and justify it in three sentences. Record it as a method decision; it will reappear in the final writeup.

## 7. Check the fallback from metadata only

Read the [Zenodo README](https://zenodo.org/records/19139261/files/README.md?download=1) and [source and license note](https://zenodo.org/records/19139261/files/source_and_license.txt?download=1) for the TU Wien release [S4]. Confirm whether it has the same absolute-scale limitation. **Do not download the 820 MB archive.**

Then write the trigger condition as an if-then sentence. For example: if no usable discount field exists and stockout flags cover less than some stated fraction of rows, switch to synthetic demand anchored to the WUR loss rate.

## 8. Specify the compute cost and energy method

Name the likely model family first. Demand forecasting of this kind is usually gradient-boosted trees or a classical time-series model, **not an LLM**, and assuming a token workload would overstate the computing footprint.

Then specify how you would measure or estimate: wall-clock time plus hardware power draw, or a cited per-inference figure. Separate training, inference and hosting. Finally, state what you will **not** claim — most likely the embodied impact of hardware you do not control.

## 9. Write the go/no-go memo

One page, in this order:

1. Verdict: go or no-go.
2. Fields inspected, with the numbers from step 3.
3. The normalization limitation.
4. The baseline error number and its split definition.
5. The censoring position.
6. The fallback and its trigger.
7. The compute cost and energy method.
8. Technical risks with mitigations.

## Bring to the session

Go/no-go memo with a verdict · the step 3 field numbers · normalization statement · one baseline error number and its split · fallback trigger · compute method.

## Stop conditions

Do not download the large archive, and do not tune a model. If you run out of time, bring partial findings **labelled as partial** — an honest incomplete audit is usable at the session, and a rushed complete-looking one is not.
