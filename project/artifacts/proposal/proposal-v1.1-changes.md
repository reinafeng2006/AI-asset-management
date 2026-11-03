# Proposed changes for proposal v1.1 — for team review

Draft, 2 Nov 2026. **Not adopted.** [proposal.md](proposal.md) stays as v1.0 until the team agrees; then these edits are applied in the fix round together with the [fix list](../../proposal-requirements.md#fix-list).

**The change in one sentence.** Add a fifth, much larger forecasting model, and use Albert Heijn's published forecast volume (~1 billion forecasts a day) to ask whether moving to bigger AI would be worth its own carbon and water footprint.

**Why.** With four small models, the computing side will almost certainly be negligible, and that is predictable. A large pre-trained model at Albert Heijn's scale makes the trade-off real. Evidence: [data register §3.7](../inputs/data-availability.md#37-forecasting-system-behind-bak), sources S28–S32 (vendor material, orientation only).

---

## Edits, section by section

### Title

> Does Better Forecasting Mean Less Bread Waste — and Is Bigger AI Worth It? Accuracy, Waste and Computing Footprint behind Albert Heijn's Bakery Forecasts

### §1 Project idea — add after the first paragraph

> Bak's model is not published. What is published is the system around it: an in-house machine-learning forecast on Microsoft Azure and Databricks that makes about a billion predictions a day for more than 15 million store-item combinations (Microsoft 2024; Databricks 2025; vendor sources). Forecasting at this scale uses classic machine learning, not generative AI. Retail is now being offered large pre-trained forecasting models, so a practical question arises: would a bigger model be worth its own footprint?

### §1 — replace the bold question

> **Our question is how much forecast accuracy actually reduces bread waste and stockouts, and at what model size the computing footprint of forecasting — at Albert Heijn's scale of about a billion forecasts a day — starts to cancel the waste it avoids.**

### §2 Data — add two rows

| Need | Source | Status |
| --- | --- | --- |
| Albert Heijn's forecasting scale | Microsoft (2024) and Databricks (2025) customer stories: ~1 billion forecasts/day | Vendor sources; used only to scale up, labelled |
| Pre-trained forecasting model | A public time-series foundation model (e.g. Amazon Chronos-Bolt or Google TimesFM), open weights | Free; model and version chosen in Step 2 |

### §3 Analysis — edit step 1 and step 4, add step 6

- **Step 1, add:** "…a small neural network, **and a large pre-trained forecasting model used without retraining (and, if time allows, fine-tuned)**. Our ladder spans the range Bak could sit on; we assume rung 3 (gradient boosting) is closest to what Albert Heijn runs, since its model is not published."
- **Step 4, replace with:** "We meter the energy to train and run each method (CodeCarbon, with GPU power readings for the large model) and express it **per 1,000 forecasts**, plus training once. We convert it with the grid factor and a data-center overhead range."
- **New step 6, Scale-up:** "Energy per forecast × ~1 billion forecasts a day gives each rung's yearly computing footprint at Albert Heijn's scale. We compare it with the waste avoided **per forecast** (per store-item-day), which needs no national bread volume. The scale-up is an illustration: the billion covers all products and our per-forecast cost may not transfer to Azure."

### §5 Success criteria — add

> (4) the **break-even**: how much waste each forecast must avoid for the large model's footprint to pay for itself, in carbon and in water.

### §6 Milestones — change 26 Nov

> | 26 Nov | All five methods (large model zero-shot; fine-tuning if time allows), energy metered per 1,000 forecasts, scale-up and sensitivity |

### §7 Results skeleton — add

- **Figure 3:** computing footprint vs waste avoided, per forecast, for each rung, with the break-even line.
- **Table 1:** add a row for the large model and a column "yearly footprint at ~1 billion forecasts/day".

### §8 Red team — add

- **"Albert Heijn doesn't use a large model."** Correct, as far as is published. Rung 5 tests the expensive end of the range, which is the decision retailers now face. It is not a reconstruction of Bak.
- **"A laptop or notebook GPU isn't Azure."** We report a range using data-center overhead factors, and compare rungs with each other on the same hardware.
- **"A billion a day is vendor marketing."** It is used only for the scale-up, and labelled as such.

---

## Knock-on effects

- **Length.** These edits add roughly 200 words to a draft already over two pages. Suggested cuts: shorten related work to three studies, and merge §4 into §3.
- **[Step 2–3 contract](../../stages/step-2-3-contract.yaml) (draft).** The large model runs in Step 4, so no change is needed now. Step 4's contract will need free GPU notebook time.
- **Records.** If adopted, update brief.md (question and scope) and add a decision entry.
