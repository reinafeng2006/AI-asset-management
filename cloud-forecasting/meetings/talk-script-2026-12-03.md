> **What this file is for:** the spoken script for rehearsing the 12-minute talk on Thu 3 Dec 2026, slide by slide, with who speaks, a time budget and the hand-off lines. New (3 Dec, second draft): rewritten in plain words for a sustainability audience, keeping only the numbers that carry the story (about six); the rest stay on the slides and in the speaker notes. Running order follows D109 and D110 (steady → bursty → carbon). It is a draft by Reina's AI; each speaker should put it into their own words. **Precision pass (3 Dec, about 03:30 CST):** every claim was checked against the protocol (v0.6), the first-look record, the results file and the chart scripts; wording that overstated or blurred a fact was narrowed (list at the end).

# Talk script: "The carbon price of reliability"

**Total: 12:00.** The script is about 1,230 spoken words, roughly 9 minutes at a calm pace; the rest is for pauses, pointing at charts and changing speakers. Speakers follow each slide's footer (reassigned 3 Dec: slide 5 Reina, slide 11 David): Reina slides 1–3, 5, 8; David 4, 9, 11; Steven 6, 7, 10 (slide 7 moved to Steven to even out speaking time); all three on 12. The clock column is where you should be when the slide **ends**.

**The numbers we say out loud** (everything else is on the slides): idle electricity roughly **doubles** from 90% to 99%; above 95% each point costs **2–3 times** more; 90% → 99% adds about **60 to 66 kg of CO₂ a day**; kept up for a year, that is about the yearly CO₂ of **five cars**; past 99% it gets **steeper still**; the same electricity emits about **10% more** on one grid than the other.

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
| 12 What we learned | Reina → David → Steven | 1:00 | 12:00 |

---

## 1. Title (Reina, 0:30)

When you ask a chatbot a question, the answer starts almost at once. That only works because servers are already switched on and waiting. A waiting server still draws power: a large AI server uses nearly two kilowatts even when it has nothing to do. We are team The Chili, I'm Reina, with David and Steven, and we asked what that waiting costs the climate.

## 2. Instant answers need servers standing by (Reina, 1:00)

This chart is a two-hour close-up of one day of a real chatbot's traffic. The black line is how many servers the demand needs, minute by minute. The two step lines are how many servers are switched on in our simulation. The dots are minutes when there were not enough servers, so some requests would have to wait or be turned away.

The red line aims to have enough servers in 99% of the minutes; the teal line, in 90% of the minutes. That percentage is what we call reliability.

Notice the gap between the lines. Demand is the same; only the number of servers switched on changes. Over that day, aiming for 99% instead of 90% roughly **doubles** the electricity used by servers sitting idle.

Behind this chart is a decision every provider makes: how many servers to keep switched on before the demand arrives. They can't know demand exactly, so they forecast it and add a safety margin. How big that margin is depends on the reliability they aim for: the share of minutes with enough servers. So our question is: **each time a provider raises that target by one percentage point, how much more electricity and carbon does it cost?**

## 3. Where our question fits (Reina, 0:45)

Different services need different reliability. A batch job that runs overnight can wait, so it can live with a few minutes short. A customer-facing chatbot cannot, and a mission-critical service even less.

Providers already sell exactly this, in tiers. Flex is for work that can wait: it is cheaper, slower, and may be turned away. Standard is best effort. Priority is for user-facing apps where speed matters. Provisioned holds capacity just for one customer. A stronger tier means capacity held ready in more of the minutes, which is what we call reliability. Every tier has a price in dollars. None of them tells the customer its carbon.

That is the label we add: the electricity and carbon behind each level of reliability. Earlier studies looked at carbon at one fixed service target. We put a price on each extra step up.

*Hand-off:* "To do that, we needed real chatbot traffic. David."

## 4. Two real chatbots, side by side (David, 0:50)

We used public records of real chatbot traffic from two services, because demand comes in two shapes.

Microsoft Azure's chat service is large and steady. Its public record covers one week, which leaves only two usable test days, so there we measure up to 99%.

BurstGPT is smaller and bursty: quiet, then sudden spikes. Its record covers four months, which gives us four usable test days, enough to go past 99%. Because it is small, we scaled it up to the same average demand. Scaling keeps a small service's spikes, which a large service would smooth out, so its results are an upper bound.

*Hand-off:* "Reina will show how we turn that traffic into servers."

## 5. Forecasting workflow (Reina, 1:15)

