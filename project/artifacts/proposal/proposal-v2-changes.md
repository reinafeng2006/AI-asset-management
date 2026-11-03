# Proposed changes for proposal v2 — for team review

Draft, 2 Nov 2026, from Steven. **Not adopted.** [proposal.md](proposal.md) stays as v1.0 until the team agrees. [proposal-v2.md](proposal-v2.md) shows the whole proposal with these edits applied, as a preview only.

**The change in one sentence.** Keep the bread case and add a second, contrast case, **cloud AI serving**, where the waste (servers left on but idle) and the AI's own cost are both electricity. This lets us find where extra forecasting complexity stops paying off.

**Why.**

- **The bread comparison is lopsided.** Wasted bread is food CO₂ and water; the forecaster's cost is electricity. They need different conversion factors and boundaries, and the forecaster's footprint is likely tiny next to the bread. The bread case alone will probably only show "AI is worth it". That's a fine result, but it can't show a threshold.
- **The cloud case is kWh against kWh.** Idle server energy and forecaster energy are the same unit on the same grid, with no conversion. A real break-even point between model complexity and savings is likely to appear, and it should depend on cluster size.
- **Little extra work.** The same forecasting program and the same four-method ladder run on a second dataset. Only the decision rule's units and the waste conversion change.
- **Real data with few assumptions.** The Azure LLM Inference Trace 2024 (Microsoft, CC-BY) was downloaded and checked on 2 Nov: 27.3 million requests, 12–18 May 2024, with 5,650–24,255 requests per 5 minutes. Idle power of an 8×H100 node is a published measurement (1.86 kW, Latif et al. 2024). The one main assumption is requests per node, which is taken from published benchmarks and tested as a range.

**What it drops.** The supplier/factory order question ("waste avoided counts as avoided production only if supplier orders adjust, so we report both cases"). The bread footprint is reported as the footprint embedded in wasted bread, with no claim about production changes.

---

## Edits, section by section

### Title

> How Much Forecasting Is Enough? Forecast Accuracy, Waste and the AI's Own Energy in Bakery Bread and Cloud AI Serving

### Header

> THE CHILI · Reina Feng (reinafeng2006@uchicago.edu) · Steven Zhang (stevenz66@uchicago.edu) · David Lee (djlee2@uchicago.edu)

(This also completes the first item on the fix list.)

### §1 Project idea: replace the first two paragraphs

> Many operations commit a quantity before demand is known and waste whatever is not used. A supermarket bakes bread before customers arrive. A cloud provider keeps GPU servers switched on before AI requests come in. Both now use AI forecasting to cut that waste. Albert Heijn rolled out an AI baking app, *Bak*, to all stores in 2025 and reports 815,000 kg less bread waste in the second half of that year. Cloud providers use similar forecasts to decide how many servers to keep running.
>
> Adopting AI is usually an easy decision. How complex the AI should be is not, because more complex forecasters use more energy themselves. **Our question is how forecast accuracy translates into waste in each setting, and at what level of model complexity the AI's own energy cost outweighs the waste it avoids.**
>
> We study two cases with the same method. **Bread (company case):** waste is physical, and its cost is the footprint of food made but not eaten. **Cloud AI serving (contrast case):** waste is energy, servers left on but idle, so waste and AI cost are both kWh and can be compared directly.

### §1 Related work: add one sentence, and change the last sentence

> Add: Stojkovic et al. (DynamoLLM, HPCA 2025) and Google's 2025 Gemini energy study show that idle and over-provisioned capacity is a major part of AI serving energy.
>
> Change: "As far as we know, no study…" → "We have not found a study that measures the accuracy–waste link alongside the forecaster's own energy across two settings." (This also covers that fix-list item.)

### §1 Why it is feasible: replace

> Both cases use real demand data. Waste follows arithmetically from a simple decision rule that we state as an assumption. The forecasters' energy is metered while they run. The same forecasting program serves both cases; only the input series and the waste conversion change.

(This also softens "every link is measured", another fix-list item.)

