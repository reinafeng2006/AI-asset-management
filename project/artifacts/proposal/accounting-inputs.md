# Accounting inputs — role C

**Final for the proposal, v1.0, 2026-11-02.** Section 11 applies these inputs to the narrowed design (forecast accuracy → bread waste) recorded as D21. Authorized under AUTH-PREP-01 (proposal prep contract, revision 1). No model was built, no paid data used, nothing downloaded beyond reading pages.

Rule used throughout: **a number without a source is an assumption**, and is labelled as one.

Access note: sources were read on 2026-11-02 through a web reader. Pages it could not reach are marked **not reached** below. Anything marked "check with the PDF open" should be confirmed by a person before it goes into the proposal.

---

## 0. Status at a glance

| Item | Status |
| --- | --- |
| Knox et al. (step 1) | **Obtained** 2026-11-02 from SSRN and read (§8) |
| WUR figures (step 2) | Verified: values and wording. Page numbers are off by one from role-c.md; check with the PDF open |
| Profit identity (step 3) | Written, §2 |
| Loss and emissions accounting (step 4) | Written, §3. Boundary question for #8/#10 |
| Emission factor (step 5) | **1.7 kgCO₂e/kg**, bread and pastries, WUR 2025 Table 4 using RIVM factors. Boundary **not stated** in WUR, so it needs a check before use |
| Surplus destinations (step 6) | Range proposed, §5 |
| SKU prices (step 7) | Five SKUs recorded, §6. Shelf prices, not costs |
| Margin (step 8) | No documented bread gross margin found. Range 20–40% of ex-VAT price, **assumption** bounded by LEI 2014, §7 |
| Markdown verdict (step 9) | **No.** Knox et al. read: no price-response estimate, no bread, not fully randomized. Markdown goes to bounded sensitivity, §8 |
| Parameter cells (step 10) | P10–P24 filled, §9 |
| Top five uncertainties | §10 |

---

## 1. WUR 2025 retail monitor [S2], verified