Think of this as stocking a shop. Every five minutes we forecast the demand ten minutes ahead, add some safety stock, and switch on enough servers to cover it. Then we count two things: minutes when we fell short, and servers that sat idle.

The safety stock is what we call the margin. A bigger margin means fewer minutes short, but more servers sit idle. We tune the margin on an earlier day for each target, 90, 95, 99 and 99.9%, and then measure the reliability it actually reaches on separate test days.

For steady traffic, the margin is a fixed share on top of the forecast. For bursty traffic, the margin changes with the hour of the day, because the forecast errors follow a daily pattern rather than growing with the forecast. We fixed both rules before seeing any result.

We forecast with two methods, a standard machine-learning model and a large pre-trained model from Amazon, to check whether the result depends on the forecaster. On the steady chatbot, it barely does.

*Hand-off:* "That gives us electricity. Steven turns it into carbon."

## 6. Turning idle servers into carbon (Steven, 0:50)

The idea is simple. Idle servers times their standby power gives idle electricity. Idle electricity times how carbon-intensive the grid is in that hour gives carbon.

We used two US grids: Texas, and the Mid-Atlantic region called PJM, with a typical May 2024 day, hour by hour, from the US Energy Information Administration. We use average emissions per kilowatt-hour, not the marginal plant that switches on.

The grid only decides how dirty each kilowatt-hour is. It never changes how many servers are on.

## 7. What we measure (Steven, 0:40)

For each step up in reliability, we ask three questions.

How much more: the extra electricity and carbon for each extra point. Does it keep climbing: does each step cost more than the one before? And when does the carbon land: in the grid's dirtiest hours, or spread across the day?

The first two are the next two slides; I'll come back to the third on slide 10.

*Hand-off:* "Reina has the first answer."

## 8. Steady chatbot: the last few points cost the most (Reina, 1:30)

Start with the steady chatbot. As we raise reliability, idle electricity climbs, and it climbs faster near the top. Each point from 95 to 99% costs **two to three times** as much electricity as a point from 90 to 95%. The last few points are the expensive ones.

Both forecasters ended up with about the same idle electricity, so this is not a quirk of one model.

What does that mean in carbon? On our simulated fleet, going from 90% to 99% adds about **60 to 66 kilograms of CO₂ a day**, depending on the grid. Kept up for a year, that is about what **five cars** emit in a year.

The chart shows the same electricity on our two grids: the bars differ only because the grids differ, which Steven will come back to.

*Hand-off:* "That stops at 99%. What happens beyond it? David."

## 9. Bursty chatbot: past 99%, even steeper (David, 1:15)

With bursty traffic we can go further, to 99.9%. The same pattern appears, and it gets **steeper**: each step costs more per point than the one before, and the step from 99 to 99.9% costs the most per point.

The amounts are much larger than on the steady chatbot, for two reasons: bursty demand needs far more safety margin, and our scaling makes this an upper bound. So read this slide for its shape, not its size.

Again, both forecasters land in about the same place. Between 99.9% and 100%, the two settings reach almost the same reliability on the test days, so we cannot separate them and leave 100% open.

*Hand-off:* "So where does this carbon end up? Steven."

## 10. Carbon: the grid matters more than the hour (Steven, 1:15)

Two findings.

First, the grid. The very same electricity emits about **10% more** CO₂ on the Mid-Atlantic grid than in Texas. Where a provider runs its service matters.

Second, the timing. A natural worry is that the extra carbon piles up in the grid's dirtiest hours. In our data it does not.

The two numbers on the right test this. If the extra electricity were spread evenly over the day, a certain share of its carbon would fall in the grid's six dirtiest hours. In Texas we see about that share; in the Mid-Atlantic, less. Our reading is that the extra servers follow when people use the chatbot, which does not line up with the dirtiest hours.

So in our results, which grid you run on changes the carbon more than which hours the extra servers run.

## 11. What it means, and where it stops (David, 1:10)

For a provider, four things. The last points of reliability are the most expensive in electricity and carbon, so a 99% target should be a deliberate choice, with its carbon shown next to its price. Switching to a different forecaster did not change the bill. The grid matters more than the hour. And the best margin rule depends on the kind of service: in a side test after our main results, the rule that suits the steady chatbot cost five to eight and a half times more on the bursty one at 99%. So a provider should set its margin rule for each kind of traffic, not copy one rule across services.

Our limits. The steady chatbot gave us only two test days, so we cannot speak about 99.9% there. We tested only days that look like the day before. We leave out cooling and start-up energy. And this is a simulated fleet of about 55 to 60 servers, not a real datacenter.

