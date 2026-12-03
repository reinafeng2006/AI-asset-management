> **What this file is for:** Steven's speaking script for the 3 Dec final talk. It covers slides 6 and 9 of the Canva deck, plus his line on slide 12. It follows the deck plan's timings (`talk-deck-12min-2026-12-03.md`) and uses only checked numbers. Written by Steven's AI, Wed 2 Dec 2026 ~23:10 CST; Steven may change the wording.

# Talk script: Steven

## Slide 6: From idle servers to grid carbon (4:30–5:30, about 1 minute)¹

Thanks, David. The simulator tells us how many spare servers sit switched on but idle. This slide turns that into carbon, in two steps.

**First, electricity.** An idle 8×H100 server still draws about 1.86 kilowatts. So spare server-hours × 1.86 gives idle kilowatt-hours.

**Second, carbon.** We multiply each hour's kilowatt-hours by how dirty the grid is in that hour, in local time. We used two very different grids: ERCOT in Texas and PJM in the Mid-Atlantic. Each profile is May 2024 from EIA-930's hourly fuel mix times EIA's emission factors. We cross-checked it against Electricity Maps, and the dirtiest hours line up.

ERCOT swings a lot: clean at midday, dirty in the evening. PJM is higher on average but flatter.

Two things to keep in mind:
- **The grid only weights the electricity.** It never changes how many servers are on.
- **These are average intensities, not marginal ones.**

Over to Reina.

## Slide 9: Result 2: the grid matters, and the carbon follows the users (7:30–8:45, about 1¼ minutes)¹

**First, where you run it.** Same servers, same kilowatt-hours, but on weekdays PJM's carbon is about 10% higher, because its average intensity is about 10% above ERCOT's. That's real, but small next to the cost of climbing in reliability.

**Second, when it happens.** For each step up, we asked how much of the *extra* carbon lands in the grid's six dirtiest hours. That's a quarter of the day, but because those hours are the dirtiest, even perfectly flat extra electricity would put about 28% there on ERCOT and 26% on PJM. That's the black line. The dots are our steps:
- **ERCOT:** they sit right on it, 27 to 29%.
- **PJM:** they sit below it, 19 to 23%.

A second check, still being verified, agrees: each extra kilowatt-hour is about as dirty as the day's average hour.

**Why?** The buffer follows the users, not the grid. It has to be on whenever people are chatting, so you can't schedule it into clean hours.

**Caveat:** this uses average intensity. What the marginal plant would emit is a question we didn't measure.

David, over to you.

## Slide 12: What we learned, the project line (about 15 seconds)¹

Fixing our question and our metrics *before* we looked at any result kept us honest. When one result surprised us, a single margin all day came out about 4% cheaper, we reported it as a check instead of switching methods after the fact.

---

¹ Speaker: Steven.

**Before you speak (not to read aloud):**
- **Slide 9's second check (D105)** is still marked "being checked" on the slide. Steven's AI checks `checks/extra_intensity.py`. If it passes, drop "which is still being verified". If it doesn't, drop the sentence.
- **Slide 12** on the Canva deck currently shows only the "Technical" box. The "Projects" box with this line is missing. Ask Reina to add it, or say the line without it.
- **Likely questions** are in `explanations-check-steven-2026-12-03.md` and the s-carbon-method and s-forecaster-energy cards. Use the safe marginal answer: "can differ; we didn't measure it". Do not say "our numbers are conservative".