Source: WFBR, *Monitor Voedselverspilling NL retail 2025* (report v2), [PDF](https://backend.wur.nl/sites/default/files/2026-07/WFBR%20Monitor%20Voedselverspilling%20NL%20retail%202025%20rapport%20v2.pdf). Read 2026-11-02.

**Page numbers.** My read places Table 2 on p. 7, the procurement footnote on p. 4 and the environmental method on p. 9. role-c.md and the input inventory say p. 6, p. 3 and p. 8. The inventory already warns that the footer identifiers in this PDF are unreliable. The difference is probably cover-page vs printed numbering. **Values and wording match; only the page numbers need a check with the PDF open.**

| What | Exact wording (Dutch) | Meaning | Page (my read / role-c.md) |
| --- | --- | --- | --- |
| Bread loss rate | Table 2: "Brood 29,7 5,2%" | 29.7 kt lost; 5.2% of procurement | 7 / 6 |
| Pastries loss rate | Table 2: "Banket 5,9 5,5%" | 5.9 kt lost; 5.5% of procurement | 7 / 6 |
| Procurement definition | Footnote 1: "Het inkoopvolume wordt gelijk genomen aan het verkoopvolume plus het volume aan voedselverliezen." | Procurement = sales + food losses | 4 / 3 |
| What counts as loss | "Dit gecorrigeerde volume noemen we in dit document de voedselverliezen." | Losses are the volume left **after** removing discounted sales, donations, sponsorship, theft and own consumption | 3 |
| Feed is loss, not waste | "Eveneens zijn verloren gegane producten, die voor veevoer ingezet worden geen verspilling." | Animal feed stays inside **losses** but is not **waste** | 3 |
| Destinations | "Het merendeel van de niet verkochte producten wordt vergist tot biogas en een digestaat." Glass and cans are incinerated. "In totaal wordt 88,7 kiloton per jaar vergist of verbrand." | Main route for unsold food overall is fermentation (biogas) | 5 |
| Bread to feed | 23.6 kt, "76% van het volume aan gederfd brood, afbakbrood en banket", used as animal feed | Most bakery losses go to feed | 5 |

Three points for the group:

1. **5.2% is a sector rate for participating retailers.** It is not an Albert Heijn rate and not a pre-AI baseline. I didn't confirm which calendar year the monitor's data covers. If it overlaps Bak's rollout (summer 2025), the sector rate may already include AI forecasting at AH.
2. **The denominator is procurement, not sales.** A 5.2% loss rate means losses / (sales + losses). Our model output has to use the same denominator for any comparison (agenda #16).
3. **Discounted sales and donations are subtracted before "losses" is measured.** Markdown sales therefore *lower* WUR's loss figure by definition. That matters for how C2/C3 compare with the 5.2%.

---

## 2. Profit identity

Per store, per period, summed over SKUs *i*:

```
Profit = Σ p_i · q_i^full                          full-price revenue
       + Σ p_i · (1 − d_i) · q_i^md                markdown revenue
       − Σ c_i · Q_i                               procurement / production cost (Q = units baked)
       − L                                         incremental labor (baking, re-bake, markdown handling)
       − Σ k · m_i · W_i                           disposal cost (W = units unsold and not discounted/donated)
       − T                                         technology cost (build, integration, recurring, oversight)
```

*p* shelf price ex-VAT, *d* markdown depth, *c* unit cost, *m* unit mass in kg, *k* disposal cost per kg. Physical balance: Q_i = q_i^full + q_i^md + donated_i + W_i.

**No-double-count rules**

- **Lost sales.** If a configuration runs out of stock, the lower revenue term already captures it. Do **not** also subtract a separate "lost sales" penalty. (Report availability alongside profit instead. See P32.)
- **Write-offs.** Bread that isn't baked never enters c·Q. Do **not** add "avoided write-off value" on top of that lower procurement cost.
- If agenda #8 picks bake-off, c_i = par-baked purchase price, and bake-off energy and labor sit in L (P33). Don't count the same energy again inside c_i.
- Discounted units are counted once, in markdown revenue. They are not also counted as "avoided waste value".

**Which terms have a source**

| Term | Status | Rows |
| --- | --- | --- |
| Full-price revenue: price | **Sourced** (company shelf prices, §6). Volume comes from B | P15 |
| Markdown revenue: depth | Partly sourced: up to 70% ceiling, stepped (S1). Typical depth **empty** | P11 |
| Markdown revenue: volume response | **Empty**. Not identified (§8) | P12–P14 |
| Procurement / production cost | **Empty**, assumption range only (§7) | P16, P34 |
| Incremental labor | Proxy for wage level (S23, unverified); minutes per batch **empty** | P17 |
| Disposal cost | **Empty**, assumption | P18 |
| Technology cost | Components known (in-house Bak, Pricer ESLs, app); euros **empty** | P19, P20 |

---

## 3. Loss and emissions accounting

Two separate results. **They are never added into one score.**

**(a) Store food losses, kg**

```
Loss_kg     = Σ m_i · W_i                          (unsold, not discounted or donated)
Waste_kg    = Loss_kg − feed_kg                    (WUR definition: feed is loss, not waste)
Loss rate   = Loss_kg / (Sales_kg + Loss_kg)       (WUR denominator, for comparison with 5.2%)
```

Which of the two we headline depends on agenda #9 (does feed count as waste?).

**(b) Emissions, kgCO₂e**

```
E = EF_prod · (kg produced)            upstream: cradle to store gate
  + E_bakeoff                           in-store finishing energy, if #8 = bake-off (P33 × grid factor P28)
  + Σ_dest EF_dest · kg_dest            end-of-life by destination (P24)
  + E_compute                           training + inference + hosting (P25–P27 × P28), if #14 = in
```

**The distinction that matters.** Forecasting (C1) changes *kg produced*, so it can cut upstream emissions. Markdown (C2) mostly sells bread that **already exists**. It moves kg from the loss term into the sales term, but production has already happened, so the upstream emissions are the same. Only if markdowns feed back into lower future orders does C2 avoid production. Counting a discounted loaf as "avoided emissions" would overstate C2.

**Boundary question for the group (#8, #10).** Cradle to store gate (production plus in-store finishing plus end-of-life of store losses), or further downstream (household waste, substitution away from other food)? I'd suggest **store gate** as the main boundary, with downstream effects named as a limitation. That is a suggestion, not a decision.

**Second question (#8).** If bake-off and supplier orders don't adjust within the study period, forecasting gains reduce in-store finishing energy and store losses but **not** upstream production. Treat "orders adjust: yes/no" as a sensitivity switch.

**WUR's footprint-of-lost-food figure** (1.7 kgCO₂e × lost kg) is an accounting convention: the footprint embedded in food that was lost. It is **not** a causal estimate of emissions avoided by markdowns, and we shouldn't present it as one.

---

## 4. Bread emission factor (P22)

| Field | Value |
| --- | --- |
| Value | **1.7 kgCO₂e per kg** |
| Category | "Brood, banket" (bread and pastries), category average |
| Source | WUR 2025 retail monitor [S2], Table 4, environmental method section (p. 9 by my read). WUR states the factors are "gebaseerd op basis van impactfactoren van Milieubelasting van voedingsmiddelen \| RIVM" |
| Date | Report 2025 (published 2026); RIVM database version not stated by WUR (RIVM has a 2019 and a 2024 version side by side) |
| Boundary | **Not stated by WUR.** The RIVM database has three: cradle to distribution centre, cradle to retail shelf, cradle to consumption ([RIVM page](https://www.rivm.nl/en/food-and-nutrition/sustainable-food/environmental-impact-of-food-products)). Which one WUR used is unknown |
| WUR's own caveat | "Deze methode heeft een beperkte mate van detail en is daarmee indicatief." |
| Class | Proxy (Dutch, sector-level) |

**Usability.** The task says a factor without a boundary is unusable. This one is close: the source is Dutch, recent and based on RIVM, but the boundary is inherited and unconfirmed. Before it goes into the proposal, someone should open the RIVM bread row directly (StatLine 50060NED or the RIVM xlsx; both were **not reached** from here) and record the **cradle-to-retail** value for bread. Until then, cite it as "1.7 kgCO₂e/kg, RIVM-based category average via WUR 2025, boundary unconfirmed".

**Sensitivity range.** 0.5–6.6 kgCO₂e/kg across 21 EU breads, with different boundaries (register S19, Notarnicola et al.; not re-read by me). For bake-off, split the factor into central production and in-store finishing (P33).

Not used: Poore & Nemecek "Wheat & Rye (Bread)". The Our World in Data page didn't expose the number to my reader, and the boundary is global farm-to-retail, which is less relevant than a Dutch factor.

---

## 5. Surplus destinations (P23)

| Destination | Sector evidence | Proposed range for AH (share of daily surplus) | Class |
| --- | --- | --- | --- |
| Discounted sale | Subtracted before WUR's "losses"; AH bread markdowns up to 70% (S1) | **Model output**, not an input. Depends on P10–P14 | — |
| Donation | WUR gives no bakery share; AH 2023 donated 1.3 M kg across **all** categories (S7) | 0–5% | Assumption |
| Animal feed | WUR: 76% of bakery losses (bread, part-baked, pastries) went to feed, p. 5. AH 2023: 10 M kg of old bread to feed (S7) | 60–90% of what remains after markdown and donation; base 76% | Proxy |
| Fermentation / biogas | WUR: main route for unsold food overall, p. 5 | Remainder, 10–40% | Proxy |
| Incineration / landfill | WUR: mainly glass and cans | ~0% for bread | Proxy |

A range rather than one split, because the WUR shares are sector averages and AH's own 10 M kg feed figure has no matching denominator. The feed share matters twice: it decides **waste vs loss** (#9), and it changes end-of-life emissions (P24).

---

## 6. Albert Heijn bread SKUs (P15, P21)

**These are shelf prices, not procurement costs.** Prices include VAT. The Dutch low VAT rate for food is 9% (please confirm for 2026). Ex-VAT = price / 1.09. Read on ah.nl on **2026-11-02**. No bonus offer was active on any of the five.

| # | Product | URL | Price (€, incl. VAT) | Weight (g) | Promotion | Note |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | AH Volkoren heel | [wi112356](https://ah.nl/producten/product/wi112356/ah-volkoren-heel) | 0.99 | ~770 (implied: 22 × 35 g portions; weight not printed) | None | Budget wholemeal |
| 2 | AH Extra lang lekker tijger volkoren heel | [wi523365](https://www.ah.nl/producten/product/wi523365/ah-extra-lang-lekker-tijger-volkoren-heel) | 1.09 | ~770 (implied) | None ("Prijsfavoriet" is a standing label, not a promo) | Longer-life range |
| 3 | AH Rond volkoren heel | [wi487022](https://www.ah.nl/producten/product/wi487022) | 1.89 | ~770 (implied) | None | Bakery shelf |
| 4 | AH Vloerbrood wit heel | [wi485697](https://www.ah.nl/producten/product/wi485697/ah-vloer-wit-heel) | 2.69 | ~770 (implied) | None | Bakery shelf, white |
| 5 | AH Vloer waldkorn heel | [wi561021](https://www.ah.nl/producten/product/wi561021) | 2.69 | **800 (stated)** | None | Bakery shelf, multigrain |

Caveats:

- Only #5 prints a net weight. For the others, 22 portions of 35 g implies ~770 g, but AH loaves are often sold as 800 g. **Check the pack or a second page before using P21.**
- One related-products carousel showed #2 at €1.05; its own page said €1.09. I used the product page.
- Some range is bake-off and some may be supplied finished (#1 and #2 look like packaged supplied bread). That matters for #8 and for which SKUs go into the model.
- Price spread is almost 3× (€0.99–2.69). The SKU mix chosen at #18/#30 will move revenue a lot.

---

## 7. Bread gross margin (P16)

**No documented Dutch supermarket bread gross margin was found.** What exists:

| Evidence | What it says | Source |
| --- | --- | --- |
| Bakery share of consumer price | For bread, about **55%** of the consumer euro stays with the bakery: "…55% bij de bakkerij) en dus minder bij de supermarkt." Reference: 800 g brown bread, €1.00–1.06, 2011–2013 | LEI for ACM, *Prijsvorming van voedsel*, 2014, summary pp. 8–9 ([PDF](https://www.acm.nl/sites/default/files/old_publication/publicaties/13680_lei-rapport-prijsvorming-van-voedsel-2014-12-19.pdf)) |
| Supermarket average gross margin | **41%** over all products, 2011–2013; range 16% (chicken fillet) to 68% (onions, apples) | Same, p. 8 |
| Flour share | Flour is about 15–20% of bread costs | Same |
| Group margin | Ahold Delhaize underlying operating margin 4.0% (S24) | **Not a bread gross margin.** It cannot stand in |

**Derived ceiling.** If the bakery keeps ~55% and VAT (6% at that time) takes ~6%, the supermarket plus wheat and milling share is at most ~39% of the consumer euro, so the supermarket's bread gross margin was below ~40% of the ex-VAT price.

**Proposed range: 20–40% of the ex-VAT shelf price, base 30%. Class: assumption**, bounded by the LEI derivation above. It is 2011–2013 data for a standard brown loaf, before bake-off premium ranges, so it may not fit the €2.69 loaves.

Illustration only: for SKU #1 (€0.91 ex-VAT), unit cost would be €0.55–0.73.

**The group's net margin cannot stand in for a bread gross margin.**

---

## 8. Markdown verdict (P12)

**No.**

Knox, Cruijssen, van Lin & Wagenaar, *Navigating the Waste–Markdown Tradeoff: A Field Experiment Comparing Price and Information Interventions* (SSRN 7048139), was obtained and read on 2026-11-02. It estimates the effects of whole interventions (three vendor dynamic-pricing systems and a centralized discount bin) with a difference-in-differences design. It does not estimate how sales respond to discount depth, it covers seven fresh departments with **no bakery or bread** (cheese, dairy, deli meats, fish, meat, produce, prepared meals; §3.2), and store assignment was **not fully randomized** (§4.1: "the assignment was not fully randomized"; identification rests on parallel trends). So the paper gives us no identified price response for bread, and observational price–sales data can't supply one either, because discount depth moves together with freshness, inventory and time of day. P12 stays an assumption, and markdown is treated as **bounded sensitivity analysis**; C2 and C3 are reported as conditional ranges.

Filed / obtained: 2026-11-02, ~15:05 CT, full text downloaded from SSRN by Steven.

### What Knox et al. *does* give us (use as bounds and design guidance, not as a calibration)

Setting: one European chain of ~135 stores (not identified, and not Albert Heijn, which has far more stores), weeks 35/2024–21/2025. Each dynamic-pricing system ran in only five stores, for 8–18 weeks; the bin ran in 18 stores for 7 weeks. Table 4, pp. 19–21:

| Finding | Number | Use for us |
| --- | --- | --- |
| Pre-treatment discount depth | 31.5% average (Table 3) | Plausible conventional depth for C0 (P11), from a different category mix |
| Pre-treatment write-off rate | 1.23%; value wasted 1.84% of revenue (Table 3) | Context only; fresh departments, not bread |
| System A ("scale-up": discounts **more products**, shallower) | Stickering +0.49 pp, depth −3.8 pp, rescue rate +12.2 pp, waste value −16.1%, total loss −9.8% | Upper-ish bound for a markdown arm's effect on waste; mechanism is **coverage**, not depth |
| Systems B and C (shallower discounts only) | Depth −9.7 / −4.3 pp; no significant waste change; savings come from markdown cost | Cutting depth alone saved money on discounts but did not reduce waste |
| Centralized bin (information only) | Waste value −8.8%, total loss −6.1% | Shows salience matters; relevant to AH's app/ESL "Laatste Kans" channel |

Three design implications for the model:
1. **Coverage matters more than depth.** Our markdown sensitivity should vary *which/how many* loaves get marked down, not only how deep the discount is.
2. **"AI markdown" is a family of systems, not one effect.** Results depend on the objective coded into the algorithm, so C2 should be stated as a specific policy, not as "AI pricing".
3. **Its caveats carry over:** short windows, Hawthorne effects, a single retailer and country, five stores per system.

### New lead for bread specifically

Sanders R.E. (2024), "Dynamic pricing and organic waste bans: A study of grocery retailers' incentives to reduce food waste," *Marketing Science* 43(2):289–316. Knox et al. (p. 5) describe it as a structural model of the **artisanal bread category** at a U.S. grocer: dynamic pricing simulated to cut waste 21% and raise gross margin 3% versus the best static policy. It is model-based and from the U.S., so at most it is a proxy for P12. Worth a library request if anyone has time before 6 November.

---

## 9. Parameter cells (framework §3, columns 3–6)

Classes follow agenda #18: company / proxy / derived / assumption.

### Markdown

| ID | Parameter | Source | Class | Limitation | Owner |
| --- | --- | --- | --- | --- | --- |
| P10 | Markdown trigger | S1 (bread 2026: stepped during the day); S7 (*Brood van Gisteren*: next morning until 11:00); S18 (2019 pilot: by time to discard) | Company | Mechanisms only; exact step times are an assumption | C |
| P11 | Markdown depth | S1: up to 70%, stepped. S18: 10–60% in 2019 pilot (poultry, fish). S5: 31.5% average pre-treatment depth, fresh departments, other European chain | Company; proxy | Ceiling and structure, **not** a typical AH bread depth. Test e.g. 20/35/50/70% steps | C |
| P12 | Price response | None identified. S5 read: intervention-level DiD effects, no bread, not fully randomized; Sanders 2024 (bread, U.S., structural) not yet read | Assumption | Bounded sensitivity only. S5's −16% waste (System A) is a plausibility bound for the arm, not an elasticity | C |
| P13 | Substitution | None | Assumption | Range 0–50% of markdown sales displacing full-price sales | C |
| P14 | Strategic waiting | None | Assumption | Range 0–20% of customers delaying; interacts with P13 | C |

### Financial

| ID | Parameter | Source | Class | Limitation | Owner |
| --- | --- | --- | --- | --- | --- |
| P15 | Shelf price | ah.nl, five SKUs, 2026-11-02 (§6) | Company | Incl. 9% VAT; no promo; prices change. Not costs | C |
| P16 | Unit cost | LEI/ACM 2014 bound (§7) | Assumption | 20–40% gross margin on ex-VAT price. 2011–13 brown loaf; group margin can't stand in | C |
| P17 | Incremental labor | CAO Supermarkten VGL (S23): third-party monthly range €2,600–3,750, unverified | Proxy (wage); assumption (minutes) | Official hourly table not reached; minutes per batch unknown. Franchise stores use a different CAO | C |
| P18 | Disposal cost | None | Assumption | €/kg for feed or fermentation pickup unknown. Probably small next to product cost; test 0–0.15 €/kg | C |
| P19 | Technology cost | S1 (Bak built in-house, app), S18 (Pricer ESLs) | Company (mechanism); assumption (€) | No costs disclosed. Separate one-off from recurring; ESLs serve the whole store, so allocate only a share to bread | C |
| P20 | Human oversight | S1 (Bak used by bakery staff) | Company (existence); assumption (time) | Minutes per day unknown; test 5–30 min/store/day | C |

### Environmental

| ID | Parameter | Source | Class | Limitation | Owner |
| --- | --- | --- | --- | --- | --- |
| P21 | Unit mass | ah.nl (§6) | Company | Only one SKU prints weight (800 g); others ~770 g implied. Confirm | C |
| P22 | Bread emission factor | WUR 2025 Table 4, RIVM-based: 1.7 kgCO₂e/kg, bread and pastries (§4) | Proxy | Boundary not stated; confirm RIVM cradle-to-retail bread row. Range 0.5–6.6 (S19) | C |
| P23 | Destination split | WUR 2025 p. 5 (76% of bakery losses to feed); AH 2023 (S7) | Proxy | Range in §5; discounted share is model output | C |
| P24 | Disposal emissions by destination | None found. WUR p. 9 gives footprint of lost food, not end-of-life emissions | Assumption | Small next to P22 for bread; treat feed as a possible credit (displaced feed) only as a sensitivity | C |

---

## 10. Top five uncertainties

Ranked by how much they could move the result, which drives the sensitivity section.

1. **P12 price response and markdown coverage.** Knox et al. show the effect depends on how many products get marked down, not only on depth. Without an identified response, the size and even the sign of the markdown arm's profit effect depend entirely on an assumed response, so C2 and C3 can only be reported as ranges.
2. **P16 unit cost / margin.** Profit from cutting overproduction scales with unit cost, and the 20–40% range roughly doubles or halves the value of each unsold loaf avoided.
3. **Do supplier orders adjust? (#8, P22 split).** This decides whether forecasting gains reduce upstream production emissions at all, or only in-store finishing and losses.
4. **P22 emission factor and its boundary.** The literature range spans more than 10×, so the emissions result is uncertain in absolute terms even if the ranking of configurations holds.
5. **P13/P14 substitution and waiting.** If discounted bread mainly replaces full-price sales, or customers learn to wait, markdown revenue is cannibalised and profit can fall even as losses fall.

(Base demand level P01 also moves absolute numbers a lot, but it is B's row and mostly scales results rather than reordering them.)

---

---

## 11. Accounting under the narrowed design (D21)

The team narrowed the study to one relationship: **forecast accuracy → bread waste**, with stockouts as the guardrail and the computing cost of each forecasting method as the counterweight. Markdown is out of the modeled scope (verdict in §8) and is discussed qualitatively using Knox et al.

**Per store-day, for each forecasting method *f* and safety buffer *b*:**

```
bake_t      = forecast_t(f) × (1 + b)
waste_t     = max(0, bake_t − demand_t)          units left over
shortfall_t = max(0, demand_t − bake_t)          units customers wanted but couldn't buy
```

`demand_t` is observed sales on days without a stockout. Stockout days are flagged and treated as censored, following role B's method.

**Conversions (unchanged from sections 1–7):**

| Output | Formula | Inputs (row) | Class |
| --- | --- | --- | --- |
| Waste, kg | waste × unit mass | P21: 0.8 kg/loaf (800 g stated for one SKU; others ~770 g implied) | Company |
| Loss rate, % | waste / (sold + waste) | WUR denominator, so it is comparable with 5.2% | Proxy check |
| Waste cost, € | waste × unit cost | P16: 20–40% gross margin on ex-VAT price | Assumption |
| Lost margin, € | shortfall × (price − unit cost) | P15, P16 | Company; assumption |
| Food emissions, kgCO₂e | waste kg × 1.7 | P22, boundary to confirm | Proxy |
| Compute emissions, kgCO₂e | measured kWh × Dutch grid factor | P25–P26 measured; P28 | Measured; proxy |
| Food water, L | waste kg × bread water factor | RIVM water indicator; Poore & Nemecek cross-check. **Not yet read** | Proxy |
| Compute water, L | measured kWh × (on-site WUE + water per kWh generated) | Published WUE and generation water-intensity ranges. **Not yet read** | Proxy |

**Rules that still apply:**

- Lost sales appear once, as lost margin. No separate penalty is added.
- A loaf that is never baked shows up as lower waste cost. It is not also counted as "avoided write-off".
- Food and compute impacts are reported side by side on **two indicators, carbon and water**, with matched boundaries (bread: farm to shelf; compute: electricity + overhead + hardware share), and **not netted into one score**. Land, fertilizer runoff and e-waste are one-sided, so they are described, not scored.
- Food emissions for avoided waste count as avoided production **only if supplier orders adjust** (#8). We report both readings.
- The WUR 5.2% rate is used as a **validation check** on the baseline method, not to calibrate it.

**Rows dropped from the core model:** P10–P14 (markdown), P18 (disposal cost, small), P19–P20 (technology and oversight cost; discussed, not modeled) and P23–P24 (destination split, discussed).

**Top uncertainties for the narrowed design**, replacing §10 for the proposal:

1. **Transferability of demand.** The proxy demand is not AH's, so results are reported as relative changes.
2. **Unit cost (P16).** It scales every euro figure.
3. **The bake rule.** Real stores re-bake during the day and mark bread down, so "bake = forecast + buffer" probably overstates waste. We treat it as an upper bound.
4. **Do supplier orders adjust?** This decides whether waste avoided is also production emissions avoided.
5. **The emission factor's boundary (P22).**

---

## Not done here, on purpose

- No elasticity adopted from observational data.
- No overall "environmental benefit" claim from one indicator. Losses and emissions stay separate.
- Proxy tolerance (#5) is not pre-decided. That is a group decision.
