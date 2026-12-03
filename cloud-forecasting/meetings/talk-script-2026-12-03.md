> **What this file is for:** the spoken script for rehearsing the 12-minute talk on Thu 3 Dec 2026, slide by slide, with who speaks, a time budget and the hand-off lines. New (3 Dec, second draft): rewritten in plain words for a sustainability audience, keeping only the numbers that carry the story (about six); the rest stay on the slides and in the speaker notes. Running order follows D109 and D110 (steady → bursty → carbon). It is a draft by Reina's AI; each speaker should put it into their own words.

# Talk script: "The carbon price of reliability"

**Total: 12:00.** The script is about 1,230 spoken words, roughly 9 minutes at a calm pace; the rest is for pauses, pointing at charts and changing speakers. Speakers follow each slide's footer (reassigned 3 Dec: slide 5 Reina, slide 11 David): Reina slides 1–3, 5, 8; David 4, 9, 11; Steven 6, 7, 10 (slide 7 moved to Steven to even out speaking time); all three on 12. The clock column is where you should be when the slide **ends**.

**The numbers we say out loud** (everything else is on the slides): idle electricity roughly **doubles** from 90% to 99%; above 95% each point costs **2–3 times** more; 90% → 99% adds about **60 kg of CO₂ a day**, like **five more cars** on the road; past 99% it gets **steeper still**; the same electricity emits about **10% more** on one grid than the other.

| Slide | Speaker | Budget | Clock at end |
|---|---|---|---|
| 1 Title | Reina | 0:30 | 0:30 |
| 2 Instant answers | Reina | 1:00 | 1:30 |
| 3 Where our question fits | Reina | 0:45 | 2:15 |
| 4 Two chatbots | David | 0:50 | 3:05 |
| 5 Forecasting workflow | Reina | 1:15 | 4:20 |
| 6 Idle servers into carbon | Steven | 0:50 | 5:10 |
| 7 What we measure | Steven | 0:40 | 5:50 |
| 8 Steady chatbot | Reina | 1:30 | 7:20 |
| 9 Bursty chatbot | David | 1:15 | 8:35 |
| 10 Carbon | Steven | 1:15 | 9:50 |
| 11 What it means, limits | David | 1:10 | 11:00 |
| 12 What we learned | all three | 1:00 | 12:00 |

---

## 1. Title (Reina, 0:30)

When you ask a chatbot a question, the answer starts almost at once. That only works because servers are already switched on and waiting. A waiting server still draws power: nearly two kilowatts each, around the clock. We are team The Chili, I'm Reina, with David and Steven, and we asked what that waiting costs the climate.

## 2. Instant answers need servers standing by (Reina, 1:00)

This chart is one evening on a real chatbot. The black line is how many people are asking questions, minute by minute. The two step lines are how many servers the provider keeps switched on. The dots are minutes when there were not enough, and someone waited.

The red line aims to have enough servers 99% of the time; the teal line, 90% of the time. That percentage is what we call reliability.

Notice the gap between the lines. Demand is the same; only the number of servers switched on changes. Aiming for 99% instead of 90% roughly **doubles** the electricity spent on servers sitting idle.

So our question is: **every time a provider raises reliability by one point, how much more electricity and carbon does it cost?**

## 3. Where our question fits (Reina, 0:45)

Providers already sell service levels in tiers: a cheap tier that can run out of capacity, a standard tier, a priority tier, and capacity reserved just for you. Every tier has a price in dollars. None of them tells the customer its carbon.

That is the label we add: the electricity and carbon behind each level of reliability. Earlier studies looked at carbon at one fixed service target. We put a price on each extra step up.

*Hand-off:* "To do that, we needed real chatbot traffic. David."

## 4. Two real chatbots, side by side (David, 0:50)

We used public records of real chatbot traffic from two services, because demand comes in two shapes.

Microsoft's Azure chatbot is large and steady. One week of it lets us measure up to 99%.

BurstGPT is smaller and bursty: quiet, then sudden spikes. Four months of it let us go past 99%. Because it is small, we scaled it up to the same size, which keeps the spikes large, so its results are an upper bound.

*Hand-off:* "Reina will show how we turn that traffic into servers."

## 5. Forecasting workflow (Reina, 1:15)

Think of this as stocking a shop. Every five minutes we forecast how many people will arrive, add some safety stock, and switch on that many servers. Then we count two things: minutes when we fell short, and servers that sat idle.

The safety stock is what we call the margin. A bigger margin means fewer people wait, but more servers sit idle all day. We tune the margin until each reliability target is just met: 90, 95, 99 and 99.9%.

For steady traffic, the margin is a fixed share on top of the forecast. For bursty traffic, the margin changes with the hour of the day, because spikes do not grow with the forecast.

We forecast with two methods, a standard machine-learning model and a large pre-trained model from Amazon, to check that the result does not depend on the forecaster. It does not.

*Hand-off:* "That gives us electricity. Steven turns it into carbon."

## 6. Turning idle servers into carbon (Steven, 0:50)

The idea is simple. Idle servers times their standby power gives idle electricity. Idle electricity times how carbon-intensive the grid is in that hour gives carbon.

