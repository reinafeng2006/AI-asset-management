# Group meeting plan

Version 3.0 · 2026-11-02 · for the meeting before the 6 November proposal. **This file is also the meeting record**: fill in the Answer column as you go.

How to read it:

- **AI** = Claude. It does all the legwork: looks things up, reads sources, prepares the choices, writes first drafts, writes down what we decide, and checks the text.
- **Human** = the three of us. We do only what the AI can't or shouldn't:
  - **decide** — every choice in this file;
  - **get past things that block bots**, such as downloading a free paper from SSRN;
  - **ask the teacher**;
  - **edit and stand behind the final text** — it's our graded work;
  - **submit**.
- We can't contact Albert Heijn, and we don't need the library. Anything not published online stays an assumption, and the proposal says so.
- Steps are in time order. Each decision only needs the ones above it.
- Choices are listed in no particular order. Nothing here is a recommendation.
- **"Not decided yet" is an allowed answer.** It's better than making something up.

---

## Part 1 — What the proposal needs, and what is still missing

The course asks for these parts ([details](proposal-requirements.md)). The last column says which meeting step fills the gap.

| Proposal part | What we already have | What is still missing | Filled at |
| --- | --- | --- | --- |
| Header: team name, members, emails | Our names | Team name and emails written down; whether our 23 October submission named the same focus | #0 |
| The idea in one paragraph | A draft focus statement | The final research question | #1, #2 |
| Background, and why it is doable | Facts about Albert Heijn's AI bakery tools ([data register](artifacts/data-availability.md)) | How much borrowed data we accept; how big the study is; how we quote AH's waste numbers | #5–#7, #17 |
| Related work | Five relevant studies, mostly seen only as summaries | Which ones to cite | #22a |
| What data we need and how we get it | A list of every number the model needs (P01–P34); candidate datasets | Which dataset; whether discount effects can be measured; how to turn data into euros and kg | #3, #4, #15, #18 |
| What analysis we do | A workflow picture; four AI setups (draft) | How the model works: baking, waste, results, the "no AI" case, discounts, computing | #8–#14, #16 |
| Where creativity is needed | A two-sentence draft | Agreement | #22 |
| How we know we succeeded, and the expected benefit | — | What counts as a result; the expected benefit; the biggest uncertainties | #19, #20 |
| Plan with dated milestones | Course deadlines | Our own steps and dates | #26 |
| What the results will look like | — | Empty tables and charts | #23 |
| What critics would say (red team) | Three draft criticisms | Agreement | #21 |

---

## Part 2 — Before the meeting

| AI work (done) | Human work (small) |
| --- | --- |
| Data register: what is known, where it comes from, what is missing | **Download the Knox et al. paper** from [SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7048139). It's free and takes two minutes, but SSRN blocks bots. Then tell the AI where the file is — it reads it and reports before the meeting. This is the one source that could settle #4 and #12 |
| Draft workflow picture, four setups, list of numbers | Pick who brings the laptop and fills in this file |
| Albert Heijn press release read in full; company claims kept separate from proven effects | Everyone pulls the latest `main` |
| Drafts of: the "no AI" case, criticisms, creativity, questions for the teacher — all in [framework v0.1](artifacts/proposal/framework-v0.1.md) | |

---

## Part 3 — In the meeting, step by step

In every row, the humans decide. The AI column lists what is already prepared, and what Claude can do on the spot if it is open during the meeting.

### Step 0 · Quick check

| # | Question | AI | Answer |
| --- | --- | --- | --- |
| 0 | Team name and everyone's email. Did our 23 October submission describe the same project? If not, we add one sentence to the proposal. | — | |

### Step 1 · What is the project?

| # | Question | Choices | AI | Answer |
| --- | --- | --- | --- | --- |
| 1 | **Our research question, in one sentence** | Start from the focus statement in [proposal-requirements.md](proposal-requirements.md) | Ready: the draft statement. Live: rewrite the wording as we talk | |
| 2 | **Does the workflow picture look right?** Forecast → bake → discount → what happens to leftovers. We also assume AI changes how stores *react* to demand, not how much people want to buy | Keep / change | Ready: [the picture](artifacts/proposal/framework-v0.1.md) | |

