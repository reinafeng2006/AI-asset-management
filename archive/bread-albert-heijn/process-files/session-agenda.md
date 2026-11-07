# Group meeting plan

> **Archived 2 Nov 2026.** The meeting was overtaken by the focus switch to forecast accuracy → bread waste (D21, D22). Answer #0 still stands; #1, #5, #12, #19 and #23 are superseded by the [proposal](../artifacts/proposal/proposal.md). Current to-dos are in [proposal-requirements.md](../proposal-requirements.md).


Version 4.0 · 2026-11-02 · for the meeting before the 6 November proposal. **This file is also the meeting record**: fill in the Answer column as you go.

How it works:

- **We work through everything together, in order.** No one owns a step, and we don't assume anyone has done any preparation.
- **AI** = Claude, open during the meeting. It does the legwork: looks things up, reads sources, opens data, lays out the choices, writes down answers and drafts text.
- **We** decide every question. Only a few steps need a person's hands; those are marked **👤**.
- Each step only needs the steps above it.
- Choices are listed in no particular order.
- **"Not decided yet" is an allowed answer.** It's better than making something up.
- We can't contact Albert Heijn. Anything not published online stays an assumption, and the proposal says so.

---

## Part 1 — What the proposal needs, and what is still missing

The course asks for these parts ([details](../proposal-requirements.md)). The last column says which step fills the gap.

| Proposal part | What we already have | What is still missing | Filled at |
| --- | --- | --- | --- |
| Header: team name, members, emails | Our names | Team name and emails; whether our 23 October submission named the same focus | #0 |
| The idea in one paragraph | A draft focus statement | The final research question | #1, #2 |
| Background, and why it is doable | Facts about Albert Heijn's AI bakery tools ([data register](../artifacts/inputs/data-availability.md)) | How much borrowed data we accept; how big the study is; how we quote AH's waste numbers | #5–#7, #17 |
| Related work | Five relevant studies, mostly seen only as summaries | Which ones to cite | #22a |
| What data we need and how we get it | A list of every number the model needs (P01–P34); candidate datasets | Which dataset; whether discount effects can be measured; the money and emissions numbers; how to turn data into euros and kg | #3, #4, #15, #18 |
| What analysis we do | A workflow picture; four AI setups (draft) | How the model works: baking, waste, results, the "no AI" case, discounts, computing | #8–#14, #16 |
| Where creativity is needed | A two-sentence draft | Agreement | #22 |
| How we know we succeeded, and the expected benefit | — | What counts as a result; the expected benefit; the biggest uncertainties | #19, #20 |
| Plan with dated milestones | Course deadlines | Our own steps and dates | #26 |
| What the results will look like | — | Empty tables and charts | #23 |
| What critics would say (red team) | Three draft criticisms | Agreement | #21 |