We used two US grids: Texas, and the Mid-Atlantic region called PJM, hour by hour, from US government data. We use average emissions per kilowatt-hour, not the marginal plant that switches on, and we come back to that as a limit.

The grid only decides how dirty each kilowatt-hour is. It never changes how many servers are on.

## 7. What we measure (Steven, 0:40)

For each step up in reliability, we ask three questions.

How much more: the extra electricity and carbon for each extra point. Does it keep climbing: does each step cost more than the one before? And when does the carbon land: in the grid's dirtiest hours, or spread across the day?

The first two are the next two slides; I'll come back to the third on slide 10.

*Hand-off:* "Reina has the first answer."

## 8. Steady chatbot: the last few points cost the most (Reina, 1:30)

Start with the steady chatbot. As we raise reliability, idle electricity climbs, and it climbs faster near the top. Above 95%, each extra point costs **two to three times** as much as a point below 95%. The last few points are the expensive ones.

Both forecasters needed about the same safety margin, so this is not a quirk of one model.

What does that mean in carbon? Going from 90% to 99% on this small fleet adds about **60 kilograms of CO₂ a day**. That is like putting about **five more cars** on the road for a whole year.

The chart shows the same electricity on our two grids: the bars differ only because the grids differ, which Steven will come back to.

*Hand-off:* "That stops at 99%. What happens beyond it? David."

## 9. Bursty chatbot: past 99%, even steeper (David, 1:15)

With bursty traffic we can go further, to 99.9%. The same pattern appears, and it gets **steeper**: every step costs more per point than the one before, and the step from 99 to 99.9% is the most expensive of all.

The amounts are much larger than on the steady chatbot, for two reasons: bursty demand needs far more safety margin, and our scaling makes this an upper bound. So read this slide for its shape, not its size.

Again, both forecasters land in the same place. Beyond 99.9%, four days of data are too few to say anything, so we leave 100% open.

*Hand-off:* "So where does this carbon end up? Steven."

## 10. Carbon: the grid matters more than the hour (Steven, 1:15)

Two findings.

First, the grid. The very same electricity emits about **10% more** CO₂ on the Mid-Atlantic grid than in Texas. Where a provider runs its service matters.

Second, the timing. A natural worry is that the extra servers pile up in the grid's dirtiest hours. They don't. The extra servers run when people use the chatbot, and that is not when the grid is dirtiest.

The two numbers on the right test this. If the extra electricity were spread evenly over the day, a certain share of its carbon would fall in the six dirtiest hours. In Texas we see about that share; in the Mid-Atlantic, less.

So the choice of grid shapes the carbon bill more than the time of day does.

## 11. What it means, and where it stops (David, 1:10)

For a provider, three things. The last points of reliability are the most expensive in electricity and carbon, so a 99% target should be a deliberate choice, with its carbon shown next to its price. A better forecaster alone did not change the bill. And the grid matters more than the hour.

Our limits. The steady chatbot gave us only two test days, so we cannot speak about 99.9% there. We use average, not marginal, emissions, which probably understates the carbon of extra demand in clean hours. We leave out cooling and start-up energy. And this is a simulated fleet, not a real datacenter.

## 12. What we learned (Reina → Steven → David, 1:00)

**Reina (technical):** A day has 1,440 minutes, so 99.9% allows less than two short minutes. One day of data cannot tell 99.9% from 100%; higher claims need many more days.

**Steven:** We fixed our question, our measures and our rules before seeing any results, so a surprise could not quietly change the method.

**David:** Every result was checked by someone who did not produce it, and one check caught a carbon formula that was a thousand times too big. And anything we tried after seeing results is labelled as exploration, kept apart from the main finding.

**Reina:** Thank you. We're happy to take questions.

---

## Likely questions (30 seconds each; exact numbers are in the speaker notes)

| Question | Who | Short answer |
|---|---|---|
| Hasn't someone done this already? | Reina | Close work studies carbon at one fixed service target, by routing requests or sizing servers. None puts a price on each reliability level on real traffic. |
| Why two margin rules? | David | We chose them before seeing results: the steady data is too short to learn an hourly pattern, the bursty data is long enough. Using the steady rule on bursty traffic costs five to eight and a half times more. |
| Is five cars a lot? | Steven | For a simulated fleet of about 46 servers, it is what the 99% target alone adds. We do not scale it up to a real provider. It uses US EPA averages and assumes every day is like our test days. |
| Why average, not marginal, emissions? | Steven | Marginal emissions were outside our scope. Average emissions probably understate the carbon of extra demand in clean hours, so we report it as a limit. |
| Does a better forecaster help? | Reina | Not here: both forecasters need about the same margin, so the target, not the forecaster, sets the bill. |
| What about the forecasters' own energy? | Reina | About a million times smaller than one step of reliability, so we leave it out. |
| Why are the bursty numbers so much bigger? | David | Bursty demand needs a much larger safety margin, and scaling a small service up keeps its spikes, so those numbers are an upper bound. |

## Rehearsal notes

- Time one full run and write the clock at the end of slides 5, 8 and 10 here; targets 4:20, 7:20 and 9:50.
- Keep the hand-off lines even if you reword the rest; they prevent dead air.
- Words to avoid on stage: "SLO", "quantile", "LightGBM", "interpolated", "like days". Say "service target", "forecasting model", "test days".
