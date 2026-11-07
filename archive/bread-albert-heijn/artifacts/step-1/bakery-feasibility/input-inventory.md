# Albert Heijn bakery: input feasibility

Version 1.0 · 2026-10-29 · bounded source inventory, not a calibrated model.

Authority: user said “ok, proceed” after the proposed feasibility check of baseline sales/surplus, discount response, forecast errors and product costs. This authorizes that check and recording its results, not a full model or paid data. The earlier five-company screening contract is historical and does not cover this work. Exact resource limits were not separately agreed; no approved numeric budget is asserted. Internal working limit: one source audit and one independent review; no training, large dataset downloads or simulations.

## Conclusion

Proceed with the bakery workflow as a company-grounded scenario study. Public evidence supports its existence and supplies useful contextual benchmarks. A quantitative reconstruction of Albert Heijn's actual outcomes is not supported by the inspected sources. The main gaps are price response, absolute store demand, marginal costs and actual forecast errors. No low/base/high parameter values are adopted yet.

## Input inventory

| Input and unit | Evidence inspected | Classification | Permitted use / remaining issue |
| --- | --- | --- | --- |
| Operational workflow | Albert Heijn's 4 May 2026 announcement describes Bak, within-day baking adjustment and bakery markdown rollout [S1] | Company-reported | Establishes workflow setting, not proprietary decision rules |
| Reported waste reduction, kg | S1 reports 815,000 kg less bread waste in own stores in H2 2025; over 2 million kg/year is an expectation for the combined approach | Company-reported result versus target | Plausibility context only; baseline, denominator and causal identification are not supplied. Do not add overlapping figures or convert to a per-store effect without coverage data |
| Baseline bread losses / procurement mass | WUR 2025 monitor, Table 2 p.6: bread 5.2%; pastries 5.5% [S2] | Dutch sector proxy | Includes participating retailers, not an AH-specific rate or non-AI baseline. Report defines procurement as sales plus losses. Bread/part-baked bread is the closer category for an initially bread-only model |
| Surplus destination | S2 pp.1–4 distinguishes loss from human consumption and waste excluding animal-feed use | Sector definition/proxy | Separate discounted sales, donations, animal feed and disposal. Unsold inventory is not automatically waste; do not transfer sector destination shares to AH without sensitivity checks |
| Daily/hourly product sales | FreshRetailNet-50K card, fields and visible sample rows [S3] | External dataset candidate | Hourly sales and stockout flags can support forecasting-method tests. Sales are normalized, category IDs encoded; bakery identity and loaf/kg scale are not established. Cannot directly calibrate AH volumes |
| Alternative forecast dataset | TU Wien Zenodo README and source/license file [S4] | External dataset candidate, lower priority | Release removes identifiable grocers/products, feature names and absolute sales amounts. Cannot solve AH bakery scale. Main paper full text blocked in this check; archive not downloaded |
| Forecast errors by scenario | Neither S1 nor inspected AH material provides matched forecast/actual records | Missing company input | Estimate errors on a suitable proxy with chronological evaluation later, or use explicit error/bias ranges. No assumed percentage accuracy gain. Sales under stockouts are censored demand |
| Markdown response: extra sales, substitution, waiting | S3 has discounts but no identified AH bakery price-response curve; relevant field-experiment lead S5 | Unresolved | Observed price-sales correlations are confounded by freshness, inventory and timing. Do not assign an elasticity from this screen. Full S5 PDF returned 403; abstract is orientation only |
| Sale prices, EUR/item; mass, kg/item | AH product page [S6] accessible, including named product recommendations with prices | Company listing, incomplete SKU audit | Freeze exact selected SKU, date, weight and tax treatment later. Visible prices are not procurement costs; no product chosen here |
| Procurement / production cost, EUR/item | No AH bakery unit-cost disclosure established in inspected sources | Assumption/proxy required | Use documented margins or cost ranges later; group net margin cannot stand in for bread gross margin. Include labor and baking separately without double counting |
| Baking schedule, shelf life, capacity, labor | S1 establishes within-day decisions but not numeric operating parameters | Missing / future assumptions | Required for operational simulation. Begin with a narrow bread assortment and representative store only if team accepts explicit scale assumptions |
| Compute cost/energy; food emission factors | Not quantified in this four-input audit | Next evidence task | Forecasting is not necessarily an LLM/token workload. Count training, inference, hosting and incremental equipment separately. Check lifecycle boundary before using bread factors |

