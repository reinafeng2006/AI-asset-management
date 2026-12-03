> **What this file is for:** the spoken script for rehearsing the 12-minute talk on Thu 3 Dec 2026, slide by slide, with who speaks, a time budget and the hand-off lines. New: it fixes the running order after D109 and D110 (steady → bursty → carbon) and keeps every number to the ones on the saved slides. It is a draft by Reina's AI; each speaker should put it into their own words.

# Talk script: "The carbon price of reliability"

**Total: 12:00** at about 140 words a minute. Speakers follow each slide's footer: Reina 6 slides, David 4, Steven 2, plus slide 12 shared. The clock column is where you should be when the slide **ends**; if you are more than 20 seconds behind at slide 8, cut the *[optional]* sentences.

| Slide | Speaker | Budget | Clock at end |
|---|---|---|---|
| 1 Title | Reina | 0:30 | 0:30 |
| 2 Instant answers | Reina | 1:00 | 1:30 |
| 3 Where our question fits | Reina | 0:45 | 2:15 |
| 4 Two chatbots | David | 1:00 | 3:15 |
| 5 Forecasting workflow | David | 1:15 | 4:30 |
| 6 Idle servers into carbon | Steven | 0:50 | 5:20 |
| 7 What we measure | Reina | 0:40 | 6:00 |
| 8 Steady chatbot | Reina | 1:30 | 7:30 |
| 9 Bursty chatbot | David | 1:15 | 8:45 |
| 10 Carbon | Steven | 1:15 | 10:00 |
| 11 What it means, limits | David | 1:00 | 11:00 |
| 12 What we learned | all three | 1:00 | 12:00 |

---

## 1. Title (Reina, 0:30)

When you ask a chatbot a question, the answer starts almost instantly. That only works because servers are already switched on and waiting for you. And a waiting server is not free: one idle 8-GPU H100 server still draws about 1.86 kilowatts. We are team The Chili, I'm Reina, with David and Steven, and we measured what that waiting costs in electricity and carbon.

## 2. Instant answers need servers standing by (Reina, 1:00)

Here is one evening on a real chatbot. The black line is demand, minute by minute. The two step lines are how many servers are on. Red aims for 99% reliability, teal for 90%. Every dot is a minute with too few servers.

By reliability we mean the share of the day's minutes with enough servers on. Over this whole day, the 90% setting was short 144 minutes; the 99% setting only 8.

But look at the gap between the lines. Going from 90% to 99% took about twice the idle electricity: 423 kilowatt-hours a day instead of 222.

So our question is simple, and it is a decision a provider makes every day: **what does each extra point of reliability cost in idle electricity and carbon?**

## 3. Where our question fits (Reina, 0:45)

Providers already sell service levels in tiers. OpenAI has Flex, which is cheaper but can run out of capacity, Standard, and a priority tier now called Fast mode. Microsoft Azure adds provisioned throughput: capacity reserved just for you. Every tier has a dollar price. None of these tier pages says anything about energy or carbon.

That is the tag we add: the electricity and carbon of each reliability level. Earlier work studied carbon at one fixed speed target. We put a price on each extra level of reliability.

*Hand-off:* "To price reliability, we needed real traffic. David."

## 4. Two real chatbots, side by side (David, 1:00)

We used two public traces of real chatbot traffic, because reliability behaves differently on steady and bursty demand.

The first is Microsoft's Azure chat trace from May 2024: a large, steady chatbot. It covers one week, which is enough to measure 90, 95 and 99%.

The second is BurstGPT: a smaller, bursty chatbot, with four months of data. That is long enough to reach 99.9 and even 100%. It is much smaller, so we scaled it up to the same fleet. Its bursts stay big, so its costs are an upper bound.

## 5. Forecasting workflow (David, 1:15)

Every five minutes we do the same four steps. We predict demand. We add a safety margin. We switch that many servers on. Then we count two things: minutes short, and idle server-hours.

We use two forecasters. LightGBM is our main one; it learns from our own training days. Chronos-2, from Amazon, is a pre-trained cross-check that we use as is.

There are two margin rules. On steady traffic, the margin is a share of the forecast. On bursty traffic, we add a margin for each hour of the day, because bursts do not grow with the forecast. Either way, we tune the margin on training days until each target is hit.

On the right is what a margin buys. On one Azure day, a 7% margin left 144 minutes short and used 222 kilowatt-hours. A 16% margin left only 8 minutes short, but used 423.

*Hand-off:* "That is electricity. To get carbon, Steven."

## 6. Turning idle servers into carbon (Steven, 0:50)

Idle electricity is spare server-hours times 1.86 kilowatts. Carbon is that electricity times how dirty the grid is in that hour.

We used two US grids. ERCOT in Texas and PJM in the Mid-Atlantic, hourly, for May 2024, from the US Energy Information Administration, and we cross-checked PJM with Electricity Maps. This is average, not marginal, intensity.

One thing to keep in mind: the grid only weights the electricity. It never changes how many servers are on.

## 7. What we measure (Reina, 0:40)

For each step up the reliability ladder, from 90 to 95 to 99 to 99.9%, we ask three questions.

How much more: the extra kilowatt-hours and kilograms of CO₂ per point of reliability. Does it keep climbing: does each step cost more than the one before. And when does the CO₂ land: how much of the extra falls in the grid's six dirtiest hours.

The first two are slides 8 and 9; the third is slide 10.