Next steps. Real traffic also has unusual days, such as a holiday or a product launch. First, we would test every day, not only the similar ones, and see whether the price of reliability changes. Second, more days of the steady chatbot, so we can measure 99.9% there too.

## 12. What we learned (Reina → David → Steven, 1:00)

**Reina: research the market before choosing the question.** We started by comparing forecasters to save energy. Only after reading what providers actually sell, and what earlier studies had done, did we find the better question: what reliability costs. When you don't know a market's supply and demand, background research decides the question.

**David: let the data decide what you can claim.** Public traffic records are short. Azure's week gave us two usable test days, so we stop at 99%, and we needed a second dataset to go higher. Check what your data can answer before you promise an answer.

**Steven: many parameters come from too little market study.** Before the check-in our study had a long list of parameters: server sizes, start-up times, extra companies and more. We had not studied the market enough to know which factors matter to providers, so we tested them all. Once we changed the topic, the question itself told us what to measure: the reliability target, the grid and the hour.

**Reina:** Thank you. We're happy to take questions.

---

## Likely questions (30 seconds each; exact numbers are in the speaker notes)

| Question | Who | Short answer |
|---|---|---|
| Hasn't someone done this already? | Reina | Close work studies carbon at one fixed service target, by routing requests or sizing servers. None puts a price on each reliability level on real traffic. |
| Why two margin rules? | David | We chose them before seeing results: the steady data is too short to learn an hourly pattern, the bursty data is long enough. Using the steady rule on bursty traffic costs five to eight and a half times more electricity at 99%. |
| Is five cars a lot? | Steven | For a simulated fleet of about 55 to 60 servers, it is what the 99% target alone adds. We do not scale it up to a real provider. It uses US EPA averages and assumes every day is like our test days. |
| What would change on unusual days? | David | We don't know yet; that is our first next step. Our guess, untested: forecasts miss by more on unusual days, so the same target needs a bigger margin and each point costs more. |
| Why average, not marginal, emissions? | Steven | Marginal emissions were outside our scope. Average emissions probably understate the carbon of extra demand in clean hours, so our carbon figures may be on the low side. |
| What happens to requests in a short minute? | Reina | In practice they wait or are rejected: OpenAI's flex tier, for example, can return "resource unavailable", and Azure's reserved capacity can pass overflow to the standard tier. We count those minutes but do not model what happens to the requests. |
| Who actually makes this decision? | Reina | The provider's capacity planning. A customer influences it only indirectly, by paying for a higher tier. |
| Does a better forecaster help? | Reina | Not here: both forecasters end up with about the same idle electricity, so the target, not the forecaster, sets the bill. |
| What about the forecasters' own energy? | Reina | Forecasting a whole day uses about a million times less electricity than the step from 95 to 99%, and it is the same at every level, so we leave it out. |
| Why are the bursty numbers so much bigger? | David | Bursty demand needs a much larger safety margin, and scaling a small service up keeps its spikes, so those numbers are an upper bound. |

## Rehearsal notes

- Time one full run and write the clock at the end of slides 5, 8 and 10 here; targets 4:20, 7:20 and 9:50.
- Keep the hand-off lines even if you reword the rest; they prevent dead air.
- Words to avoid on stage: "SLO", "quantile", "LightGBM", "interpolated", "like days". Say "service target", "forecasting model", "test days".

## Precision pass (3 Dec): what changed and why