### §2 Data: restructure the table into two columns, Bread and Cloud AI serving

Add these rows on the cloud side:

| Need | Cloud AI serving | Status |
| --- | --- | --- |
| Demand | Azure LLM Inference Trace 2024 (Microsoft, CC-BY), one week; BurstGPT (121 days of Azure OpenAI traffic) for longer training | Azure downloaded and checked; BurstGPT page checked |
| Context | Google Gemini energy paper (2025); DynamoLLM (2025) | Read in summary |
| Waste conversion | Idle 8×H100 node: 1.86 kW, measured (Latif et al. 2024) | Read |
| Capacity rule | Requests per node, from DynamoLLM and ML.ENERGY benchmarks, tested as a range | Figure not yet pulled |

Remove the grid-factor row from the cloud side: both terms are kWh, so a grid factor cancels out. Keep it on the bread side.

### §3 Analysis: edit steps 2, 4 and 5

- **Step 2, add:** "Cloud: servers on = forecast ÷ capacity per node × (1 + buffer); waste = idle node-hours; shortfall = overloaded intervals."
- **Step 4, add:** "Cloud: **net energy = idle kWh + AI kWh**, computed at several cluster sizes to find where each step up in complexity stops paying off."
- **Step 5, delete** the last sentence ("Waste avoided counts as avoided production only if supplier orders adjust…").

### §4 Creativity: replace

> Recovering real bread demand from sales cut off by stockouts; attributing energy to one small forecasting workload; and turning two very different kinds of waste into one comparison of when AI complexity pays off.

### §5 Success criteria: add (4)

> (4) for cloud serving, the cluster size above which each more complex forecaster saves net energy. A result showing that simple methods capture most of the benefit counts.

### §6 Milestones

> | 13 Nov | Both datasets loaded; naive and smoothing baselines run on both |
> | 19 Nov | **Check-in:** first accuracy–waste curves for both cases |
> | 26 Nov | All four methods, energy metered, threshold analysis, sensitivity on buffer, capacity per node, margin and emission factor |

### §7 Results skeleton

- **Figure 1:** show bread and cloud side by side.
- **Add Figure 3:** cloud net energy (idle + AI) against model complexity at several cluster sizes, with the threshold marked.
- **Table 1:** add a cloud column for net kWh.
- **Cannot draw:** add "or Microsoft's".

### §8 Red team

- **Replace** "Waste avoided isn't emissions avoided … We report both cases" with: "**'The bread footprint isn't avoided emissions.'** We report it as the footprint embedded in wasted bread, not as a claim about production changes."
- **Add:** "**'Capacity per node drives the cloud result.'** We test a range from published benchmarks and report the threshold for each."
- **Fallback, add:** "If the Azure week is too short to train on, we train on BurstGPT and test on Azure."

---

## Knock-on effects

- **Length.** The preview is about 1,020 words plus two tables, roughly the same as v1.0. Check it after formatting.
- **Relation to the [v1.1 changes](proposal-v1.1-changes.md).** The two proposals are compatible: v1.1's large pre-trained model can be the fifth rung of the ladder in both cases. Combining them adds about 150 words; the suggested cut is the BurstGPT detail and one related-work study. v1.1's "~1 billion forecasts a day" scale-up still applies to the bread case.
- **[Step 2–3 contract](../../stages/step-2-3-contract.yaml) (draft).** It would need a second dataset (Azure, already downloaded, ~1.1 GB) and the cloud decision rule. It does not need GPU time beyond what v1.1 already asks for.
- **[Data register](../inputs/data-availability.md).** If adopted, add new source rows for the Azure trace, BurstGPT, DynamoLLM and Latif et al.
- **[Accounting inputs](../inputs/accounting-inputs.md) §11.** If adopted, add the cloud conversion (idle node-hours × 1.86 kW) and drop the supplier-adjustment rule.
- **Records.** If adopted, update brief.md (question and scope) and add a decision entry. The current entry D23 only records that this change was proposed.
