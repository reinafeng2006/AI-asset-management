# Is the AI Worth the Extra Complexity? Forecast Accuracy, Bread Waste and Computing Cost Behind Albert Heijn's Bakery AI

**Team:** [team name] · [Name] ([email]) · [Name] ([email]) · Steven [surname] (stevenz66@uchicago.edu)
CMSC 29520 Sustainability and Computing · Project proposal · 6 November 2026

## 1. Project idea

Albert Heijn (AH), the largest Dutch supermarket chain, put an AI forecasting app called *Bak* into all of its stores in summer 2025. Bakery staff use it to decide how much bread to bake during the day. AH reports 815,000 kg less bread waste in the second half of 2025, but gives no baseline, no store-level data and no cost of the system. Dutch supermarkets still lose 5.2% of the bread they buy in (WUR 2025 retail monitor), so the question matters at scale.

The claim behind tools like Bak is simple: a better forecast means less waste. We want to test that link directly instead of assuming it. **Our question is how much each step up in forecasting complexity, from a simple rule to AI, actually reduces bread waste and stockouts, and whether that gain is worth the extra complexity.** We measure "complexity" in three ways: computing energy, training time, and the data and features each method needs. Better accuracy does not automatically mean less waste. If a model's errors are mostly over-forecasts, the store still overbakes, and a store that wants bread on the shelf until closing will carry a buffer whatever the forecast says.

**Related work.** Huber and Stuckenschmidt (2017, 2020, 2021) show that machine-learning forecasts beat classical methods for a German bakery chain, but report accuracy, not waste. Wang et al. (2025, FreshRetailNet-50K) show that ignoring stockouts biases forecasts down by about 7%. Buisman et al. (2019) and Haijema et al. simulate waste under assumed demand. Knox et al. (2026) run a field experiment on markdowns at a European chain and find that the effect depends on how a system is designed, not on the technology itself. As far as we know, no study links forecast error to waste and to the forecaster's own computing footprint on real sales data.

**Why it is feasible.** Every link in our chain is either measured on real data or taken from a published source. Real sales data gives the forecast error. Waste follows arithmetically once the bake quantity is fixed. Computing energy is metered while the models run. No step requires a company's private data.

## 2. Data and how we get it

| Need | Source | Status |
| --- | --- | --- |
| Daily bread/bakery sales by store, in real units | Corporación Favorita grocery sales (Kaggle), "BREAD/BAKERY" product family | Public; fields and coverage to be confirmed in week 1 |
| Hourly sales with stockout flags (censoring check) | FreshRetailNet-50K (Hugging Face, CC BY 4.0) | Public; card and sample inspected |
| AH workflow and claims | AH press release, 4 May 2026 | Read |
| Loss-rate benchmark and definitions | WUR 2025 retail monitor: bread 5.2%; procurement = sales + losses | Verified |
| Prices and loaf weight | ah.nl, five bread SKUs (€0.99–2.69, about 800 g) | Recorded 2 Nov 2026 |
| Bread emission factor | 1.7 kgCO₂e/kg (WUR, using RIVM factors); range 0.5–6.6 from EU bread LCAs | Boundary to confirm with RIVM |
| Grid factor | Dutch grid electricity, CO₂ emissiefactoren list | To verify |

No source gives Dutch supermarket bread demand. We therefore report results as **relative changes** (for example, % waste per % of forecast error) and convert to Albert Heijn's prices and units only as an illustration.

## 3. Analysis

1. **Forecasting ladder.** We train four methods of increasing complexity on a chronological train/test split: seasonal naive (same weekday last week), exponential smoothing, gradient boosting with calendar and promotion features, and a small neural network. For each, we measure error (WAPE) and bias.
2. **Bake rule and waste.** Each day the store bakes the forecast plus a safety buffer *b*. Waste = baked − demand when positive; shortfall = demand − baked when positive. Days with a stockout are treated as censored demand rather than true demand.
3. **The relationship.** We plot forecast error against waste rate and stockout rate across stores and methods. We then vary *b* to trace each method's waste–availability frontier, so methods are compared **at the same availability**.
4. **Cost of complexity.** We meter the energy used to train and run each method (CodeCarbon or GPU power readings) and convert it with the grid factor. We also record training time and the inputs each method needs. For each step up the ladder we compute the **marginal** waste avoided (kg, €, kgCO₂e) against the **marginal** cost of complexity.
5. **Accounting.** Waste becomes kg, € and kgCO₂e using the inputs above. Food emissions and computing emissions are reported **side by side, not netted**. Waste avoided counts as avoided production only if supplier orders adjust, so we report both cases.

## 4. Where creativity is needed

Two problems have no standard answer. First, recovering real demand from sales that stop when bread sells out, which is exactly where the methods differ. Second, attributing computing energy to one small forecasting workload and comparing it fairly with the food footprint it is meant to save.

## 5. Success criteria and expected benefit

The project succeeds if we produce: (1) a measured curve linking forecast error to waste and stockouts, with the spread across stores shown; (2) waste reduction per method at equal availability; and (3) for each step up the ladder, the extra waste avoided compared with the extra complexity, giving a clear answer to where added AI stops paying off. A small or flat effect counts as a result: it would mean most of the gain comes from simple methods, or that AH's 815,000 kg depends on something other than accuracy. The benefit is a transparent, reproducible estimate of what AI forecasting can and cannot do for bakery waste.

## 6. Milestones

| Date | Milestone |
| --- | --- |
| 6 Nov | Proposal submitted |
| 13 Nov | Data loaded and checked; censoring treatment chosen; naive and smoothing baselines run |
| 19 Nov | **Check-in:** first error–waste curve for two methods |
| 26 Nov | All four methods, energy metered, sensitivity on buffer, price, margin and emission factor |
| 3 Dec | **Presentation** |
| 10 Dec | **Final report** (ACM template) |

## 7. Results skeleton

- **Figure 1:** forecast error (WAPE) vs waste rate, one point per store × method.
- **Figure 2:** waste–stockout frontier for each method as the buffer varies.
- **Figure 3:** marginal waste avoided vs marginal complexity, one bar per step up the ladder (naive → smoothing → boosting → neural).
- **Table 1:** for each method: WAPE, bias, waste %, stockout %, waste kg/€/kgCO₂e per store-year, computing kWh and kgCO₂e.
- **Conclusion we can draw:** how much waste each step of added forecasting complexity avoids, and the point where further AI is no longer worth its cost. **Conclusion we cannot draw:** Albert Heijn's actual savings.

## 8. Risks and red team

- **"This isn't Albert Heijn's data."** Correct. The study measures the accuracy–waste mechanism that Bak relies on, using real sales from another retailer. We report relative effects and check our baseline loss rate against WUR's 5.2% for plausibility.
- **"Real stores re-bake and mark bread down, so your bake rule overstates waste."** Agreed. Our numbers are an upper bound for one decision, and markdowns are discussed qualitatively using Knox et al.
- **"Waste avoided isn't emissions avoided."** Only if suppliers make less bread. We report both cases.
- **"Complexity costs more than electricity."** True: engineering, maintenance and staff time are not metered. We name them but do not price them, so our answer is a lower bound on the cost of AI.
- **Fallback.** If the Favorita bakery data is unusable, we switch to FreshRetailNet's short-shelf-life series and say so.