- **Slide 1:** "nearly two kilowatts, around the clock" → "nearly two kilowatts even when idle": 1.86 kW is the idle draw of an 8-GPU server (Latif et al. 2024); it applies only while the server is on.
- **Slide 12 (Reina, 3 Dec): three new lessons.** Replaced the old three (minutes in a day; rules fixed before results; independent checks) with: research the market before choosing the question (Reina's point; the focus changed on 25 Nov, D90, after the 19 Nov check-in and the 20 Nov meeting with Rajini); let the data decide what you can claim (Azure: 2 usable test days, protocol v0.6); many parameters, little market study (replaces "check outside numbers" at Reina's request; corrected by Reina 3 Dec: the parameters shifted because the topic changed, and the earlier long list came from too little market study, not from adding checks for fairness; the AI's first wording had the cause wrong). Slide 11's average-vs-marginal sentence was deleted at Reina's request; the topic stays in the likely questions.
- **Slides 2 and 3 (Reina, 3 Dec): one meaning of "reliability".** Reliability is only our measure (share of minutes with enough servers); the tiers are "service levels". Slide 3 now says each tier is a promise about busy times and that a stronger promise needs higher reliability (our reading). What the tiers do when busy was re-read on the providers' pages on 3 Dec: OpenAI Flex can return "429 Resource Unavailable"; Azure Standard is "best-effort" with latency that can vary; Azure Provisioned "holds a fixed amount of processing capacity exclusively" and can spill 429s over to Standard; Fast mode gives "more consistent latency". No page says priority requests are served ahead of others, so the script does not say it. Slide 2 now says requests "would have to wait or be turned away", because the simulator only counts short minutes.
- **Slide 2 (added at Reina's request):** the question now names the provider's decision (how many servers to keep on, set by a reliability target through the margin); a matching likely question, "Who actually makes this decision?", was added.
- **Slide 2:** the chart is a two-hour close-up of 15 May (`checks/deck_charts_3dec/s2.py`), not "one evening"; the black line is demand in servers needed, not people; reliability is a share of minutes.
- **Slide 4:** Azure has one week but only two usable test days; BurstGPT has four months but four usable test days (protocol v0.6 §4). Scaling is to the same average demand.
- **Slide 5:** forecasts are made every 5 minutes for 10 minutes ahead; margins are tuned on an earlier day and reliability is measured on separate test days (they are not "just met"); the BurstGPT margin follows the daily pattern of forecast errors (D96); the forecaster check is shown on the steady chatbot.
- **Slide 6:** carbon uses a typical May 2024 day per grid (EIA-930), not each actual hour.
- **Slide 8:** the 2–3× compares 95→99% with 90→95% per point (first look: 11–15 vs 31–32 kWh per point); "five cars" is a yearly total of a daily amount, so it now says "kept up for a year"; 60–66 kg covers both grids.
- **Slide 9:** 99.9→100% is "not separable" (ties), not "too few days".
- **Slide 10:** "they run when people use the chatbot" is our reading of the shares, now said as a reading.
- **Slide 11 and Q&A:** "about 46 servers" did not match the results file, where 54–59 servers are on on average (`results/f1_shaped/levels_azure_chat_c0.1.csv`, `mean_servers_on`); now "about 55 to 60". **The slide 8 tile in the deck still says "about 46 servers"; it needs the same fix.**
- **Slide 12:** 99.9% of 1,440 minutes allows 1 short minute (protocol §5), not "less than two"; the thousand-fold error was in a slide formula, not the code (AI-89).
- **Slide 11 (Reina, 3 Dec): implication and next steps added.** A fourth implication: the best margin rule depends on the kind of service (D106 exploration: on BurstGPT, Azure chat's share-of-forecast rule cost 5.1–8.5× more at 99% than the hour-of-day rule; shown as a side test, not a main result). A new limit: only days that resemble the previous day were tested (protocol v0.6). A Next steps block: test all days and see whether the price of reliability changes; longer data for 99.9%; a carbon-aware margin (protocol future work). Slide 11 now runs about 190 words, roughly 80 s against its 70 s budget.
- **Slide 3 (Reina, 3 Dec): leads with the link between service and reliability.** Headline now "Different services need different reliability. Providers sell it in tiers with a dollar price, but no carbon." Each card now says what kind of work its tier is for, in the providers' own terms (re-read 3 Dec): Flex for delay-tolerant work ("workloads that can tolerate delays"); Standard for general and bursty traffic ("low-to-medium volume workloads with high burstiness"); Priority / Fast mode "for user-facing applications with regular traffic where latency matters"; Provisioned for "mission-critical, high-scale production workloads". The batch-job and chatbot examples in the script are our illustration. The mapping from tier to a reliability level is our reading: no provider states a share of minutes. OpenAI says Flex is being wound down and will not be added to future models.
- **Slide 6 (Reina, 3 Dec):** "and we come back to that as a limit" removed (the limit was cut from slide 11); the average-vs-marginal question stays in the likely questions.
- **Slide 11 next steps matched to the slide (3 Dec):** Reina trimmed the slide to "Test all days" and "Add more days to measure 99.9% on Azure"; the spoken carbon-aware-margin step was dropped to match.
- **Speaker notes (3 Dec, Reina's request):** each slide's notes now start with its spoken script ("SAY"), followed by the existing "Only if asked" details; slide 13 (Thank you) carries the closing line and the likely questions. Slide 4's older script-style notes were replaced by this script. The average-vs-marginal answer no longer says "we report it as a limit", since that limit left slide 11. Backup references now say slide 14 (a Thank-you slide was added as 13).