## Feasible comparison, still a design proposal

A conventional forecasting + fixed-markdown baseline; forecasting change only; markdown change only; combined. Hold external demand conditions and service expectations comparable. Human approval and computing intensity are separate choices, not automatic performance improvements. Better forecasting changes the surplus available for markdown, so intervention savings are not additive.

Start from a representative store and a small bread assortment rather than all bakery products. National extrapolation is unsupported until store coverage, assortment and volume are established. Netherlands is a proposed operational boundary grounded in S1, not an independently chosen team-wide geography.

Accounting: full-price and markdown revenue minus procurement/production, incremental labor, disposal and technology costs. Do not additionally subtract lost-sales revenue if lower realized revenue already captures it, or add avoided write-offs to an already-counted procurement saving. Track availability alongside profit and losses.

Environmental results: report store food losses and lifecycle emissions separately. Avoided production and sale of already-produced surplus have different consequences. Customer substitution, household waste, animal-feed displacement and supplier responses remain explicit boundary assumptions. WUR's footprint-of-lost-food indicator is not automatically a causal estimate of emissions avoided by markdowns.

## Source access ledger

- **S1 — AH bakery announcement, 4 May 2026:** [full Dutch company text](https://nieuws.ah.nl/albert-heijn-zet-ai-in-op-de-broodafdeling-om-voedselverspilling-tegen-te-gaan/). Relevant sections: summary, Slim bakken én slim afprijzen, Bak-applicatie. Read during preceding workflow assessment; evidence reused.
- **S2 — WUR 2025 retail monitor:** [10-page PDF](https://backend.wur.nl/sites/default/files/2026-07/WFBR%20Monitor%20Voedselverspilling%20NL%20retail%202025%20rapport%20v2.pdf). Read definitions/method pp.1–2, results pp.3–6, environmental method p.8. [English overview](https://www.wur.nl/en/news/food-waste-supermarkets-annual-Dutch-survey). Earlier 2024 edepot link returned 403; the 2025 PDF was accessible. Use title/content/year rather than unreliable draft footer identifiers in this PDF.
- **S3 — FreshRetailNet-50K:** [original publisher dataset card and preview](https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K). Read fields, sample rows and CC BY 4.0 license. Normalized sales and stockout annotations verified; raw files not downloaded or tested. No operational baseline adopted.
- **S4 — Grasmann/Musliu dataset:** [Zenodo record](https://zenodo.org/records/19139261), [README](https://zenodo.org/records/19139261/files/README.md?download=1), [source/license note](https://zenodo.org/records/19139261/files/source_and_license.txt?download=1). Read metadata files. 820.1 MB archive not downloaded; full article access returned 403. No inferred schema beyond metadata.
- **S5 — Knox et al., Navigating the Waste-Markdown Tradeoff (2026):** [university record](https://research.tilburguniversity.edu/en/publications/navigating-the-waste-markdown-tradeoff-a-field-experiment-compari/), [SSRN](https://ssrn.com/abstract=7048139). Bibliographic/abstract lead only; full-text PDF blocked. No effect size or elasticity imported.
- **S6 — AH product listing:** [AH Volkoren heel](https://www.ah.nl/producten/product/wi112356/volkoren-heel). HTML accessible but target-SKU price extraction incomplete; related products/prices visible. No numerical baseline price adopted.

## Next decision and follow-up

The team must accept or reject a proxy-based representative-store scenario study. This is different from reproducing AH's actual financial/environmental impact. If accepted, next validate a small dataset sample and identify a defensible markdown-response model; these are proposed tasks, not executed here. Prioritize price response and unit economics before refining compute assumptions. If price response cannot be justified, keep markdown as bounded sensitivity analysis rather than claim an empirically calibrated pricing policy.

## Review and handoff

Independent review of v1.0: [scoped verification](../../../reviews/bakery-feasibility.md) checks S2 definitions/denominator, S3 scaling/identities and S4 disclosure limits. No blocking defects; AH-specific effects remain not_verifiable. Other sources are not independently reverified. No numerical model, training or dataset extraction was performed. Resource usage is estimated, not metered: producer/orchestration approximately 8,000 tokens, reviewer approximately 1,800; no separately approved numerical limit is claimed. This appended handoff does not alter the reviewed input claims.
