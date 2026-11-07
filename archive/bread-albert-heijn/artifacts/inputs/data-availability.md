# Data availability register

Version 2.3 · 2026-11-02 · authorized under AUTH-PREP-01 as extended by D19

**Under the current design (D21).** Still used: demand and forecasting (§4.1), financial (§4.3), environmental (§4.4), computing (§4.5), datasets (§5), method precedents (§6) and constraints 1, 2, 5, 6, 7 and 8 (§7). Markdown entries (§4.2, constraint 3) are background only. The open gaps that matter for the proposal fix list are Favorita fields, Huber et al., and the RIVM bread factor (§8).

**What this is.** The project's standing reference for what data exists for the Albert Heijn bakery workflow study, where it comes from, how far it can be trusted, and what it may be used for. It is organized around the **workflow and the parameter table** (P01–P32 in [framework v0.1](../step-1/framework-v0.1.md)), so that later decisions — scope, baseline, method formulation, sensitivity design — can cite it directly.

**What this is not.** It makes no decisions. Choices that depend on it are taken in [session-agenda.md](../../process-files/session-agenda.md) and recorded in [decisions.md](../../../../project/decisions.md). Agenda decisions that lean most on this register: #6 national band, #7 scope, #8 bake-off, #9 waste definition, #11 baseline markdown policy, #17 citing waste totals.

**Relation to earlier work.** The [bakery input inventory](../step-1/bakery-feasibility/input-inventory.md) (v1.0, independently reviewed) remains authoritative for what it covers; this register keeps its source labels S1–S6 and extends them from S7. Version 1.0 of this document was a scan organized around the scope decision; see §9.

---

## 1. How to read this register

**Class** — what kind of evidence an entry is:

| Class | Meaning | May be used as |
| --- | --- | --- |
| **Company** | Published by Albert Heijn or Ahold Delhaize | Context, bounds, documented policies. A company *claim* is not an established effect |
| **Proxy** | Published by a third party for a related population, place or product | Calibration or ranges, with the transfer limitation stated |
| **Derived** | Computed by us from published figures | Order of magnitude only, with every link shown |
| **Assumption** | Nothing found; a value must be chosen | A labelled assumption with a sensitivity range |
| **Missing** | Needed, not found, and not yet assumed | Nothing until resolved |

**Access** — how directly we have seen the evidence:

| Access | Meaning |
| --- | --- |
| **Direct** | The page or file text was read |
| **Summary** | Seen only through a search or fetch summary, or an abstract. **Orientation only**: per the project rules, a decision-critical claim needs the full text |
| **Not reached** | Located but could not be opened |

---

## 2. Source ledger