### Step 2 · What data do we actually have?

Owned by one person each. The group asks questions but doesn't outvote them. If the owner isn't ready, write "not decided yet" and keep going.

| # | Question | Owner | AI | Answer |
| --- | --- | --- | --- | --- |
| 3 | **Which outside dataset do we use for bread demand, if any?** No public data comes from Albert Heijn itself | B | Ready: the dataset list (register §5). Live: open a small sample of a dataset if B asks | |
| 4 | **Can we find out how much more bread sells when it's discounted?** | C | Ready: what's known (register §4.2, §6). Knox et al. is so far seen only as an abstract summary; if someone downloads it first, the AI's reading is ready here | |

### Step 3 · How far can we go with borrowed data?

| # | Question | Choices | AI | Answer |
| --- | --- | --- | --- | --- |
| 5 | **Are we OK modeling an "example Albert Heijn store" using other countries' data?** And what does that stop us from claiming? | Yes, with clear labels / No | Ready: list of what's borrowed vs. company data | |
| 6 | **Do we use our rough estimate of Albert Heijn's national bread sales** (about 220–290 million kg a year, a calculated guess)? | Not at all / one sentence for context / as a range to scale up results | Ready: how the estimate was built ([details](#6--the-rough-national-estimate)) | |
| 7 | **How big is the study?** | One store / a group of stores / the whole country / one store plus a national range ([details](#7--how-big-is-the-study)) | Ready: what each choice needs and rules out | |

### Step 4 · How the model works

| # | Question | Choices | AI | Answer |
| --- | --- | --- | --- | --- |
| 8 | **Do stores bake from scratch, or just finish half-baked bread from a factory?** And if the AI says "bake less", does the factory also make less? ([details](#8--baking-from-scratch-or-finishing)) | Finishing / from scratch / try both | Ready: evidence (probably finishing — not confirmed) | |
| 9 | **Does bread sent to animal feed count as waste?** WUR says no; AH's 2023 total seems to say yes | Counts / doesn't count | Ready: the numbers on both sides (register §3.3) | |
| 10 | **What results do we calculate?** Profit, greenhouse-gas emissions, and kg of bread lost — each kept separate so nothing is counted twice | Confirm the list | Live: write the formulas down as we agree them | |
| 11 | **What does "no AI" look like?** Which old-style discount rule do we use? ([details](#11--the-no-ai-discount-rule)) | Next-morning discount AH really used / a fixed evening discount / both | Ready: draft in [framework §6](artifacts/proposal/framework-v0.1.md) | |
| 12 | **How do we handle discounts in the model?** | Use a real measured effect (only if #4 found one) / try a range of guesses | — | |
| 13 | **Are the four setups right?** No AI · AI forecasting only · AI discounting only · both. The savings from "both" are not just the two added together | Keep / change | Ready: [framework §2](artifacts/proposal/framework-v0.1.md) | |
| 14 | **Do we count the computer electricity the AI uses?** If yes: training, running and hosting counted separately | In / out | Ready: what's known (register §4.5) | |

**Stop here and check: #1–#14 all have an answer (or "not decided yet"). Only then can anyone start writing.**

### Step 5 · The numbers

| # | Question | Choices | AI | Answer |
| --- | --- | --- | --- | --- |
| 15 | **How do we turn the dataset's numbers into euros and kg?** Many datasets are rescaled, so the real amounts are hidden | A method / we can't | — | |
| 16 | **What do we do with the WUR figure (5.2% of bread is wasted)?** | Use it to set up the model / use it to check the model — not both | — | |
| 17 | **How do we quote Albert Heijn's own waste numbers?** 2023 and 2024 don't add up ([details](#17--quoting-albert-heijns-waste-numbers)) | 2024 only, with a warning / both years, explained / percentages only | Ready: the numbers | |
| 18 | **Go through the list of numbers (P01–P34).** Mark each one: from AH / borrowed / calculated / guessed | — | Live: update the list as we go | |

### Step 6 · What counts as success

| # | Question | AI | Answer |
| --- | --- | --- | --- |
| 19 | **What counts as a good result, and what benefit do we expect?** A clear trade-off counts. So does "the evidence isn't strong enough to say" | — | |
| 20 | **Which five numbers could change our answer the most?** These are what we test | Live: suggest a shortlist from the list of numbers | |

### Step 7 · Graded written parts

| # | Question | AI | Answer |
| --- | --- | --- | --- |
| 21 | **What would critics say, and how do we answer?** | Ready: three criticisms plus one backup ([framework §7](artifacts/proposal/framework-v0.1.md)) | |
| 22 | **Where do we need new ideas?** | Ready: two sentences ([framework §8](artifacts/proposal/framework-v0.1.md)) | |
| 22a | **Which related studies do we cite?** | Ready: the list (register §6). Most were seen only as summaries, so we can't make strong claims from them | |
| 23 | **What will the final results look like?** Sketch the tables and charts, with labels but no numbers | Live: turn the sketch into a clean draft | |

### Step 8 · Who does what, and when

| # | Question | AI | Answer |
| --- | --- | --- | --- |
| 24 | **Who writes which section?** One writer each, one person combines, one checker per section ([word budget](proposal-requirements.md)) | — | |
| 25 | **What do we still look up before 5 November?** ([list](#25--what-to-still-look-up)) | Does the lookups. Humans only pick which ones are worth it | |
| 26 | **Our dates toward 19 November, 3 December and 10 December** | — | |
| 27 | **What do we ask the teacher on 5 November?** Include whether using AI this way is fine | Ready: seven draft questions ([framework §9](artifacts/proposal/framework-v0.1.md)) | |
| 28 | **Write it all down** | Writes the answers into [decisions.md](decisions.md) as D21 onward, after the meeting | |

---

## Part 4 — After the meeting

| Date | AI work | Human work |
| --- | --- | --- |
| Mon 2 Nov, after the meeting | Records decisions as D21+; updates the list of numbers and the framework; does the lookups chosen at #25 | — |
| Tue 3 Nov | Writes a **first draft of the whole proposal** from our decisions, plus the workflow figure and the milestone table | Each person edits their own sections until they'd defend every sentence |
| Wed 4 Nov | Puts the edited sections together. Checks that every claim has a source, numbers match the register, nothing claims more than the evidence, and the word count fits | One person reads it all the way through; each of us reviews one other person's section. **The AI check doesn't replace ours** |
| Thu 5 Nov | Makes the fixes we agree on; checks it fits on two pages | Ask the teacher in class; agree on the final version; **freeze** |
| Fri 6 Nov | Nothing. The AI doesn't submit | **Submit** |

If the teacher says AI drafting isn't allowed, Tuesday flips: we write, and the AI only checks.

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
| The Knox et al. paper, in full | #4, #12 | Human downloads it from SSRN (two minutes); AI reads it |
| How Albert Heijn defined waste in 2024 | #9, #17 | AI |
| Which factory bakes for Albert Heijn, and how | #8 | AI, from ah.nl product pages and trade news. If nothing is published, it stays an assumption |
| Exact number of Dutch stores | #7 | AI, from the annual report |
| Dutch bread emission factor (RIVM) | the number list | AI; a human opens it in a browser only if the site blocks bots |

None of these blocks the proposal. If we don't find something, the proposal says so and what difference it makes. Full list: register §8.

---

## Note on numbering

The numbers #1–#28 are the same as in version 2.0 of this file. Other files point to them, so they stay. Two items are new: #0 and #22a.

The approved [preparation contract](stages/proposal-prep-contract.yaml) uses the numbering of version 1.0:

- Its rule **C4** ("items 8 to 10") means #5, #12 and #3 here.
- Its rule **C3** ("item 13") means #16 here.

The contract's meaning is unchanged.