**Already in the repository, as AI drafts nobody has checked yet:** the [data register](../artifacts/inputs/data-availability.md) and the [framework draft](../artifacts/step-1/framework-v0.1.md) — workflow, four setups, the list of numbers, the press release read in full, and drafts of the "no AI" case, criticisms, creativity and teacher questions. **Not done:** no dataset checked yet. **Since then:** one teammate added [C's notes](../artifacts/inputs/accounting-inputs.md) (Knox paper read, prices, margin, emissions and leftover numbers). It's unchecked, and we go through it at #2a, #4, #16 and #18.

---

## Part 2 — Before we start

- 👤 One person brings the laptop with Claude open and this file.
- 👤 Everyone pulls the latest `main`.

---

## Part 3 — In the meeting, step by step

### Step 0 · Quick check

| # | Question | AI | Answer |
| --- | --- | --- | --- |
| 0 | Team name and everyone's email. Did our 23 October submission describe the same project? If not, we add one sentence to the proposal. | — || Team **THE CHILI**: Reina Feng (reinafeng2006@uchicago.edu), Steven Zhang (stevenz66@uchicago.edu), David Lee (djlee2@uchicago.edu). The 23 October focus was different → the proposal adds one sentence explaining the change |

### Step 1 · What is the project?

| # | Question | Choices | AI | Answer |
| --- | --- | --- | --- | --- |
| 1 | **Our research question, in one sentence** | Start from the focus statement in [proposal-requirements.md](../proposal-requirements.md) | Shows the draft; rewrites the wording as we talk || Adopted as drafted: "How do different levels of AI use in Albert Heijn's bakery forecasting, baking and markdown workflow change operating profit, store-level bread losses, and the associated greenhouse-gas emissions — including the added computing cost and energy?" |
| 2 | **Does the workflow picture look right?** Forecast → bake → discount → what happens to leftovers. We also assume AI changes how stores *react* to demand, not how much people want to buy | Keep / change | Shows [the picture](../artifacts/step-1/framework-v0.1.md) || Keep the four steps. Demand is not changed by AI itself, but can change with other factors such as discounts (handled at #12) |

### Step 2 · Find out what data we actually have

This is work, not just discussion. One teammate has already read the Knox paper and written up the findings in [C's notes](../artifacts/inputs/accounting-inputs.md). Those notes aren't checked yet, so we go through them together here.

| # | Task or question | Choices | AI | Answer |
| --- | --- | --- | --- | --- |
| 2a | **Check what the Knox paper found** ([C's notes](../artifacts/inputs/accounting-inputs.md) §8). Done already: a teammate downloaded and read it. The results:<br>• It tested several discount systems in about 135 stores of one European chain — **no bread or bakery**, and stores weren't randomly picked.<br>• It doesn't measure how much more sells per extra % off.<br>• Discounting **more products** cut waste (−16% in value); just making discounts **shallower** saved money but didn't cut waste.<br>• Making discounts easier to see cut waste −9%.<br>• The average discount before the test was 31.5%. | Agree with the reading / disagree | Opens the paper's key tables if we want to check a number || Agree with Steven's reading. For shopper response to discounts, set the range from studies of other European bakeries/bread in general (search started in the meeting) |
| 3 | **Which outside dataset do we use for bread demand, if any?** No public data comes from Albert Heijn itself | One of the candidates in register §5 / none | Opens the candidates and shows a small sample of real rows: what's in it, what's missing, and whether it has real amounts or only rescaled ones | |
| 4 | **Can we find out how much more bread sells when it's discounted?** The notes say **no**: the Knox paper doesn't measure it, and our own data can't either, because discounts come together with older bread and end-of-day timing. So discounts would be tested over a range of guesses. Possible bread lead: Sanders (2024), a U.S. model of artisan bread — not read yet | Yes / no / not clear yet | Can look for the Sanders paper || No company-specific number. Use a range from other bread/bakery price studies instead (see #12) |

### Step 3 · How far can we go with borrowed data?

| # | Question | Choices | AI | Answer |
| --- | --- | --- | --- | --- |
| 5 | **Are we OK modeling an "example Albert Heijn store" using other countries' data?** And what does that stop us from claiming? | Yes, with clear labels / No | Lists what's borrowed and what's company data || Yes (decided early, during #2a). Model an example store; AI savings are a **model output**, not taken from AH. AH's 815,000 kg claim is only a ballpark check. We cannot claim what AH actually saved or spent |
| 6 | **Do we use our rough estimate of Albert Heijn's national bread sales** (about 220–290 million kg a year, a calculated guess)? | Not at all / one sentence for context / as a range to scale up results | Explains how the estimate was built ([details](#6--the-rough-national-estimate)) | |
| 7 | **How big is the study?** | One store / a group of stores / the whole country / one store plus a national range ([details](#7--how-big-is-the-study)) | Shows what each choice needs and rules out; can look up the exact Dutch store count | |

### Step 4 · How the model works

| # | Question | Choices | AI | Answer |
| --- | --- | --- | --- | --- |
| 8 | **Do stores bake from scratch, or just finish half-baked bread from a factory?** And if the AI says "bake less", does the factory also make less? ([details](#8--baking-from-scratch-or-finishing)) | Finishing / from scratch / try both | Shows the evidence (probably finishing — not confirmed); can search ah.nl product pages and trade news | |
| 9 | **Does bread sent to animal feed count as waste?** WUR says no; AH's 2023 total seems to say yes | Counts / doesn't count | Shows both sides (register §3.3); can look for AH's 2024 definition | |
| 10 | **What results do we calculate?** Profit, greenhouse-gas emissions, and kg of bread lost — kept separate, never added into one score. Draft formulas in [C's notes](../artifacts/inputs/accounting-inputs.md) §2–3:<br>• **Profit** = full-price sales + discounted sales − cost of bread baked − staff time − disposal − AI system cost.<br>• **Bread lost** = loaves not sold, not discounted, not donated. "Wasted" = lost minus what goes to animal feed (if #9 says feed doesn't count).<br>• **Emissions** = making the bread + finishing it in store (if bake-off) + what happens to leftovers + computer electricity (if #14 says yes).<br>No-double-counting rules:<br>• If a store runs out, the lost sales already show up as lower revenue — no extra penalty.<br>• Bread that's never baked is just a lower cost — don't also count it as "saved waste".<br>• **Discounting doesn't save the emissions of making the bread**, because the bread already exists. It only does if stores then order less.<br>Open: count only up to the store (C suggests this), or also what happens at home? | Confirm the formulas / change them; store only / beyond the store | Writes the final formulas down as we agree them | |
| 11 | **What does "no AI" look like?** Which old-style discount rule do we use? ([details](#11--the-no-ai-discount-rule)) | Next-morning discount AH really used / a fixed evening discount / both | Shows the draft in [framework §6](../artifacts/step-1/framework-v0.1.md) | |
| 12 | **How do we handle discounts in the model?** | Use a real measured effect (only if #4 found one) / try a range of guesses | — || Range of guesses (decided early). Shopper response to discounts: **elasticity −0.5 to −2** (draft). Low end ≈ everyday bread price studies (Scotland scanner data, from summary only); high end = our assumption that end-of-day discounts get a stronger reaction. To firm up later from bread-discount studies read in full |
| 13 | **Are the four setups right?** No AI · AI forecasting only · AI discounting only · both. The savings from "both" are not just the two added together | Keep / change | Shows [framework §2](../artifacts/step-1/framework-v0.1.md) | |
| 14 | **Do we count the computer electricity the AI uses?** If yes: training, running and hosting counted separately | In / out | Shows what's known (register §4.5) | |

**Stop here and check: #1–#14 all have an answer (or "not decided yet"). Only then do we start writing.**

### Step 5 · The numbers

| # | Question | Choices | AI | Answer |
| --- | --- | --- | --- | --- |
| 15 | **How do we turn the dataset's numbers into euros and kg?** Many datasets are rescaled, so the real amounts are hidden | A method / we can't | Shows what the dataset from #3 allows | |
| 16 | **What do we do with the WUR figure (5.2% of bread is wasted)?** From [C's notes](../artifacts/inputs/accounting-inputs.md) §1:<br>• It's an average over Dutch supermarkets, not Albert Heijn's own rate. It may already include AH's AI, depending on the year it covers (not yet confirmed).<br>• It's 5.2% of bread **bought in** (sold + lost), not of bread sold, so our model must use the same base.<br>• Discounted, donated and stolen bread is taken out before it's counted.<br>• WUR counts bread sent to animal feed as "lost" but not "wasted".<br>• Page numbers still need checking with the PDF open. | Use it to set up the model / use it to check the model — not both | Opens the WUR report to confirm page numbers | |
| 17 | **How do we quote Albert Heijn's own waste numbers?** 2023 and 2024 don't add up ([details](#17--quoting-albert-heijns-waste-numbers)) | 2024 only, with a warning / both years, explained / percentages only | Shows the numbers | |
| 18 | **Go through the list of numbers (P01–P34).** Mark each one: from AH / borrowed / calculated / guessed. The notes have already filled P10–P24 ([C's notes](../artifacts/inputs/accounting-inputs.md) §9). The ones to agree on:<br>• **Prices:** five AH loaves on ah.nl, €0.99–2.69, including 9% VAT. Only one label shows a weight (800 g); the rest are probably ~770–800 g.<br>• **Profit margin:** no real figure found. Guess 20–40% of the price before tax, based on a 2014 Dutch study.<br>• **Emissions:** 1.7 kg CO₂e per kg of bread (WUR, using Dutch RIVM data). But we don't know how far along the chain that number counts. Other studies range from 0.5 to 6.6.<br>• **Where leftovers go:** most goes to animal feed (60–90%), some to biogas (10–40%), very little donated (0–5%).<br>• **Pure guesses still:** disposal cost, staff time, AI system cost, and how many customers just wait for the discount. | — | Fills the list as we go; can look up the RIVM bread number and the loaf weights | |

### Step 6 · What counts as success

| # | Question | AI | Answer |
| --- | --- | --- | --- |
| 19 | **What counts as a good result, and what benefit do we expect?** A clear trade-off counts. So does "the evidence isn't strong enough to say" | — || Partly decided early: AI cost is reported as a **break-even** ("AI pays off if it costs less than €X per store per year"), not a guessed number. Rest open |
| 20 | **Which five numbers could change our answer the most?** These are what we test. C's draft ranking ([C's notes](../artifacts/inputs/accounting-inputs.md) §10):<br>1. **How shoppers react to discounts**, including how many products get discounted. Without this, even whether discounting gains or loses money is unclear.<br>2. **Cost per loaf / profit margin** (guessed 20–40%). It roughly doubles or halves the value of each loaf not wasted.<br>3. **Does the factory make less when stores bake less?** This decides whether better forecasting cuts emissions upstream at all.<br>4. **The emission factor** (0.5–6.6 kg CO₂e/kg in studies). Absolute emissions are very uncertain, even if the ranking of setups holds.<br>5. **Do discounted loaves just replace full-price sales, or do shoppers learn to wait?** Then losses fall but profit can drop.<br>Also: how much bread one store sells. It mostly scales everything up or down rather than changing the ranking. | Keep / reorder / swap | Turns the final list into the test plan | |

### Step 7 · Graded written parts

| # | Question | AI | Answer |
| --- | --- | --- | --- |
| 21 | **What would critics say, and how do we answer?** ("Red team" = we play our own harshest critic before the teacher does.) Four draft criticisms, updated with [C's notes](../artifacts/inputs/accounting-inputs.md). Pick three:<br>1. **"Your numbers aren't Albert Heijn's."** Now partly true, partly not: bread prices are real AH prices, but the profit margin is a guess (20–40%), the emission factor is a Dutch average, and demand still comes from other countries. *Answer:* we model an example store and label every number by where it comes from.<br>2. **"Your 'no AI' case is made up."** *Answer:* it uses a discount rule AH really ran, and the Knox paper gives a realistic old-style discount depth (31.5%, from another chain). We also test different versions of it.<br>3. **"You don't know how shoppers react to discounts."** Now confirmed: the Knox paper has no bread and doesn't measure this. *Answer:* we test a range of reactions, and — following Knox — vary *how many* loaves get discounted, not only how deep.<br>4. **"Your environmental benefit is too big."** Now stronger than before: discounting sells bread that already exists, so it doesn't cut the emissions of making it; the factory may not make less when stores bake less; the emission factor's coverage is unknown and studies range 0.5–6.6; and WUR's 5.2% may already include AH's AI. *Answer:* we keep "making" and "leftover" emissions apart, make "does the factory make less?" a yes/no switch, and show the range. | Shows the full table with what each answer still can't fix ([framework §7](../artifacts/step-1/framework-v0.1.md)) | |
| 22 | **Where do we need new ideas?** | Shows two sentences ([framework §8](../artifacts/step-1/framework-v0.1.md)) | |
| 22a | **Which related studies do we cite?** | Shows the list (register §6). Most were seen only as summaries, so we can't make strong claims from them | |
| 23 | **What will the final results look like?** Sketch the tables and charts, with labels but no numbers | Turns the sketch into a clean draft || Partly decided early: include the break-even AI cost in the results tables. Rest open |

### Step 8 · What's left, and when

| # | Question | AI | Answer |
| --- | --- | --- | --- |
| 24 | **How do we finish the writing?** Together in one sitting, or split up and then merged | — | |
| 25 | **What do we still look up before 5 November?** ([list](#25--what-to-still-look-up)) | Does the lookups. We only pick which ones are worth it | |
| 26 | **Our dates toward 19 November, 3 December and 10 December** | — | |
| 27 | **What do we ask the teacher on 5 November?** | Shows six draft questions ([framework §9](../artifacts/step-1/framework-v0.1.md)) | |
| 28 | **Write it all down** | Writes the answers into [decisions.md](../../../project/decisions.md) as D21 onward | |

---

## Part 4 — After the meeting

| Date | AI work | Our work |
| --- | --- | --- |
| Mon 2 Nov, after the meeting | Records the decisions; updates the list of numbers and the framework; does the lookups chosen at #25 | — |
| Tue 3 Nov | Writes a **first draft of the whole proposal** from our decisions, plus the workflow figure and the milestone table | Edit the draft until we'd defend every sentence |
| Wed 4 Nov | Checks that every claim has a source, numbers match the register, nothing claims more than the evidence, and the word count fits | Read it all the way through; agree on fixes |
| Thu 5 Nov | Makes the fixes; checks it fits on two pages | 👤 Ask the teacher in class; agree on the final version; **freeze** |
| Fri 6 Nov | Nothing. The AI doesn't submit | 👤 **Submit** |

---

## Background for the harder choices

### #6 — The rough national estimate

**About 220–290 million kg of bread a year** goes through Albert Heijn. It's our own calculation, built from three uncertain steps:

1. The Dutch eat about 900 million kg of bread a year. This is worked out from a 2020 news report.
2. Supermarkets sell 66–85% of it. Different sources disagree.
3. Albert Heijn has a 37–38% share. But that's its share of *money spent* at supermarkets, not of bread.

Using it "as a range to scale up" only makes sense if #7 includes the whole country. Register §3.2.

### #7 — How big is the study?

| Choice | What we'd need | What we couldn't say |
| --- | --- | --- |
| One store, 3–5 bread types | A guess at one store's sales | Anything about Albert Heijn as a whole |
| A group of stores, all bakery products | Store-level data, which we **didn't find** | Not doable with what we have |
| Whole country, bread only | National sales, which we have **only as a rough range** | An exact national result |
| One store plus a national range | The one-store guess plus #6 as a range | A single national number |

There are about 1,195 Dutch stores. That's also our own calculation. Register §3.1–3.2.

### #8 — Baking from scratch, or finishing?

Albert Heijn probably finishes ("bakes off") half-baked bread made in factories:

- its own announcement says *afbakken*;
- it sells a bake-off range;
- supermarkets switch between bread factories based on price.

None of this confirms it.

**The question that matters most:** suppose the AI tells a store to bake less, but the factory keeps making the same amount. Then the bread is still produced, and less waste in the store doesn't mean fewer emissions. Register §3.6.

### #11 — The "no AI" discount rule

| Choice | What it is | The catch |
| --- | --- | --- |
| Next-morning discount | Albert Heijn really did this (*Brood van Gisteren*: yesterday's bread, cheaper, until 11:00) | It differs from the AI discount in *when* and *how much* at the same time, so we can't tell which one made the difference. And bread has to last into a second day |
| Fixed evening discount | A same-day discount at a set hour | We made it up, but it's easy to compare with the AI version |
| Both | Run two versions of "no AI" | One more scenario to model |

Register §3.4–3.5.

### #17 — Quoting Albert Heijn's waste numbers

Albert Heijn reports 55 million kg of food waste in 2023 and 33.6 million kg in 2024. That's a 39% drop. But its waste per euro sold improved only 8% that year, so the two numbers don't fit together.

The likely reason: 2023 included 10 million kg of bread sent to animal feed, and 2024 may not. **This is our guess, not confirmed.**

Also decide whether to say Albert Heijn's 815,000 kg bread claim is about 2.4% of its total waste. That compares bread against all food, possibly measured in different ways. Register §3.3.

### #25 — What to still look up

| What | Would help with | Who |
| --- | --- | --- |
| Sanders (2024), U.S. artisan-bread pricing model | #4, #12 | AI looks for a free copy; otherwise skip |
| Exact RIVM bread emission factor and which part of the chain it covers | #18 | AI; a human opens it in a browser only if the site blocks bots |
| How Albert Heijn defined waste in 2024 | #9, #17 | AI |
| Which factory bakes for Albert Heijn, and how | #8 | AI, from ah.nl product pages and trade news. If nothing is published, it stays an assumption |
| Exact number of Dutch stores | #7 | AI, from the annual report |

None of these blocks the proposal. If we don't find something, the proposal says so and what difference it makes. Full list: register §8.

---

## Note on numbering

The numbers #1–#28 are the same as in version 2.0 of this file. Other files point to them, so they stay. Two items are new: #0 and #22a.

The approved [preparation contract](../stages/proposal-prep-contract.yaml) uses the numbering of version 1.0:

- Its rule **C4** ("items 8 to 10") means #5, #12 and #3 here.
- Its rule **C3** ("item 13") means #16 here.

The contract's meaning is unchanged.