S1–S6 are defined in the [input inventory](../step-1/bakery-feasibility/input-inventory.md#source-access-ledger). Short reminders only:

| ID | Source | Access | Notes |
| --- | --- | --- | --- |
| S1 | Albert Heijn press release on AI in the bread department, 4 May 2026 | Direct | Claims table in [framework §4](../step-1/framework-v0.1.md) |
| S2 | WUR 2025 Dutch retail food-waste monitor | Direct (reviewed) | Sector loss rates; definitions |
| S3 | FreshRetailNet-50K dataset card | Direct | See also S14 |
| S4 | Grasmann & Musliu Zenodo dataset metadata | Direct | See also S15 |
| S5 | Knox et al. 2026 field experiment, [SSRN 7048139](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7048139) | Summary | Abstract seen through a search-engine summary only. SSRN blocks automated access (403, then a bot check); the PDF is a free download for a person in a browser |
| S6 | Albert Heijn product pages | Direct | Prices and weights; SKU audit incomplete |
| S7 | [AH sustainability report 2023 — food waste](https://duurzaamheidsverslag.ah.nl/2023/voedselverspilling-tegengaan) | Summary | 2023 totals, bread results, destinations |
| S8 | AH sustainability report 2024 — [circular](https://duurzaamheidsverslag.ah.nl/2024/circulair) and [at a glance](https://duurzaamheidsverslag.ah.nl/2024/in-een-oogopslag) | Summary | 2024 totals, intensity, store count |
| S9 | [over.ah.nl — food waste](https://over.ah.nl/overzicht/voedselverspilling) | Summary | Intensity series 2022–2024; baseline quality |
| S10 | [Ahold Delhaize Annual Report 2025 — performance review](https://media.aholddelhaize.com/media/ujhbqgnt/performance-review-annual-report-2025.pdf) | Direct, parsed locally | Store totals, franchise totals, market share, FTEs. The [full report](https://media.aholddelhaize.com/media/um1hqw4v/annual-report-2025.pdf) exceeded the fetch limit — not reached |
| S11 | [NBC, bakery outlook 2025](https://www.nbc.nl/media/juwdags4/beschouwing-op-de-bakkerij-2025-en-verder_def.pdf) | Direct, parsed locally | Volume trends, channel trend, price gap |
| S12 | NBC 2019 [channel share release](https://nbc.nl/sites/default/files/wysiwyg/persbericht_stijging_broodvolume.pdf); [GfK for NBC 2018](https://www.nbc.nl/sites/default/files/wysiwyg/gfk_kennis-houding-consumptie_onderzoek.pdf) | Summary | Supermarket share of bread |
| S13 | Market share: [ESM Magazine](https://www.esmmagazine.com/index.php/retail/albert-heijn-boosts-market-share-to-38-2-opens-14-stores-304244), [RetailDetail](https://www.retaildetail.nl/news/food/aldi-en-albert-heijn-winnen-marktaandeel-in-nederland) | Summary | NielsenIQ and Circana, 2025 |
| S14 | [Wang et al., FreshRetailNet-50K paper, arXiv 2505.16319](https://arxiv.org/abs/2505.16319) | Summary (abstract) | Dataset scale and benchmark results |
| S15 | Grasmann & Musliu 2026, *Machine Learning with Applications* 24, 100885, [TU Wien record](https://repositum.tuwien.at/handle/20.500.12708/231099?mode=full) | Summary | Austrian retailers and wholesalers |
| S16 | Huber & Stuckenschmidt — [IJF 2020](https://madoc.bib.uni-mannheim.de/54684), [intraday replenishment 2021](https://madoc.bib.uni-mannheim.de/55234), [with Gossmann 2017](https://madoc.bib.uni-mannheim.de/41752); [PhD thesis](https://madoc.bib.uni-mannheim.de/52366/1/Jakob-Huber_PhD-Thesis-2019.pdf) | Summary | German bakery chain; error metrics need full text |
| S17 | Buisman, Haijema & Bloemhof-Ruwaard 2019, *IJPE* 209, 274–284; [WUR thesis record](https://research.wur.nl/en/publications/reduce-and-re-use-studying-retailers-food-waste-from-an-operation/) | Summary (thesis summary) | Dutch; discounting and dynamic shelf life |
| S18 | AH 2019 dynamic-discount pilot: [NOS](https://nos.nl/artikel/2285643-ah-wil-minder-voedsel-weggooien-met-dynamische-kortingen), [ESM](https://www.esmmagazine.com/retail/albert-heijn-tests-ai-assisted-dynamic-discounting-system-75190), [Pricer](https://www.pricer.com/news/albert-heijn-combats-food-waste-with-pricer-and-wasteless-through-ai-powered-dynamic-pricing) | Summary | Mechanism, depth range, technology |
| S19 | Bread LCA literature: [Notarnicola et al. (EU breads)](https://publications.jrc.ec.europa.eu/repository/handle/JRC101917), [Korsaeth et al. (Norway)](https://nmbu.brage.unit.no/nmbu-xmlui/bitstream/11250/2577493/4/Environmental%20life%20cycle%20assessment%20of%20cereal%20and%20bread%20production%20in%20Norway.pdf), [Tassielli et al. (Italy)](https://ricerca.uniba.it/handle/11586/169254) | Summary | Factor ranges; boundaries differ |
| S20 | [RIVM Database Milieubelasting Voedingsmiddelen](https://www.rivm.nl/voedsel-en-voeding/duurzaam-voedsel/database-milieubelasting-voedingsmiddelen); StatLine 50060NED, CC BY 4.0 | Not reached | Certificate error on fetch. The preferred Dutch source for P22 |
| S21 | CO₂ emissiefactoren 2025, grey grid electricity, via [Climatiq](https://www.climatiq.io/data/emission-factor/9a635079-3389-81ba-b142-9a7a7c3ee985) | Summary | Verify at co2emissiefactoren.nl |
| S22 | Oven energy: [JRC best practice](https://greenbestpractice.jrc.ec.europa.eu/print/pdf/node/270); measured rack oven study; [Pavailler guide](https://www.pavailler.fr/data/fm/Actualites/Economie_denergie_et_consommation/EN/PAVAILLER_-_Ovens_energy_guide.pdf) | Summary | kWh per kg ranges |
| S23 | CAO Supermarkten VGL, [CNV](https://www.cnv.nl/handel/detailhandel-food/cao-supermarkten-vgl/) | Summary | Wage increases; hourly table not reached |
| S24 | Ahold Delhaize 2025 results: [Q4 summary](https://www.vfb.be/Media/Default/pdf/aholddelhaizeq42025summaryreport.pdf), [Fruitnet](https://fruitnet.com/eurofruit/ahold-delhaize-reports-on-positive-2025/270513.article) | Summary | Group operating margin |
| S25 | Bread supplier mentions: [webwoordenboek](https://webwoordenboek.nl/kenniscentrum/welke-bakkerij-levert-aan-albert-heijn), [Zembla 2014](https://www.bnnvara.nl/zembla/artikelen/reactie-albert-heijn-op-vragen-zembla) | Summary | **Low quality**; dates differ |
| S26 | National bread volume, [LINDA 2020](https://www.linda.nl/nieuws/linda/bijna-50-miljoen-kilo-minder-brood-2020/) | Summary | One news figure, 2020 |
| S27 | [RetailDetail — AH Belgium store count](https://www.retaildetail.be/nl/news/food/albert-heijn-sluit-het-jaar-af-met-81-winkels-in-vlaanderen) | Summary | 81 stores, end 2024 |
| S28 | [Xebia customer story — Albert Heijn demand forecasting](https://xebia.com/customer-stories/pioneering-grocery-chain-improves-prediction-accuracy-by-5/) | Summary (fetched page) | **Vendor case study, undated.** Custom ML forecasting replacing a decades-old system; Azure, Airflow, dbt, Spark on Databricks; >27,000 products, >1,100 stores; accuracy ">5%" better, metric undefined. No algorithm named |
| S29 | [Microsoft customer story — Albert Heijn, 29 Feb 2024](https://www.microsoft.com/en/customers/story/1739352737304784739-albertheijn-azure-open-ai-service-retailers-en-netherlands) | Summary (fetched page) | **Vendor marketing.** >15 M store-item combinations forecast daily, >5 weeks ahead, ~1 billion predictions/day; generative AI (Azure OpenAI) used for customer features, not forecasting; dynamic markdown 250,000 kg/yr |
| S30 | [Databricks blog, 20 Aug 2025](https://www.databricks.com/blog/how-ai-transforming-way-retailers-connect-consumers) | Summary (fetched page) | **Vendor marketing.** AH on Databricks; ML predicts store-level sales; >1 billion forecasts/day, 1,200+ stores, 30,000 products; claims 3.6 M kg less food waste in one year (no baseline) |
| S31 | AH Technology job ads: [Jr Data Scientist Operations](https://nl.linkedin.com/jobs/view/jr-data-scientist-operations-at-albert-heijn-3705218195), [Senior Data Scientist](https://startersvacatures.nl/vacatures/albert-heijn/senior-data-scientist), [Sr ML Engineer Operations](https://werk.ah.nl/vacature/38323) | Summary (search results) | In-house operations data-science team (~25 people) builds forecasting for fresh products; production ML on Azure. The AH Technology blog (blog.ah.technology) returned 403 — not reached |
| S32 | Bak news coverage: [RetailDetail](https://www.retaildetail.nl/news/food/albert-heijn-vermindert-voedselverspilling-op-de-broodafdeling-met-ai/), [Bakkers in Bedrijf](https://www.bakkersinbedrijf.nl/nieuws/albert-heijn-zet-ai-in-tegen-voedselverspilling-op-broodafdeling), [Dutch IT Leaders](https://www.dutchitleaders.nl/news/731104/albert-heijn-strijdt-tegen-broodverspilling-met-ai) | Summary | All repeat S1. **No source names Bak's model type, accuracy or architecture** |

---

## 3. Company and market context

### 3.1 Scale

| Quantity | Value | Class | Access | Source |
| --- | --- | --- | --- | --- |
| AH stores, Netherlands + Flanders | **1,276** (2024); "more than 1,250" on other AH pages | Company | Summary | S8, S9 |
| AH stores, Belgium | 81 (end 2024) | Proxy | Summary | S27 |
| AH stores, Netherlands only | **~1,195** | **Derived** (1,276 − 81), mixed dates | — | Not found in S10; segment notes of the full annual report not reached |
| Franchise stores | 2,352 across Netherlands, Belgium, Luxembourg and Greece combined (2025); no AH-only split | Company | Direct | S10 |
| AH Dutch market share | **38.2%** (2025), reported by Ahold Delhaize; Circana gives 37.1% | Company; proxy | Direct; summary | S10; S13 |
| Ahold Delhaize FTEs in the Netherlands | 38 thousand (2025) | Company | Direct | S10 |
| Group underlying operating margin | 4.0% (2025) | Company | Summary | S24 |

Market share is by **value**, not bread volume.

### 3.2 Bread market

| Quantity | Value | Class | Access | Source |
| --- | --- | --- | --- | --- |
| National bread volume | **~900 M kg/year**, inferred from a 2020 report that a 5.5% fall equalled almost 50 M kg | **Derived** | Summary | S26 |
| Volume trend | −0.5% in 2024; supermarkets +2% in H1 2025; craft −6%; total +1–2% expected for 2025 | Proxy | Direct | S11 |
| Supermarket share of bread | 66% (NBC 2019); 85% of consumers mainly buy at a supermarket (GfK 2018); craft volume share below 10% in 2025, out-of-home counted separately | Proxy, inconsistent measures | Summary; direct | S12; S11 |
| Supermarket vs craft price gap | €1.58 per kg, 2025 | Proxy | Direct | S11 |
| Supermarket–bakery relationship | Supermarkets switch industrial bakeries readily on price; margin pressure after 2024 volume decline | Proxy | Direct | S11 |

**Derived national Albert Heijn bread volume.** ~900 M kg × 66–85% × 37–38% ≈ **220–290 M kg/year**, or roughly **185–245 t per Dutch store per year** at ~1,195 stores. Three uncertain links, one of them a value share standing in for a volume share. Order of magnitude only — **never a model input or a claim about Albert Heijn's volume.**

### 3.3 Food waste in Albert Heijn's own operation

| Quantity | Value | Class | Access | Source |
| --- | --- | --- | --- | --- |
| Total, 2023 | "just over **55 M kg**" | Company | Summary | S7 |
| Total, 2024 | **33.6 M kg** | Company | Summary | S8 |
| Intensity, 2024 | **2.24 t per €1 M** food sold | Company | Summary | S8 |
| Reduction per € sold vs 2016 | −21.3% (2022), −35.4% (2023), −40.5% (2024) | Company | Summary | S9 |
| Reduction per kg sold vs 2016 | −5.7% (2022), −13.4% (2023), −18.2% (2024) | Company | Summary | S9 |
| Year-on-year intensity change, 2024 | −8.0% | Company | Summary | S8 |
| Target | −50% by 2030 vs 2016 | Company | Summary | S8, S9 |
| Baseline quality | 2016 baseline is **estimated**; more precise data from 2022 | Company | Summary | S9 |

> **⚠ Discontinuity.** Absolute waste falls 39% (55 → 33.6 M kg) in a year when intensity improves only 8% and sales rise. The likely cause is a definition change: S7 counts 10 M kg of bread sent to **animal feed** inside the 2023 total, whereas WUR (S2) excludes feed from waste. **Unconfirmed** — no 2024 page fetched defines food waste, and S10 defers food-waste reporting to the sustainability statements. Do not compute a trend across these two totals. Decision pending: agenda #9 and #17.

### 3.4 Bread-specific company results

| Result | Value | Year | Class | Source |
| --- | --- | --- | --- | --- |
| Old bread processed into animal feed | **10 M kg** | 2023 | Company, measured | S7 |
| *Brood van Gisteren* waste reduction vs 2022 | 1.3 M kg | 2023 | Company, no counterfactual method stated | S7 |
| Bak waste reduction, own stores | 815,000 kg | H2 2025 | Company claim, no baseline stated | S1 |
| Combined approach, expected | > 2 M kg/year | from 2026 | Company **projection** | S1 |

All-category results useful for context: dynamic discounting −250,000 kg (2023); food-bank donations 1.3 M kg (2023); surplus turned into circular products 2.1 M kg (2024). S7, S8.

### 3.5 Deployment timeline

The timeline defines which historical periods are genuinely pre-AI for each arm of the workflow — central to the baseline.

| When | Event | Arm | Source |
| --- | --- | --- | --- |
| Before 2019 | No dynamic discounting reported | Markdown | — |
| May 2019 | Dynamic-discount pilot in one store (Zandvoort), poultry and fish, two months. Discount rises with approaching expiry, **10% to 60%**. Electronic shelf labels on Pricer's platform. Sources differ on whether the algorithm was AH's own or Wasteless's engine | Markdown, non-bread | S18 |
| by 2023 | *Brood van Gisteren*: leftover bread sold next morning until 11:00 at a discount. Dynamic discounting in use across categories | Markdown, bread (conventional) and other categories (dynamic) | S7, S9 |
| Summer 2025 | Bak rolled out to all stores: AI forecasts bread need within the day and adjusts | Forecast and bake | S1 |
| 4 May 2026 | Nationwide dynamic markdown **for bread** begins: automatic, stepped during the day, up to **70%**; AH app *Laatste Kans Koopjes* and electronic shelf labels | Markdown, bread (AI) | S1 |

### 3.6 Supply structure

Evidence suggests in-store "baking" is **bake-off** — finishing par-baked or frozen product made by an industrial bakery:

- the S1 executive quote uses *afbakken*, to bake off;
- Albert Heijn sells a separate *afbakbrood* range ([ah.nl](https://www.ah.nl/producten/bakkerij/afbakbrood));
- industrial bakeries supply supermarkets and are switched on price (S11);
- Bakkersland has baked bread for Albert Heijn, and another source names Goedhart (S25 — low quality, dates differ).

**Class: inference from company wording plus proxies. Supplier and current process unconfirmed.** Decision pending: agenda #8.

### 3.7 Forecasting system behind Bak

Searched 2 Nov 2026. **Bak's own model is not published** (S1, S32). What is published, all from vendors or job ads and so **orientation only**:

- Albert Heijn runs a company-wide, in-house machine-learning demand forecast on Azure and Databricks, built with Xebia, using weather, promotions and local events as inputs (S28, S30, S31). The algorithm family is not named. Gradient boosting is the common choice for this kind of setup, but that is **our assumption**.
- Scale: **about 1 billion forecasts a day**, >15 million store-item combinations, more than 5 weeks ahead (S29, S30).
- Generative AI is used for customer features, not forecasting (S29).
- Whether Bak uses this system, a separate model, or both is **not stated** (inference only).

---

## 4. Inputs by workflow stage

Each row of the parameter table, with the best evidence currently known. "Owner" follows the framework. Rows marked **assumption** or **missing** are where method design must carry the uncertainty.

### 4.1 Demand and forecasting

| ID | Parameter | Best available evidence | Class | Access | Permitted use and limitation | Owner |
| --- | --- | --- | --- | --- | --- | --- |
| P01 | Baseline demand per SKU, store, hour | No Albert Heijn data. FreshRetailNet-50K hourly sales, **normalized** (S3, S14). Derived ~185–245 t of bread per store per year (§3.2) | Proxy; derived | Direct; — | Shape of demand from the proxy; level only as a labelled assumption bounded by the derived band | B |
| P02 | Demand profile by hour and weekday | FreshRetailNet-50K hourly series (S3, S14); Huber et al. hourly bakery forecasting (S16) | Proxy | Direct; summary | Within-day shape transferable with caution: Chinese fresh grocery and German bakery chain, not Dutch supermarket bread | B |
| P03 | Forecast error by method | FreshRetailNet benchmark: censoring biases forecasts down by **7.37%**; latent-demand recovery removes the bias and improves accuracy **2.73%** (S14). Huber et al.: ML beats classical methods for bakery daily and hourly demand; metrics not in abstracts (S16) | Proxy | Summary | Relative ordering of methods; no transferable absolute error. B's own chronological baseline will be the first measured figure | B |
| P04 | Forecast horizon and cadence | Bak forecasts **within the day** (S1); horizon unstated | Company | Direct | Establishes intraday re-forecasting; cadence is an assumption | B |
| P05 | Stockout censoring rate | FreshRetailNet annotates stockouts hourly (S3, S14); share not stated in the abstract | Proxy | Direct; summary | Measurable from the sample — B's field audit | B |
| P06 | Shelf life | *Brood van Gisteren* implies leftover bread is saleable until 11:00 next morning (S7); an *Extra Lang Lekker* longer-life range exists, no durations (S7) | Company | Summary | Day-one plus a morning tail; exact durations an assumption. Interacts with agenda #11 | B |
| P07 | Batch size | Missing | Missing | — | Assumption; vendor oven capacities (S22) can bound it | B |
| P08 | Re-bake decision points | Bak adjusts within the day (S1); count and times not stated | Company; assumption | Direct | Existence established; count an assumption | B |
| P09 | Capacity ceiling | Missing | Missing | — | Assumption | B |

### 4.2 Markdown

| ID | Parameter | Best available evidence | Class | Access | Permitted use and limitation | Owner |
| --- | --- | --- | --- | --- | --- | --- |
| P10 | Markdown trigger | Bread 2026: stepped during the day (S1). Conventional: next morning until 11:00 (*Brood van Gisteren*, S7). 2019 pilot: tied to time before discard (S18) | Company | Direct; summary | Three documented timing regimes; exact step times an assumption | C |
| P11 | Markdown depth | Bread 2026: up to **70%**, stepped (S1). 2019 pilot, poultry and fish: **10% to 60%** (S18). *Brood van Gisteren* depth not stated | Company | Direct; summary | Ceilings and structure, **not** typical depths | C |
| P12 | **Price response** | No Albert Heijn data. Knox et al. field experiment seen only as an abstract summary (S5); it compares markdown *systems*, and no elasticity appears in the summary. Buisman et al. simulation (S17) and Haijema et al. discount-policy work assume a response rather than estimate one. FreshRetailNet's discount field is confounded by freshness, inventory and timing | **Missing** | — | No elasticity may be adopted from current evidence. Bounded sensitivity unless S5 yields an identified estimate | C |
| P13 | Substitution from full-price sales | Missing | Missing | — | Assumption with sensitivity | C |
| P14 | Strategic waiting | Missing | Missing | — | Assumption with sensitivity | C |

### 4.3 Financial

| ID | Parameter | Best available evidence | Class | Access | Permitted use and limitation | Owner |
| --- | --- | --- | --- | --- | --- | --- |
| P15 | Shelf price | AH product pages (S6); supermarket–craft gap €1.58/kg (S11) | Company; proxy | Direct | Real prices once C records SKUs with date and tax treatment | C |
| P16 | Unit cost | Not disclosed. Group underlying operating margin 4.0% (S24) — **not** a bread gross margin. If bake-off holds (§3.6), cost = par-baked purchase price + bake-off energy and labor | Missing | — | Assumption range; group margins cannot stand in | C |
| P17 | Incremental labor | CAO Supermarkten VGL covers Albert Heijn's own stores; increases +3.5% Jan 2025, +1.5% Jul 2025, +1.0% Jan 2026; third-party monthly ranges €2,600–3,750 by job group, unverified (S23). Franchise stores fall under a different CAO | Proxy | Summary | Hourly cost from the official wage table; minutes per batch remain an assumption | C |
| P18 | Disposal cost | Missing | Missing | — | Assumption | C |
| P19 | Technology cost | Mechanism known — Bak built in-house (S1), electronic shelf labels on Pricer's platform (S18), app channel (S1). No costs | Company (mechanism only) | Direct; summary | Cost an assumption; components are documented | C |
| P20 | Human oversight | Bak is used by bakery staff (S1), so decisions pass through people; no time data | Company (existence only) | Direct | Time an assumption | C |

### 4.4 Environmental

| ID | Parameter | Best available evidence | Class | Access | Permitted use and limitation | Owner |
| --- | --- | --- | --- | --- | --- | --- |
| P21 | Unit mass | AH product pages list weights (S6) | Company | Direct | Record with the SKUs | C |
| P22 | Bread emission factor | RIVM database is the preferred Dutch source, **not reached** (S20). Literature: 0.5–6.6 kgCO₂e/kg across 21 EU breads; 0.95 Norway; 2.77 Italian packaged sliced bread to distribution centre (S19) | Proxy | Summary | **Boundary must be recorded with the value.** If bake-off holds, split central production from in-store finishing | C |
| P23 | Surplus destination split | AH 2023: 10 M kg old bread to animal feed; donations 1.3 M kg all categories; remainder to biogas, unquantified (S7). WUR sector destination categories (S2) | Company; proxy | Summary; direct | Feed volume is a **lower bound** on bread surplus; shares need sensitivity | C |
| P24 | Disposal emissions by destination | WUR environmental method (S2, p.8) | Proxy | Direct (reviewed) | Accounting convention, not causal avoided emissions | C |

### 4.5 Computing

| ID | Parameter | Best available evidence | Class | Access | Permitted use and limitation | Owner |
| --- | --- | --- | --- | --- | --- | --- |
| P25 | Training energy | None published for this kind of model | Missing | — | **Measurable**: training a comparable model on the proxy data and metering it would replace an assumption with a measurement — needs its own authorization | B |
| P26 | Inference energy | None published | Missing | — | Measurable as above | B |
| P27 | Hosting energy | None published | Missing | — | Assumption | B |
| P35 | Forecast volume | **~1 billion forecasts/day** across all products, >15 M store-item combinations (S29, S30) | Company (via vendors) | Summary | Scale-up illustration only: energy per forecast × volume. Covers all products, not bread; assumes our per-forecast cost transfers | — |
| P28 | Grid factor | **0.414 kgCO₂/kWh** grey grid electricity, CO₂ emissiefactoren 2025, with a 4.06% transmission-loss adjustment noted (S21) | Proxy (official Dutch list) | Summary | Verify on co2emissiefactoren.nl; record year and whether losses are included | B |

### 4.6 Scope and comparability

| ID | Parameter | Best available evidence | Class | Access | Permitted use and limitation | Owner |
| --- | --- | --- | --- | --- | --- | --- |
| P29 | Stores in scope | ~1,195 Dutch stores, derived (§3.1) | Derived | — | Scaling context; agenda #7 | A |
| P30 | Assortment | *Afbakbrood* range exists online; per-store assortment not disclosed | Company (existence only) | Summary | Choose a narrow SKU set from S6 | A |
| P31 | Study period | Timeline in §3.5 fixes the candidate pre-AI and post-AI periods per arm | Company | Mixed | Design choice; must match the arm being compared | A |
| P32 | Held comparable | No external evidence; a design choice | Assumption | — | Must be stated explicitly | A |

### 4.7 Candidate rows not yet in the table

If agenda #8 adopts the bake-off model, the parameter table needs:

| Proposed | Parameter | Best available evidence |
| --- | --- | --- |
| P33 | Bake-off energy, kWh per kg | Bread ovens 0.5–7.3 MJ/kg (≈ 0.14–2.0 kWh/kg); JRC 3.7–7 MJ/kg (≈ 1.0–1.9 kWh/kg); measured electric rack oven 1,470 kJ/kg (≈ 0.41 kWh/kg) (S22). A paper comparing conventional and part-baked frozen processes exists; only its title was found |
| P34 | Par-baked purchase cost, EUR/unit | Missing |

---

## 5. Candidate datasets

| Dataset | What it is | Strengths | Limits for this project | License | Access |
| --- | --- | --- | --- | --- | --- |
| **FreshRetailNet-50K** (S3, S14) | 50,000 store–product series; **898 stores, 863 perishable SKUs, 18 cities**; hourly sales and hourly stock status; discount, holiday, activity and weather covariates; ~4.85 M daily rows | Stockout annotation enables latent-demand recovery; hourly resolution matches within-day decisions; benchmark task published | Sales normalized, so no absolute scale; category IDs encoded, so bread not identifiable; publisher Dingdong Ltd., country not stated on the inspected pages; discount field confounded | CC BY 4.0 | Card direct; paper abstract only |
| **Grasmann & Musliu** (S4, S15) | Anonymized long-term sales of perishables from three **Austrian** retailers and wholesalers, with weather and mobility features; 820 MB | European, closest geography | Removes product identities, feature names and absolute amounts; columns documented only in the paper | See source note; CC BY applies to weather data only | Metadata direct; paper summary |
| **Huber et al. bakery chain** (S16) | German bakery chain, daily and hourly product demand | Bakery-specific; ML vs classical comparisons | Data not public — literature evidence only | — | Abstracts |
| **The Bread Basket, Edinburgh** | ~20,000 bakery transaction lines, 2016–2017 | Real bakery | No quantities or prices; one shop | Kaggle | Summary |
| **Corporación Favorita** | Ecuadorian grocery chain; mentioned in a 2026 waste-oriented forecasting study | Possibly absolute unit sales with promotion flags | **Not inspected** — fields, bakery coverage and license unverified | — | Lead only |

No public dataset found gives Dutch supermarket bread demand at absolute scale.

---

## 6. Method precedents

All **orientation only** until read in full.

| Work | Setting | Relevance | What is known | Access |
| --- | --- | --- | --- | --- |
| Knox, Cruijssen, van Lin & Wagenaar 2026 (S5) | Field experiment comparing **price and information interventions** for the waste–markdown trade-off; Tilburg, Zero Hunger Lab | The closest evidence for P12; possibly Dutch | Working paper, SSRN 7048139, dated 3 July 2026. Abstract seen only through a search-engine summary: a field experiment at a European supermarket chain; of three dynamic-pricing systems, only the one that widens *which* at-risk products get marked down cut waste enough to lower total loss; making markdowns more visible (centralized discounting) achieved about two-thirds of that saving without an algorithm. No elasticity reported in the summary | Summary |
| Buisman, Haijema & Bloemhof-Ruwaard 2019 (S17) | Dutch retail simulation: discounting near expiry and dynamic shelf life | A precedent for **simulating** markdown policies under assumed response | Discounting: waste reductions up to 60% at an 11% profit loss; dynamic shelf life: ~40% waste reduction without profit loss | Thesis summary |
| Haijema et al., discount-policy optimization | Stochastic dynamic programming for expiry-based discounts | Policy structure for C2/C3 | Waste falls from 5.6% to 3.6% under the best policy vs no discounting | Summary |
| Huber & Stuckenschmidt 2020, 2021; Huber, Gossmann & Stuckenschmidt 2017 (S16) | German bakery chain | Method choice for P03: ML vs classical, daily vs hourly, hierarchical | ML outperforms established time-series methods; top-down hierarchical forecasts comparable to direct | Abstracts |
| Wang et al. 2025 (S14) | Two-stage latent-demand recovery then forecasting | How to handle censored demand | Bias 7.37% → ~0; accuracy +2.73% | Abstract |

---

## 7. Constraints for method formulation

What the evidence implies for any method the team chooses. Each is a constraint, not a choice.

1. **Scale is not identified.** No source gives absolute bread demand for an Albert Heijn store. Any method must take the level as an assumption, bounded by the derived band in §3.2, and report results either as relative changes or as conditional on that assumption.
2. **Censoring must be handled.** Observed sales understate demand during stockouts. S14 quantifies the bias at about 7% in its setting. The method needs an explicit censoring treatment.
3. **Price response is not identified.** Until S5 is read, markdown effects can only be explored as bounded sensitivity over an assumed response. Observational discount–sales correlation is not identification.
4. **The baseline is constructible, not observable.** §3.5 shows pre-AI periods exist for each arm, but no store-level data describes them. *Brood van Gisteren* is a documented conventional markdown rule, which narrows the gap for the markdown arm.
5. **Definitions must be fixed before accounting.** Albert Heijn's totals and WUR treat animal feed differently (§3.3). The method must state which definition of waste it uses and apply it consistently to model output and comparisons.
6. **Production and bake-off are different decisions.** If §3.6 holds, the model must say whether better forecasting changes supplier orders or only bake-off. That determines how much waste reduction becomes an emissions reduction.
7. **Transferability is the main validity threat.** Every demand proxy is from a different country, retailer type or product mix. The method should test conclusions across proxies rather than rely on one.
8. **Computing impact can be measured rather than assumed.** P25–P26 have no published values, but training and running a comparable model on the proxy data and metering it would produce a measured bound. This would need separate authorization.

---

## 8. Open gaps

| Gap | Would settle | Where to look | Effort |
| --- | --- | --- | --- |
| Knox et al. full text | P12; possibly the whole markdown treatment | Free PDF on [SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7048139). A person downloads it (SSRN's bot check blocks AI); the AI reads it | Small: two minutes for a person, then AI |
| RIVM bread factor | P22 | RIVM database or StatLine 50060NED — retry from a browser | Small |
| Albert Heijn's food-waste definition, 2024 | §3.3 discontinuity; agenda #9, #17 | Ahold Delhaize sustainability statements; AH methodology notes | Medium |
| Netherlands-only store count and AH franchise split | P29; agenda #7 | Full Ahold Delhaize Annual Report 2025, segment and store notes | Small, opened locally |
| Current bake-off supplier and process | §3.6; agenda #8 | Product pages on ah.nl and trade press, by AI. We cannot contact Albert Heijn; if nothing is published, it stays an assumption | Small |
| Huber et al. error metrics | P03 benchmarks | Full papers or thesis | Medium |
| Buisman et al. full paper | Response assumptions used in Dutch simulation | Open-access copy first (WUR repository), by AI; library only if paywalled | Small to medium |
| Part-baked vs conventional energy paper | P33 | Open-access copy first, by AI; library only if paywalled | Small |
| Official hourly wage table | P17 | CAO text or Staatscourant | Small |
| Corporación Favorita fields and bakery coverage | §5 | Kaggle dataset page | Small |

---

## 9. Change log

| Version | Date | Change |
| --- | --- | --- |
| 1.0 | 2026-11-02 | Desk scan organized around the scope decision (options B and C), at `artifacts/proposal/data-availability-scan.md` |
| 2.0 | 2026-11-02 | Reorganized around the workflow and parameter table as a project reference; moved to `artifacts/data-availability.md`. Decision content moved to [session-agenda.md](../../process-files/session-agenda.md). Added source ledger S7–S27; datasets; method precedents; method constraints; P33–P34. New evidence: FreshRetailNet scale and benchmark (S14); Austrian dataset origin (S15); bakery forecasting literature (S16); Dutch markdown simulation (S17); 2019 pilot depth and technology (S18); bread LCA ranges (S19); grid factor (S21); oven energy (S22); wage agreement (S23); group margin (S24); Ahold Delhaize store and market-share figures parsed from S10 |
| 2.1 | 2026-11-02 | S5 (Knox et al.) located on SSRN as a free working paper; abstract summary recorded. Open-gap routes changed: no library where a free copy exists, no contacting Albert Heijn |
| 2.2 | 2026-11-02 | Moved to `artifacts/inputs/`; added a note on which sections the current design (D21) uses. No evidence changed |
| 2.3 | 2026-11-02 | Added S28–S32 and §3.7 on the forecasting system behind Bak; added P35 forecast volume. All new evidence is vendor or press material, summary access |
