> **What this file is for:** Steven's own speaking script for the 3 Dec final talk. It covers slides 6, 7 and 10 of the current 13-page Canva deck, plus his line on slide 12. It follows the budgets in the team script (`talk-script-2026-12-03.md`, Reina's AI) and the slide text as read from Canva at about 03:10 CST on 3 Dec. It uses only checked numbers and plain words. Written by Steven's AI; Steven may change the wording.

# Talk script: Steven

## Slide 6: Turning idle servers into carbon (0:50, ends at 5:10)¹

There are two steps, and they're on the slide.

**First, electricity.** A server that's switched on but idle still draws about 1.86 kilowatts. That's one large AI server with eight GPUs. So idle server-hours × 1.86 gives idle electricity.

**Second, carbon.** We multiply that electricity by how dirty the grid is in that same hour. We used two US grids:
- **ERCOT, on the left,** runs most of Texas. It has a lot of wind and solar, so it's cleanest at midday and dirtiest in the evening.
- **PJM, on the right,** runs the grid for 13 states from New Jersey to Illinois. It's dirtier on average, and flatter.

Both come from US government hourly data.

One thing to remember: the grid only decides how dirty each kilowatt-hour is. It never changes how many servers are on.

## Slide 7: What we measure (0:40, ends at 5:50)¹

For each step up in reliability, from 90 to 95, 95 to 99 and 99 to 99.9 percent, we ask three questions:
1. **How much more?** The extra electricity and carbon for each extra point.
2. **Does it keep climbing?** Does each step cost more than the one before?
3. **When does the carbon land?** Does it pile into the grid's six dirtiest hours, or is it spread across the day?

The next two slides answer the first two, and I'll come back to the third on slide 10.

*Hand-off:* "Reina has the first answer."

## Slide 10: Carbon: the grid matters more than the hour (1:15, ends at 9:50)¹

Two findings.

**First, the grid.** The very same electricity emits about **10% more** CO₂ in the Mid-Atlantic than in Texas, because PJM's power is about 10% dirtier on average. So where a provider runs its service matters.

**Second, the timing,** our third question. A natural worry is that the extra servers pile up in the grid's dirtiest hours. They don't. The extra servers run when people are using the chatbot, and that isn't when the grid is dirtiest.

Here's the test, on the right. Take the grid's six dirtiest hours, a quarter of the day. If the extra electricity were spread perfectly evenly, those hours would still get a bit more than a quarter of its carbon, because they're dirtier: about 28% in Texas and 26% on PJM. Here's what we actually see:
- **In Texas, 27 to 29%:** the same as an even spread.
- **On PJM, 19 to 23%:** less, because chat traffic is lighter in PJM's dirtiest hours.

So the grid you choose shapes the carbon bill more than the time of day does.

*Hand-off:* "David will tell you what it means, and where it stops."

## Slide 12: What we learned, the project line (about 10 seconds)¹

We fixed our question, our measures and our rules before seeing any results, so a surprise could not quietly change the method.

---

¹ Speaker: Steven.

## Your questions (from the team script)

| Question | Short answer |
| --- | --- |
| **Is five cars a lot?** | It's what the 99% target alone adds for a simulated fleet of about 46 servers: about 60 kg of CO₂ a day, like five cars driven for a year (US EPA average car). We don't scale it up to a real provider. It assumes every day is like our test days. |
| **Why average, not marginal, emissions?** | Marginal emissions were outside our scope. They can differ from the average, for example in clean hours, so we list it as a limit rather than guess. |
| **What about the bursty chatbot on slide 10?** (likely, because the numbers on the right are the steady Azure chatbot) | On the bursty one, the extra carbon is also close to an even spread. Its first step leans a bit into PJM's dirty evening hours, at most about a third. At higher steps it's exactly an even spread. It never piles up. |

## Notes on the slides (not to read aloud)

- **Slide 10's two numbers (27–29%, 19–23%) are the steady Azure chatbot only.** The sentence "stays close to, or below, an even spread" is not true for BurstGPT's first step on PJM, which reaches 34% against 26%. Either add "steady chatbot" to the two tiles, or be ready with the answer above.
- **The team script's slide 11 limit,** "average emissions probably understate the carbon of extra demand in clean hours", is a claim we didn't test. It's fine as a "probably". Don't say our numbers are conservative overall.
