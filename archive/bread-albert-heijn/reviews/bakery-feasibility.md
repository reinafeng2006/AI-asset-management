# Verification report: bakery input feasibility

Stage: bounded four-input feasibility check, user authorization “ok, proceed.” No numerical resource budget was approved; the previous company-screening contract is not reused as authority.
Artifact and exact version: `project/artifacts/step-1/bakery-feasibility/input-inventory.md`, version 1.0, 2026-10-29.
Producer: root. Verifier: independent agent `/root/verify_company_screen`.
Cycle: 1.
Independence: verifier did not author or edit the inventory. Review covers S2 definitions/denominator, S3 fields and normalization, S4 metadata exclusions, and related inference limits. S1, S5 and S6 were not independently inspected during this review. No dataset archive download, training or simulation.

| Check | Evidence inspected | Verdict | Severity / repair condition |
| --- | --- | --- | --- |
| S2 bread losses and denominator | Full WUR PDF, printed pp.1–3 definitions/method and procurement footnote, pp.5–6 category description and Table 2 | pass | No blocking defect; the figure is losses relative to procurement mass, not an AH-specific non-AI baseline |
| S2 loss versus waste | Same report, pp.1–2 and Table 2 footnote | pass | Feed diversion is excluded from waste but can remain within losses; draft correctly distinguishes these |
| S3 normalized sales and stockouts | Original publisher Hugging Face card, Data Fields, plus visible rows | pass | Sales are globally scaled quantities, not established loaf/kg counts; stockout flags are present; encoded product/category identities do not identify bakery products |
| S4 release exclusions | Zenodo source_and_license.txt and README, read in full | pass | No blocking defect: identifiable entities, feature names and absolute sales amounts are excluded; this is not proof of AH transferability |
| Actual AH forecast errors, causal markdown response and unit economics | Not established by checked sources | not_verifiable | Scientific gaps correctly retained; cannot become calibrated inputs without evidence or explicit assumptions |
| Inference and authority boundaries | Inventory conclusions, scenario proposal and next-action section | pass | No model execution claimed; recommendation remains conditional on team acceptance. No approved numeric budget asserted |

## Source locators

- [S2 WUR full PDF](https://backend.wur.nl/sites/default/files/2026-07/WFBR%20Monitor%20Voedselverspilling%20NL%20retail%202025%20rapport%20v2.pdf): Table 2 printed p.6 lists bread 5.2% and pastries 5.5%. Printed p.3 footnote sets procurement volume equal to sales plus food losses. The methods correct for human-consumption destinations where data allow; animal-feed use is excluded separately when calculating waste. This sector statistic must not be relabeled store-level discarded bread.
- [S3 FreshRetailNet-50K](https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K): Data Fields describes both daily and hourly sales as multiplied by a global normalization coefficient; stockout columns and encoded category IDs are explicit. Preview supports access to examples, not tested programmatic usability or valid identification of latent demand.
- [S4 source/license metadata](https://zenodo.org/records/19139261/files/source_and_license.txt?download=1): Sales Data section explicitly describes publication permission for anonymized data excluding feature names and absolute amounts. [README](https://zenodo.org/records/19139261/files/README.md?download=1) points to the paper for column definitions. The CC BY statement in the source note applies to the weather source; it should not be generalized to all raw partner data. The inventory makes no such generalization.

Checks rerun after repairs: none; no blocking repair requested.
Unresolved challenger observations: demand under stockouts and markdown effects cannot be recovered merely because sales and discounts coexist in a dataset. An AH-inspired proxy simulation is distinct from reconstructing AH's actual outcomes. Draft states both limitations. WUR's accounting convention is not automatically a physical stock-flow identity for the eventual model.
Resources: roughly three minutes and 1,800 tokens, internal estimates only; exact tokens/cost unavailable. Not user-approved numeric limits.
Decision-readiness: **pass for presenting this input inventory and its limitations within the inspected scope**. Not a pass for a calibrated AH model, scientific effects, or independent verification of unreviewed sources.
Next action: present the proxy-versus-company-specific evidence distinction for team decision; further dataset tests/model development require their own authority. No automatic new-stage authorization.
