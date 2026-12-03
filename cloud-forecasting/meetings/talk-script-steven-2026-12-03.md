> **What this file is for:** Steven's own speaking script for the 3 Dec final talk.
> - **Covers:** slides 6, 7 and 10 of the 13-page Canva deck, plus his lesson on slide 12.
> - **Checked against:** the deck as read at about 09:40 CST on 3 Dec, and the team script after its precision pass (`talk-script-2026-12-03.md`, up to b2d92ef). Changes it picks up: carbon uses a typical May 2024 day; the fleet is about 55–60 servers; 60–66 kg a day; slide 10's link to users is "our reading"; slide 11 no longer covers average vs marginal; slide 12 has the new lessons.
> - **Numbers:** only checked numbers, in plain words.
>
> Written by Steven's AI. Steven may change the wording.

# Talk script: Steven

## Slide 6: Turning idle servers into carbon (0:50, ends at 5:10)¹

**First, electricity.** A server that's switched on but idle still draws about 1.86 kilowatts. So idle server-hours × 1.86 gives idle electricity.

**Second, carbon.** We multiply that by how dirty the grid is in that same hour. By *dirty* I mean how much CO₂ comes with each kilowatt-hour: more gas and coal in the mix means dirtier. We used two US grids:
- **ERCOT, on the left,** runs most of Texas: lots of wind and solar, so it's cleanest at midday and dirtiest in the evening.
- **PJM, on the right,** runs 13 states from New Jersey to Illinois: dirtier on average, and flatter.

Each curve is a typical May 2024 day from US government data, using average emissions, not the extra plant that switches on.

Remember: the grid only decides how dirty each kilowatt-hour is. It never changes how many servers are on.

## Slide 7: What we measure (0:40, ends at 5:50)¹

For each step up in reliability, from 90 to 95, 95 to 99 and 99 to 99.9 percent, we ask three questions:
1. **How much more?** The extra electricity and carbon for each extra point.
2. **Does it keep climbing?** Does each step cost more than the one before?
3. **When does the carbon land?** Does it pile into the grid's six dirtiest hours, or is it spread across the day?

The next two slides answer the first two, and I'll come back to the third on slide 10.

*Hand-off:* "Reina has the first answer."

## Slide 10: Carbon: the grid matters more than the hour (1:15, ends at 9:50)¹

Two findings.

**First, the grid.** On weekdays, the very same electricity emits about **10% more** CO₂ in the Mid-Atlantic than in Texas, because PJM's power is about 10% dirtier on average.

**Second, the timing,** our third question. A natural worry is that the extra carbon piles up in the grid's dirtiest hours. In our data, it doesn't.

Here's the test, on the right. The dirtiest hours are the six hours of a typical day when each kilowatt-hour carries the most CO₂, mostly the evening: a quarter of the day. If the extra electricity were spread perfectly evenly, those hours would still get a bit more than a quarter of its carbon, because they're dirtier: about 28% in Texas and 26% on PJM. For the steady chatbot, here's what we see:
- **In Texas, 27 to 29%:** the same as an even spread.
- **On PJM, 19 to 23%:** less than an even spread.

Our reading: the extra servers follow the users, not the dirty hours.

So in our results, which grid you run on changes the carbon more than which hours the extra servers run.

*Hand-off:* "David will tell you what it means, and where it stops."

## Slide 12: What we learned, Steven's lesson (about 20 seconds; Reina, then David, then you)¹

**Many parameters come from too little market study.** Before the check-in, we had a long list of parameters: server sizes, start-up times, extra companies. We didn't know which factors matter to providers, so we tested them all. Once we had a clear question, it told us what to measure: the reliability target, the grid and the hour.

*(Reina closes: "Thank you. We're happy to take questions.")*

---

¹ Speaker: Steven.

## Your questions (as in the team script)

| Question | Short answer |
| --- | --- |
| **Is five cars a lot?** | On our simulated fleet of about 55 to 60 servers, going from 90% to 99% adds about 60 to 66 kg of CO₂ a day, depending on the grid. Kept up for a year, that's about what five cars emit (US EPA averages). We don't scale it up to a real provider, and it assumes every day is like our test days. |
| **Why average, not marginal, emissions?** | Marginal emissions were outside our scope. Average emissions probably understate the carbon of extra demand in clean hours, so we report it as a limit. |
| **What about the bursty chatbot on slide 10?** (likely, because the numbers on the right are the steady chatbot only) | It's also close to an even spread. Its first step leans a bit into PJM's dirty evening hours, at most about a third. At the higher steps it's exactly an even spread. It never piles up. |

## Notes (not to read aloud)

- **Slide 10's tiles (27–29%, 19–23%) are the steady Azure chatbot only.** The script now says "for the steady chatbot" aloud. On the slide, the sentence "stays close to, or below, an even spread" is not true for BurstGPT's first step on PJM, which reaches 34% against 26%. Ask Reina to add "steady chatbot" to the tiles if there's time.
- **Slide 11 no longer mentions average vs marginal emissions** (Reina's change). Slide 6 is now the only place it is said aloud, so it stays in your slide 6 lines.
- **Don't say our numbers are "conservative" overall.** Only say "probably" for clean hours, as in the answer above.
- **Slide 8's tile still says "about 46 servers"** (Reina's slide). The correct figure is 55–60. Use 55–60 if asked.
