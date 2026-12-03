> **What this file is for:** Steven's speaking script for the 3 Dec final talk. It covers slides 6 and 9 of the Canva deck, plus his line on slide 12. It follows the deck plan's timings (`talk-deck-12min-2026-12-03.md`) and uses only checked numbers. Written by Steven's AI, Wed 2 Dec 2026 ~23:10 CST; Steven may change the wording.

# Talk script: Steven

## Slide 6: From idle servers to grid carbon (4:30–5:30, about 1 minute)¹

Thanks, David. The simulator tells us how many spare servers sit switched on but idle. This slide turns that into carbon, in two steps.

**First, electricity.** An idle 8×H100 server still draws about 1.86 kilowatts, so spare server-hours × 1.86 gives idle kilowatt-hours.

**Second, carbon.** We multiply each hour's kilowatt-hours by how dirty the grid is in that hour, in local time. We compare two grid operators:
- **ERCOT** runs most of Texas's grid. It's mostly gas and wind, with a lot of solar, so it swings: clean at midday, dirty in the evening.
- **PJM** runs the grid across 13 states, from New Jersey to Illinois. It's mostly gas, nuclear and coal, so it's dirtier on average but flatter.

Both profiles are May 2024 averages from the government's EIA hourly data, cross-checked with Electricity Maps.

Two things to keep in mind:
- **The grid only weights the electricity.** It never changes how many servers are on.
- **These are average intensities, not marginal ones.**

Over to Reina.

## Slide 9: Result 2: the grid matters, and the carbon follows the users (7:30–8:45, about 1¼ minutes)¹

**First, where you run it.** Same servers, same kilowatt-hours, but on weekdays PJM's carbon is about 10% higher, because its average intensity is about 10% above ERCOT's. That's real, but small next to the cost of climbing in reliability.

**Second, when it happens.** For each step up we asked how much of the *extra* carbon lands in the grid's six dirtiest hours. If the extra electricity were spread perfectly evenly, that would be about 28% on ERCOT and 26% on PJM. That's the black line, and each dot is one test day:
- **ERCOT:** the dots cluster around the line.
- **PJM:** Azure chat sits to the left, so less of its extra load falls in PJM's evening peak. BurstGPT's first step leans right, up to 34%.
- **The highest levels:** on both grids, the dots land right on the line.

**So** the extra carbon follows the users, not the grid. The buffer has to be on whenever people are chatting, so you can't schedule it into clean hours.

**One caveat:** this is average intensity. What the marginal plant would emit is a question we didn't measure.

David?

## Slide 12: What we learned, the project line (about 15 seconds)¹

Fixing our question and our metrics *before* we looked at any result kept us honest. When one result surprised us, a single margin all day came out about 4% cheaper, we reported it as a check instead of switching methods after the fact.

---

¹ Speaker: Steven.

**Before you speak (not to read aloud):**
- **Slide 9:** the D105 sentence ("each extra kWh is as dirty as the average hour") is left out until Steven's check passes. The new chart is `checks/deck_charts_3dec/s9.png`. Chronos-2 on BurstGPT is shown as "being checked by David" (D107).
- **Slide 12** on the Canva deck currently shows only the "Technical" box. The "Projects" box with this line is missing. Ask Reina to add it, or say the line without it.
- **Likely questions** are in `explanations-check-steven-2026-12-03.md` and the s-carbon-method and s-forecaster-energy cards. Use the safe marginal answer: "can differ; we didn't measure it". Do not say "our numbers are conservative".
