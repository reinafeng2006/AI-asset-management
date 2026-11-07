> **Preview, not adopted.** This is proposal.md v1.0 with the edits in [proposal-v2-changes.md](proposal-v2-changes.md) applied, for team review.

# How Much Forecasting Is Enough? Forecast Accuracy, Waste and the AI's Own Energy in Bakery Bread and Cloud AI Serving

**THE CHILI** · Reina Feng (reinafeng2006@uchicago.edu) · Steven Zhang (stevenz66@uchicago.edu) · David Lee (djlee2@uchicago.edu)
CMSC 29520 Sustainability and Computing · Project proposal · 6 November 2026

## 1. Project idea

Many operations commit a quantity before demand is known and waste whatever is not used. A supermarket bakes bread before customers arrive. A cloud provider keeps GPU servers switched on before AI requests come in. In both cases, companies now use AI forecasting to reduce the waste. Albert Heijn (AH), the largest Dutch supermarket chain, rolled out an AI baking app called *Bak* to all stores in 2025 and reports 815,000 kg less bread waste in the second half of that year. Cloud providers use similar forecasts to decide how many servers to keep running.

Adopting AI is usually an easy decision. **How complex the AI should be** is not, because more complex forecasters use more energy themselves. **Our question is how forecast accuracy translates into waste in each setting, and at what level of model complexity the AI's own energy cost outweighs the waste it avoids.**

We study two cases with the same method:

- **Bread (company case).** Waste is physical, wasted bread, and its environmental cost is the footprint of food that was made but not eaten.
- **Cloud AI serving (contrast case).** Waste is energy: servers left on but idle. Here the waste and the AI's cost are both kWh, so they can be compared directly.

We expect the AI's energy to be negligible next to bread waste, but large enough in cloud serving that a real threshold appears. Comparing the two shows when "more AI" stops being worth it.

**Related work.** Huber and Stuckenschmidt (2017–2021) show that machine learning beats classical forecasting for a German bakery chain, but report accuracy, not waste. Wang et al. (2025) show that ignoring stockouts biases demand forecasts down by about 7%. Knox et al. (2026) find in a field experiment that AI markdown systems at a European chain range from cutting waste by 16% to increasing it. Stojkovic et al. (DynamoLLM, 2025) and Google's 2025 Gemini study show that idle and over-provisioned capacity is a major part of AI serving energy. We have not found a study that measures the accuracy–waste link alongside the forecaster's own energy across two settings.

**Why it is feasible.** Both cases use real demand data. Waste follows arithmetically from a simple decision rule that we state as an assumption. The forecasters' energy is metered while they run. The same forecasting program serves both cases; only the input series and the waste conversion change.

## 2. Data and how we get it

| Need | Bread | Cloud AI serving |
| --- | --- | --- |
| Demand | Daily store-level sales, Corporación Favorita "BREAD/BAKERY" family (Kaggle); FreshRetailNet-50K as fallback | **Azure LLM Inference Trace 2024** (Microsoft, CC-BY): 27.3M requests, 12–18 May 2024, **downloaded and checked**; BurstGPT (121 days of Azure OpenAI traffic) for longer training |
| Company context | AH press release (May 2026); WUR 2025 monitor (bread loss 5.2% of procurement) | Google Gemini energy paper (2025); DynamoLLM (2025) |
| Waste conversion | Loaf weight and prices from ah.nl (about 800 g, €0.99–2.69); carbon 1.7 kgCO₂e/kg (WUR, RIVM-based; boundary to confirm); water from the RIVM indicator | Idle power of an 8×H100 node: **1.86 kW measured** (Latif et al. 2024) |
| Capacity rule | Bake = forecast + buffer | Requests per node from published benchmarks (DynamoLLM, ML.ENERGY), tested as a range |
| AI energy | Metered (CodeCarbon / GPU power readings) | Same |

Bread results are reported as relative changes, because the sales are not AH's own.

## 3. Analysis

1. **Forecasting ladder.** Four methods of increasing complexity on a chronological train/test split: naive (same period last week or last hour), exponential smoothing, gradient boosting with calendar features, and a small neural network. We record error (WAPE) and bias.
2. **Decision rule and waste.** Bread: bake = forecast × (1 + buffer); waste = leftover loaves; shortfall = unmet demand. Cloud: servers on = forecast ÷ capacity per node × (1 + buffer); waste = idle node-hours; shortfall = overloaded intervals. Days when bread sold out are treated as censored demand.
3. **Accuracy–waste relationship.** We plot forecast error against waste and shortfall for each method, then vary the buffer to compare methods **at the same availability**.
4. **AI energy and the threshold.** We meter each method's training and running energy. Bread: waste is converted to kgCO₂e and litres of water and reported **side by side** with the AI's carbon and water, not netted. Cloud: **net energy = idle kWh + AI kWh**, computed at several cluster sizes to find where each step up in complexity stops paying off.

## 4. Where creativity is needed

Recovering real bread demand from sales cut off by stockouts; attributing energy to one small forecasting workload; and turning two very different kinds of waste into one comparison of when AI complexity pays off.

## 5. Success criteria and expected benefit

The project succeeds if we produce: (1) measured accuracy–waste curves for both cases; (2) waste per method at equal availability; (3) for bread, the ratio of the AI's carbon and water to the bread waste avoided; and (4) for cloud serving, the cluster size above which each more complex forecaster saves net energy. A result showing that simple methods capture most of the benefit counts. The benefit is a transparent, reusable way to decide how much forecasting complexity a waste problem justifies.

## 6. Milestones

| Date | Milestone |
| --- | --- |
| 6 Nov | Proposal submitted |
| 13 Nov | Both datasets loaded; naive and smoothing baselines run on both |
| 19 Nov | **Check-in:** first accuracy–waste curves for both cases |
| 26 Nov | All four methods, energy metered, threshold analysis, sensitivity on buffer, capacity per node, margin and emission factor |
| 3 Dec | **Presentation** |
| 10 Dec | **Final report** (ACM template) |

## 7. Results skeleton

- **Figure 1:** forecast error vs waste rate, bread and cloud side by side.
- **Figure 2:** waste–shortfall frontier per method as the buffer varies.
- **Figure 3:** cloud net energy (idle + AI) vs model complexity at several cluster sizes, marking the threshold.
- **Table 1:** per method and case: error, bias, waste, shortfall, AI kWh; bread kgCO₂e and litres of water; cloud net kWh.
- **Conclusion we can draw:** how much waste each step of forecasting complexity avoids, and when AI complexity stops paying off. **Conclusion we cannot draw:** Albert Heijn's or Microsoft's actual savings.

## 8. Risks and red team

- **"The bread data isn't Albert Heijn's."** Correct. We measure the mechanism Bak relies on, using real sales from another retailer, report relative effects, and check our baseline loss rate against WUR's 5.2% for plausibility.
- **"Stores re-bake and mark bread down, so the bake rule overstates waste."** Agreed; the results are an upper bound for one decision. Markdowns are discussed using Knox et al.
- **"The bread footprint isn't avoided emissions."** We report it as the footprint embedded in wasted bread, not as a claim about production changes.
- **"Capacity per node drives the cloud result."** We test a range from published benchmarks, and report the threshold for each.
- **Fallback.** If the Favorita bakery data is unusable, we use FreshRetailNet's short-shelf-life series. If the Azure week is too short to train on, we train on BurstGPT and test on Azure.
