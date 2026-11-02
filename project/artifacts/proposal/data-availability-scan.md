# Data availability scan for the scope options

Role A, 2026-11-02. Desk scan of public sources, requested by the user to test whether the data needed for scope options B and C is genuinely unavailable or simply had not been looked for. Recorded as D19. No paid data; one 143 KB public PDF parsed locally; nothing else downloaded.

**Short answer.** Store count is available in approximate form. National Albert Heijn bread volume is not published, but an order-of-magnitude estimate can be built from three public proxies. Store-level data for a cluster was not found. The scan also turned up data the audit never had: Albert Heijn's own total food-waste figures, measured bread-specific results, and a documented conventional markdown policy.

Classification follows the parameter table: **company data** (Albert Heijn or Ahold Delhaize publishes it), **proxy** (a third party publishes it for a related population), **derived** (we computed it from published figures — not itself published).

## 1. What scope options B and C need

| Quantity | Needed for | Found | Class | Notes |
| --- | --- | --- | --- | --- |
| Albert Heijn stores, Netherlands + Belgium | B, C | **1,276** stores in the Netherlands and Flanders combined; 18 new in 2024; 7 distribution centres | Company data, 2024 report | [AH sustainability report 2024](https://duurzaamheidsverslag.ah.nl/2024/in-een-oogopslag). Other AH pages say "more than 1,250" |
| Albert Heijn stores, Belgium only | C | **81** at end of 2024 | Proxy (trade press) | [RetailDetail](https://www.retaildetail.be/nl/news/food/albert-heijn-sluit-het-jaar-af-met-81-winkels-in-vlaanderen) |
| Albert Heijn stores, Netherlands only | C | **~1,195** | **Derived** (1,276 − 81), mixed years | Not published in anything fetched. The [Ahold Delhaize Annual Report 2025](https://media.aholddelhaize.com/media/um1hqw4v/annual-report-2025.pdf) likely has it, but the PDF exceeded the fetch limit — **unverified** |
| Franchise vs company-operated split | B | Not found | — | Annual report would be the source; not reached |
| Albert Heijn share of Dutch supermarket sales | C | **38.2%** (NielsenIQ, 2025); **37.1%** (Circana, 2025) | Proxy | [ESM Magazine](https://www.esmmagazine.com/index.php/retail/albert-heijn-boosts-market-share-to-38-2-opens-14-stores-304244), [RetailDetail](https://www.retaildetail.nl/news/food/aldi-en-albert-heijn-winnen-marktaandeel-in-nederland). Value share, not bread volume share |
| Dutch national bread volume | C | **No current published total found.** A drop of almost 50 million kg was reported as 5.5% for 2020, implying roughly 900 million kg/year | **Derived**, from a 2020 news figure | [LINDA](https://www.linda.nl/nieuws/linda/bijna-50-miljoen-kilo-minder-brood-2020/). NBC's [2025 outlook](https://www.nbc.nl/media/juwdags4/beschouwing-op-de-bakkerij-2025-en-verder_def.pdf) gives only trends: −0.5% in 2024, supermarkets +2% in H1 2025 |
| Supermarket share of bread volume | C | **66%** (NBC, 2019); **85%** of consumers mainly buy bread at a supermarket (GfK, 2018); craft bakers' volume share falling **below 10%** in 2025 (NBC) | Proxy, three measures, different years | [NBC press release](https://nbc.nl/sites/default/files/wysiwyg/persbericht_stijging_broodvolume.pdf), [GfK for NBC](https://www.nbc.nl/sites/default/files/wysiwyg/gfk_kennis-houding-consumptie_onderzoek.pdf), NBC 2025 outlook. These measure different things and are not mutually consistent |
| Albert Heijn bread volume | C | **Not published** | — | The central gap for option C |
| Store-level sales or bread volume for a cluster | B | **Not found** | — | Retailers do not publish per-store category volumes; nothing in this scan contradicts that |

### Order-of-magnitude estimate for option C

```
~900 M kg national bread  ×  66–85% via supermarkets  ×  37–38% Albert Heijn share
   ≈  220 – 290 M kg of bread per year through Albert Heijn
   ≈  185 – 245 t per Dutch store per year, if ~1,195 stores
```

**This is a derived proxy chain, not a finding.** Each link is uncertain: the national total is inferred from a 2020 percentage, the channel share has three inconsistent measures, and market share is by value, not bread volume. It is fit for placing a result in order of magnitude. It is **not** fit as a model input, and the proposal must not present it as Albert Heijn's volume.

## 2. Data the audit did not have

### A denominator for the 815,000 kg claim

| Figure | Value | Class | Source |
| --- | --- | --- | --- |
| Own-operation food waste, 2023 | "just over **55 million kg**" | Company data | [AH sustainability report 2023](https://duurzaamheidsverslag.ah.nl/2023/voedselverspilling-tegengaan) |
| Own-operation food waste, 2024 | **33.6 million kg** | Company data | [AH sustainability report 2024](https://duurzaamheidsverslag.ah.nl/2024/circulair) |
| Waste intensity, 2024 | **2.24 t per €1 million** of food sold | Company data | Same |
| Reduction per € sold vs 2016 | −21.3% (2022), −35.4% (2023), **−40.5% (2024)** | Company data | [over.ah.nl](https://over.ah.nl/overzicht/voedselverspilling) |
| Reduction per kg sold | −5.7% (2022), −13.4% (2023), −18.2% (2024) | Company data | Same |
| 2016 baseline quality | AH states the 2016 baseline is an **estimate**; more precise data starts in 2022 | Company statement | Same |

Against the 2024 total, the Bak claim of 815,000 kg for H2 2025 is roughly **2.4% of a full year's own-operation food waste across all categories**. Different year, and all food rather than bread — so a sense of scale, not a share.

### ⚠ The two totals do not reconcile

Absolute waste falls **39%** from 2023 to 2024 (55 → 33.6 million kg), yet AH reports intensity improving only **8.0%** per € sold over the same year. Market share and sales rose, so the gap cannot be falling volume.

The likely explanation is a change of definition. The 2023 page counts 10 million kg of bread sent to **animal feed** as part of the 55 million kg; WUR's convention excludes feed from waste. If 2024 adopted the WUR-style definition, the two numbers measure different things. **This is a hypothesis.** No 2024 page fetched defines food waste or notes a methodology change.

Consequences: do not compute a trend from 55 → 33.6; cite one year with its definition caveat; and put this in the red-team list — it is exactly the kind of inconsistency a reader will find.

### Measured bread-specific results, 2023

| Figure | Value | Class |
| --- | --- | --- |
| Old bread processed into animal feed | **10 million kg** | Company data, measured |
| *Brood van Gisteren* — unsold bread sold next morning until 11:00 at a discount | **1.3 million kg** less bread waste vs 2022 | Company data, measured |
| Dynamic discounting, all categories | **250,000 kg** less waste | Company data, measured |
| Donations to food banks, all categories | 1.3 million kg | Company data, measured |
| Surplus turned into circular products, 2024 | 2.1 million kg | Company data, measured |

Source: [AH sustainability report 2023](https://duurzaamheidsverslag.ah.nl/2023/voedselverspilling-tegengaan) and [2024](https://duurzaamheidsverslag.ah.nl/2024/circulair). "Less waste" figures carry no stated counterfactual method.

The 10 million kg to animal feed is a **lower bound on bread surplus** for 2023 — not all surplus goes to feed. It directly informs P23, the destination split.

## 3. Structural findings that change the framework

1. **C0 has a documented conventional markdown policy.** *Brood van Gisteren* — a fixed next-day discount until 11:00 — is a non-AI clearance rule Albert Heijn actually ran. C0's markdown stage can be modeled on it rather than invented, which is a substantial improvement in defensibility.
2. **Dynamic discounting predates 2026.** It reduced waste by 250,000 kg across categories in 2023, and [NOS reported AH's plans for dynamic discounts in 2019](https://nos.nl/artikel/2285643-ah-wil-minder-voedsel-weggooien-met-dynamische-kortingen). What starts on 4 May 2026 is the nationwide rollout **for bread**. The S1 claims table should say this precisely.
3. **In-store "baking" is likely bake-off.** S1's quoted executive uses *afbakken* — baking off. AH sells a separate [afbakbrood](https://www.ah.nl/producten/bakkerij/afbakbrood) range, industrial bakeries have supplied AH bread (historically Bakkersland; [other sources name Goedhart](https://webwoordenboek.nl/kenniscentrum/welke-bakkerij-levert-aan-albert-heijn)), and NBC's 2025 outlook says supermarkets switch industrial bakeries readily on price. Supplier identity is **uncertain**; sources are of different dates. If confirmed, three consequences:
   - **P16** becomes purchase price of par-baked or frozen product **plus** in-store bake-off energy and labor.
   - **P22** must split central production from in-store bake-off in the emissions boundary.
   - **"Avoided production" needs care.** Better within-day forecasting can avoid a bake-off without avoiding the central production of the par-baked stock, unless orders also change. That determines how much of a waste reduction becomes an emissions reduction.

## 4. What this means for the scope choice

| Option | Before this scan | After |
| --- | --- | --- |
| **A** · one representative store, 3–5 bread SKUs | Safest | Still safest. Needs one volume assumption, now boundable by the derived ~185–245 t/store/year |
| **B** · store cluster, full bakery | Unsupported | **Still unsupported.** No store-level data, and pastries add shelf-life heterogeneity |
| **C** · national, bread only | Assumed unsupportable | **Partly supportable as a bounded scaling, not as calibration.** Store count and a waste denominator exist; bread volume only as a wide derived band |
| **A + C** · model one store in detail, report national scaling as a range | Not considered | **New candidate.** Mechanics from one store, scale as an explicit sensitivity band, with the derived chain shown openly |

Not a recommendation — this is the group's decision at agenda item 4, and it depends on proxy tolerance (T07).

## 5. Not reached

- Ahold Delhaize Annual Report 2025: PDF exceeded the 10 MB fetch limit. It would settle the Netherlands-only store count and franchise split.
- A current published national bread volume: NBC publishes trends but no absolute total in the 2025 outlook; Statista series exist behind a paywall.
- Confirmation of the current bake-off supplier and process.