## 8. Steady chatbot: the last few points cost the most (Reina, 1:30)

Start with the steady chatbot. Idle electricity goes from 215 to 281 to 407 kilowatt-hours a day, at 90, 95 and 99%.

Look at the steps. Going from 90 to 95 adds 66 kilowatt-hours for five points, about 13 per point. Going from 95 to 99 adds 126 for only four points, about 31 per point. So above 95%, each point costs two to three times more. And both forecasters needed about the same margin.

The chart shows the carbon on both grids. What does that mean in everyday terms? Going from 90 to 99% adds 60 to 66 kilograms of CO₂ a day. That is like driving another 150 to 170 miles every day, or about five more cars on the road all year, for a fleet of only about 46 servers.

*[optional]* Those car figures use the US EPA's averages, and assume every day looks like our test days.

*Hand-off:* "That is up to 99%. What happens past it? David."

## 9. Bursty chatbot: past 99%, even steeper (David, 1:15)

On the bursty chatbot we can go past 99%. Same pattern, steeper: each point costs about 180 to 280 kilowatt-hours from 90 to 95, 480 to 600 from 95 to 99, and 1,600 to 4,500 from 99 to 99.9.

These numbers are about ten times slide 8's, for three reasons: bursty traffic needs a much bigger margin; it uses the hourly margin rule; and because we scaled it up, it is an upper bound.

Both forecasters land in the same place. And from 99.9 to 100%, four test days are too few to tell, so we call that inconclusive.

*[optional]* We also tried the steady chatbot's margin rule here. It costs 5 to 8.5 times more at 99%; that is on our backup slide.

*Hand-off:* "So where does all this carbon end up? Steven."

## 10. Carbon: the grid matters more than the hour (Steven, 1:15)

First, the grid. The same kilowatt-hours produce about 10% more CO₂ on PJM than on ERCOT on weekdays. If the same service ran on PJM instead of ERCOT, its carbon would be about 10% higher.

Second, the hour. You might worry that the extra servers pile up in the grid's dirtiest hours. They don't: they run when users are busy, not when the grid is dirtiest.

On the right: if the extra electricity were spread evenly over the day, ERCOT's six dirtiest hours would carry 27.8% of the extra CO₂. We measured 27 to 29%, about the same. On PJM, an even spread gives 26.3%; we measured 19 to 23%, less.

So the grid sets the size of the carbon bill much more than the timing does. Again, these are average, not marginal, grid intensities.

## 11. What it means, and where it stops (David, 1:00)

For a provider, three things. The last points of reliability cost the most electricity and carbon, so a 99% target should be a deliberate choice, with its carbon shown, like the dollar price. Both forecasters need about the same margin, so a better forecaster alone did not change the bill here. And the grid changes the carbon by about 10%, while the extra carbon simply follows the users.

The limits. Azure gave us only two test days, so 99.9 and 100% are not measurable there. We use average, not marginal, carbon. We leave out cooling overhead and start-up energy. And this is a simulated fleet, not a real datacenter.

## 12. What we learned (Reina → Steven → David, 1:00)

**Reina (technical):** A day has 1,440 minutes, and 99.9% allows only 1.44 short minutes. So one test day cannot tell 99.9% from 100%: you need more days to claim higher levels.

**Steven:** We fixed the question, the metrics and the rules before seeing any results, so a surprise could not quietly change the method.

**David:** Every result was checked by someone who did not make it, and one check caught a carbon formula written a thousand times too big. And anything we tried after seeing results, like the other margin rule, stays labelled as exploration, apart from the main result.

**Reina:** Thank you. We're happy to take questions.

---

## Likely questions (30 seconds each)

| Question | Who | Short answer |
|---|---|---|
| Why two margin rules? | David | Fixed before results (D96): Azure has too few days to learn an hourly pattern; BurstGPT has enough. The other rule on BurstGPT costs 5–8.5× more at 99% (backup slide 13). |
| Why are slide 9's numbers so much bigger? | David | Burstier traffic, a different rule, and BurstGPT scaled about 2,000× to the same mean demand, so an upper bound. |
| Is five cars a lot? | Steven | For a simulated fleet of about 46 servers, it is what the 99% target alone adds. A real provider runs many more servers, but we do not scale our totals up to one. EPA averages, CO₂e, assuming every day is like our test days. |
| Why average, not marginal, carbon? | Steven | Marginal intensity was set out of scope in our protocol (V13). Average intensity probably understates the carbon of extra load in clean hours, so we report it as a limit. |
| Does a better forecaster help? | Reina | Not here: LightGBM and Chronos-2 need about the same margin, so the bill is set by the target, not the forecaster. |
| Hasn't someone done this already? | Reina | Close work exists: Topcu et al. 2026 route requests over a fixed fleet at fixed latency targets; FREESH (2025) sizes GPU pools from a forecast, but at one fixed target. None prices each reliability level from 90% to 100% on real multi-day traces. |
| What about the forecasters' own energy? | Reina | About a million times less than one step of reliability, so we leave it out. |

## Rehearsal notes

- Run it once with a timer and write the actual clock at the end of slides 5, 8 and 10 here; the targets are 4:30, 7:30 and 10:00.
- The hand-off lines are there to avoid dead air between speakers; keep them even if you reword the rest.
- If short of time, cut the *[optional]* lines on slides 8 and 9 first, then the second paragraph of slide 3.
