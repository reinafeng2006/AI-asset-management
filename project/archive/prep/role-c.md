# Role C — outcomes and accounting: preparation

Your objective: make model outputs translate into defensible money and emissions, and rank which uncertainties actually move the result.

## Before you start

1. [The preparation contract](../../stages/proposal-prep-contract.yaml) is **approved** at revision 1 under AUTH-PREP-01, so this work is authorized. Stay inside its scope: no model building, no paid data, no dataset download beyond a sample. Anything outside it needs its own approval.
2. Read [the brief](../../brief.md), [the bakery input inventory](../../artifacts/step-1/bakery-feasibility/input-inventory.md) and [its verification report](../../reviews/bakery-feasibility.md). The source labels S1 to S6 used below come from the inventory's access ledger.
3. Note the rule that governs all three roles: a number without a source is an assumption, and must be written down as one.
4. Work in `../artifacts/proposal/accounting-inputs.md`.

**Step 1 goes first regardless of how you order the rest**, because it is the only item whose turnaround you do not control.

## 1. Download the Knox paper now

Knox et al. (2026), *Navigating the Waste-Markdown Tradeoff: A Field Experiment* [S5]. [University record](https://research.tilburguniversity.edu/en/publications/navigating-the-waste-markdown-tradeoff-a-field-experiment-compari/); It is a **free working paper** on [SSRN 7048139](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7048139) — no library needed. SSRN's bot check blocks the AI, so a person has to click Download (a free SSRN login may be asked). Save it anywhere on your computer — not in the repository, since we shouldn't republish someone else's paper — and give the AI the file path so it can read it in full. This is a field experiment on exactly our question and is the highest-value missing document in the project.

## 2. Verify the WUR figures yourself

Open [the 2025 retail monitor](https://backend.wur.nl/sites/default/files/2026-07/WFBR%20Monitor%20Voedselverspilling%20NL%20retail%202025%20rapport%20v2.pdf) [S2] and confirm three things directly, recording the printed page and the exact wording:

1. Table 2, printed page 6: bread 5.2%, pastries 5.5%.
2. Printed page 3 footnote: procurement volume equals sales plus food losses.
3. Pages 1 to 4: the destination categories, and how loss is distinguished from waste — animal-feed diversion is excluded from waste but can remain within losses.

Verify rather than inherit. Note for the group that this is a participating-retailer sector rate: **not** an Albert Heijn rate, and **not** a non-AI baseline.

## 3. Write the profit identity

Full-price revenue + markdown revenue − procurement or production cost − incremental labor − disposal cost − technology cost.

Write the two no-double-count rules underneath it explicitly:

- Do not subtract lost-sales revenue if lower realized revenue already captures it.
- Do not add avoided write-offs on top of a procurement saving that is already counted.

Then list which terms you have a source for and which are currently empty.

## 4. Write the emissions and loss accounting

Keep two separate results: store-level food losses in kilograms, and upstream emissions. **Do not blend them into one score.**

State the boundary question you want the group to answer: cradle to store gate, or further downstream. Note the distinction that matters for interpretation — avoiding the production of bread that was never needed is not the same consequence as selling at a discount bread that already exists.

## 5. Find one bread emission factor

Candidates include the RIVM Dutch food footprint data, Poore and Nemecek, or Agri-footprint. Record value, unit, **lifecycle boundary**, source and date.

The boundary matters more than the number; a factor without a stated boundary is unusable. Note also that the WUR footprint-of-lost-food indicator is an accounting convention, not a causal estimate of emissions avoided by markdowns.

## 6. Handle surplus destinations

List the destinations: discounted sale, donation, animal feed, disposal. Note that WUR provides sector shares, and that transferring them to Albert Heijn requires a sensitivity check rather than a point assumption. **Propose a range to test instead of a single split.**

## 7. Record real SKU prices

Five bread SKUs from the Albert Heijn site, for example [Volkoren heel](https://www.ah.nl/producten/product/wi112356/volkoren-heel) [S6]. For each: product name, URL, price in euro, weight in grams, the date you looked, and whether a promotion was active.

Label the set clearly: these are **shelf prices, not procurement costs**.

## 8. Look for a margin

Search for a documented Dutch supermarket bread gross margin. If you cannot find one, record a bounded range with whatever sources you do have and label it an assumption. Note in your file that the group's net margin cannot stand in for a bread gross margin.

## 9. Reach the markdown verdict

Answer in one word, yes or no: can a markdown price response be identified for this setting? Then justify it in three sentences.

Observational price-sales correlation is confounded by freshness, inventory level and time of day, so the co-occurrence of discounts and sales in a dataset is not identification.

If nobody has downloaded the Knox paper in time, that is a real answer — **not established in time** — which moves markdown into bounded sensitivity analysis. It does not stall the session.

## 10. Fill your cells and rank the uncertainties

Take role A's parameter table and fill columns three to six for every row you own. Classify each as company data, proxy or assumption; a row with no honest classification stays an assumption.

Then rank the five parameters that most move the result, with one sentence each on why. This drives the sensitivity section of the proposal.

## Bring to the session

Verified WUR figures with page numbers · both accounting identities · emission factor with its boundary · five SKU prices · margin range · markdown verdict · filled parameter cells · top five uncertainties.

## Do not

Adopt an elasticity from observational data, claim an overall environmental benefit from a single indicator, or pre-decide proxy tolerance on your own — that is [a group decision](../session-agenda.md).
