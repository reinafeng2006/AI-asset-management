> **What this file is for:** the screen-by-screen guide the team goes through together on screen, in two layers so that we understand the study, not just the slides: a main path of 14 screens (about 16 minutes plus a 5-minute check) and a "Go deeper" layer, with explanations of why each choice was made, worked examples with invented numbers, how we could be wrong, and how Phase B becomes an answer (screens 15 to 22, about 20 more minutes, for a second session or for reading). **New (17 Nov 2026, Reina's AI):** refined at Reina's request so the guide goes beyond the deck; project shorthand is translated on the screens and the translation table is in Appendix B. The invented numbers in the worked examples are for understanding only and are not data or results.

**Superseded in part (30 Nov 2026, protocol v0.6, D91):** the team now studies F1, the carbon cost of reliability. The three options, headroom and the winner rule in this guide describe the earlier plan and are kept as the record; see `protocol.md`, "Amendment v0.6".

# Alignment guide: THE CHILI 🌶️

**How to run it (host notes, not shown on the web page).** Project the page ("Present" mode, arrow keys to move). Read each screen's one-sentence version aloud, then ask the screen's check question to a different person each time. Press **A** to show the answer and **D** to open the "Go deeper" box when a question needs it. About 16 minutes for screens 1 to 13, then 5 minutes for screen 14. Screens 15 to 22 are the deeper layer: use them in a second session or as reading; each takes 2 to 3 minutes. If the meeting is short: go quickly over screens 4, 8, 10 and 13 (30 seconds each), and let each person do screen 14 alone afterwards. Anything that does not match a decision record is wrong here: the record wins, and the guide is corrected. Status date: 17 Nov 2026. This guide contains no result numbers; the numbers in screens 15 to 18 are invented.

## 1. Why this study
Time: 1.5 min

- AI chatbots run on GPU servers, and a server takes **minutes to start**.
- So providers cannot wait for users: they guess demand ahead of time and switch servers on early, with a **safety buffer** on top.
- A server that is on but not needed still draws power: an idle 8-GPU data-center server uses about **1.86 kW**.
- Too few servers means users wait. Too many wastes electricity.
- Our question: **how can we waste less electricity without making users wait?**

> In one sentence: servers take minutes to start, so providers guess demand ahead, and every spare server wastes power.

**Check:** Why can't a provider just switch servers on when users arrive?
**Answer:** Starting a server takes minutes, so users would wait; that is why servers are switched on in advance.

Deeper:

- **Why a forecast at all?** Starting a server means powering it up and loading a very large model into GPU memory, which is why it takes minutes. A system that only reacted to demand would always be late. (A "react when you see it" baseline is left out of our study and named as a limitation.)
- **How big is one idle server?** 1.86 kW around the clock is about 45 kWh per server per day (1.86 × 24). That is the electricity a spare server wastes if it stays on and unused.
- **Where the 1.86 kW comes from:** a published measurement of an idle 8-GPU server at the rack, so it counts the whole machine, not just the GPUs.
- **What we are not asking:** how to build a perfect forecaster. We ask how much a better forecast, a smarter target or sharing is worth, and when a better forecast costs more than it saves.

## 2. Three ways to waste less
Time: 1.5 min

- **A. A better forecast.** A bigger, smarter forecasting model (for us: Chronos-2, a large pretrained forecasting model).
- **B. A smarter target.** Instead of predicting the average demand, the same model predicts a level that is enough **99% of the time**. The buffer grows when demand is jumpy and shrinks when it is calm.
- **C. Sharing servers.** Chat and coding services use one pool instead of two, so their busy moments partly cancel out.
- Our questions: which one saves the most? Do they add up or overlap? When is a bigger forecaster worth its own electricity?

> In one sentence: better forecast, smarter target, or shared servers: which saves the most idle electricity?

**Check:** What does option B change, compared with just using the average forecast?
**Answer:** It aims for "enough demand covered 99% of the time", so the buffer adapts: larger when demand is unpredictable, smaller when it is calm.

Deeper:

- **Why these three?** They act at three different places in the same system: the forecaster (A), what the forecast aims at (B), and how the servers are organised (C). Because they are separate switches, we can test them alone and combined.
- **"Add up or overlap"** means: if A saves 10 and B saves 10, does using both save 20 (they add up), or about 12 (they overlap, because both remove the same waste)? We build a table of all combinations to see this.
- **A winner is not "use only that".** The winner rule tells us which single switch saves most, not that the others are useless.
- **Why chat and coding for sharing?** They have different busy hours, so a shared pool can need fewer servers than two separate fleets (screen 16).

## 3. The twist: the forecaster uses electricity too
Time: 1.5 min

- Training the forecaster (spread over a month of use) and running it also costs electricity.
- **Headroom = electricity saved on idle servers ÷ extra electricity the forecaster uses.**
- **Above 1:** the upgrade pays for itself. **Below 1:** it uses more than it saves.
- We read results in this order: **net electricity saved** (saved minus the forecaster's extra), then headroom, then wasted server-hours.

> In one sentence: a bigger forecaster is only worth it if it saves more electricity than it uses.

**Check:** A forecaster has a headroom of 0.5. What does that mean?
**Answer:** It uses twice as much extra electricity as it saves, so it is not worth it.

Deeper:

- **Break-even:** headroom of exactly 1 means the forecaster uses as much electricity as it saves. We also show where headroom crosses 1 as the fleet grows or as AI hardware gets more efficient.
- **"AI more efficient"** means we divide only the forecaster's own electricity by 2 or 10. If we also divided the idle servers' power, both sides would shrink together and headroom would not change, so that variant shows nothing.
- **Why net saving first?** It puts everything in one unit, electricity: saved minus used. Headroom shows the ratio. Wasted server-hours do not need the assumption that a spare server is switched off, so we report them third.
- **Why a ratio (division) and not only a difference (subtraction)?** We use both. The difference, net saving, says how much we save in total and decides the winner. The ratio, headroom, says how many times over the forecaster pays for itself, which is also how much more electricity it could use before it stops being worth it: that is exactly our second research question. A difference can hide a fragile winner: saving 60 kWh at a cost of 540 kWh looks slightly better than saving 57 at a cost of 3, but its headroom is only about 1.1, so a 10% error in the forecaster's electricity would wipe it out, while the other has a twenty-fold margin. A ratio also has no units and does not grow with fleet size, so it can be compared across 1 to 1,000 servers, and dividing the forecaster's electricity by 10 simply multiplies headroom by 10. Its weakness is a tiny denominator, which is why we read net saving first and use the ratio of totals.
- **A hint from our small trial:** a forecaster's electricity looked small next to an idle server's. If that holds, the real question is whether a forecaster saves server-hours at equal reliability.

## 4. The forecasters we compare
Time: 1 min

- **Copy-yesterday:** predict that today looks like yesterday. This is our simple baseline.
- **A simple rule of thumb:** copy-yesterday plus a safety buffer that depends on the hour of the day (a "no AI" comparison).
- **Two classic textbook recipes, ETS and ARIMA:** ETS is a weighted average of the past where recent days count more; ARIMA predicts the next value from the last few values and the last few mistakes. Added once written and checked.
- **Machine learning:** a gradient-boosted tree model and a small neural network.
- **Chronos-2:** a large pretrained forecasting model, our "bigger forecaster".
- The machine-learning models and Chronos-2 also come in a 99% version; the simple baselines and the classic recipes do not.

> In one sentence: a ladder from the simplest guess to a big pretrained model.

**Check:** Which model counts as "the bigger forecaster", and why was it named in advance?
**Answer:** Chronos-2. We named it before seeing any results so we cannot pick the best one afterwards.

Deeper:

- **Why a ladder?** Each rung adds one idea: no model (copy yesterday), the shape of the day (hour-of-day rule), trend and rhythm (the classic recipes ETS and ARIMA), patterns learned from recent demand (machine learning), knowledge from many other series (a pretrained model).
- **ETS and ARIMA in plain words.** Think of predicting tomorrow's traffic on a road. ETS says: take the recent days, give the newest the most weight, and carry on at that level and rhythm. ARIMA says: look at the last few readings and how far off your last few guesses were, and correct the next guess accordingly. Both are fixed mathematical recipes that have been used for decades; neither "learns patterns" the way a machine-learning model does. Industry uses them (ARIMA is named in Microsoft's SageServe).
- **How we use them:** with only one or two training days, they cannot learn a full day's rhythm, so we first take out the average shape of each hour of the day, apply the recipe to what is left, and put the shape back.
- **Why they are not in the run yet:** their code is not written. They join once Steven's code is written and checked by someone else; until then the full run goes ahead without them, and we report them as pending.
- **Settings are fixed in advance.** We do not tune them on the practice or exam days; tuning on those days would quietly leak the answer.
- **Why the learned models predict a change, not a level:** with only two training days for the first round, tomorrow's level can be outside anything seen; a change from the latest value is easier to learn than an absolute level.
- **Why the 99% versions reuse the exact version's forecast:** nothing is fitted twice, so the electricity is not double-counted.

## 5. How we test without a data center
Time: 1.5 min

- **Real demand:** Microsoft Azure's public trace: one week of a chat service (12 to 18 May 2024) and one week of a coding service (10 to 16 May 2024), **44 million requests**.
- **A simulator plays the provider:** every **5 minutes** it decides how many servers to run for the period that starts **10 minutes later** (about a server's start-up time).
- Then the real demand arrives minute by minute, and we count two things: **minutes with too few servers**, and **wasted server-hours** (servers on but not needed).
- Demand is measured in tokens, with input and output weighted by how much work each is.

> In one sentence: we replay real demand against a simulated provider and count the misses and the waste.

**Check:** What two things does the simulator count?
**Answer:** Minutes with too few servers (users would wait) and wasted server-hours (servers on but not needed).

Deeper:

- **Why tokens, not requests?** A request's work depends on its size. In the coding service the answer is tiny (a median of 8 tokens) while the question is long, so counting requests would hide the difference. We weight input tokens by 0.47 against output tokens, using a measured cost ratio, so one capacity number works for chat, coding and the shared pool.
- **Why decide every 5 minutes but check every minute?** Operators decide in steps, but users feel every minute without enough capacity, so shortage is checked per minute.
- **Why 10 minutes ahead?** A server takes about ten minutes to come online (published figure); we also test 5 and 15 minutes.
- **The chat fleet is tiny** (about 4 to 8 servers), so rounding up to whole servers adds noise; we show whole servers as the headline and the unrounded figure as a check.
- **Where the data comes from:** Microsoft's public Azure LLM inference trace (2024, CC-BY 4.0); links to it and to every other source are in Appendix E.

## 6. A fair test: practice day, exam day
Time: 2 min

- Each forecaster learns from **earlier days only**; it never sees the future, only data up to the moment of the decision.
- A **practice day** sets its safety buffer, so that at most **1%** of minutes have too few servers.
- Then it is judged on an **exam day** it has never seen.
- We repeat this **four times**, sliding the window one day later each time: **4 exam days** per service (chat 15 to 18 May, coding 13 to 16 May).
- The sharing comparison has only 2 exam days (15 and 16 May), because only then both services have data in one pool.

> In one sentence: learn on earlier days, set the buffer on a practice day, and judge on an exam day.

**Check:** Why do we tune the safety buffer on a different day from the one we judge?
**Answer:** If we tuned it on the exam day, the forecaster would be graded on a day it had already seen.

Deeper:

- **"Fit once, then filter forward":** each forecaster learns its settings once from training days only, but at each decision it may use everything observed up to that moment, as a real system would. Without that, the trained models would forecast up to two days ahead while Chronos-2 forecasts 10 minutes ahead, which is unfair.
- **The first round has only two training days**, so it is the weakest. A check drops it and asks whether any conclusion changes.
- **The weekday trap:** copy-yesterday is weakest when yesterday was a different kind of day (Saturday copies Friday; Monday copies Sunday). We labelled every exam day by weekday and run a check without those two days.
- **Why four rounds?** One exam day could be lucky; four give a way to ask "does it hold on most days?" without claiming significance.

## 7. Same reliability, or no comparison
Time: 1.5 min

- A forecaster can look cheap just because it risks more minutes with too few servers.
- So we only compare at the **same reliability**: our aim is 1% of minutes with too few servers, with a tolerance of 0.75% to 1.5%.
- In the first small test run, most forecasters ended up **more reliable than aimed**, so their energy could not be compared directly.
- Our fix: for each forecaster we have several measured points. We read its value **at exactly 1%** from the straight line between the two points on either side of 1% (like reading the temperature at 10:30 from the 10:00 and 11:00 readings), and never go beyond the points we have.
- We decided this **before anyone looked** at electricity or savings.

> In one sentence: we only compare forecasters at the same reliability, so a saving is never bought by making users wait.

**Check:** Why not just compare the electricity each forecaster used?
**Answer:** Because they reached different reliability; a less reliable one would look cheaper unfairly.

Deeper:

- **Why the tolerance has a lower bound (0.75%) and not 0%:** we compare electricity at the same service level, like comparing two cars' fuel use at the same speed. More reliability costs more idle servers, so a forecaster at 0% short minutes has bought its reliability with extra spare servers. Put next to one at 1%, it would be punished for being more careful than we asked, not for forecasting worse. A one-sided band (0% to 1.5%) would let forecasters of very different reliability be compared again, which is the unfairness we set out to remove.
- **Why the upper bound (1.5%):** a forecaster far above the aim looks cheap only because it risks making users wait.
- **Why a range at all, not exactly 1%:** the buffer is set on a practice day, so the exam-day result never lands exactly on 1%; a day has 1,440 minutes, so 1% is about 14 minutes and the count has random noise.
- **The band is narrower than first proposed:** the original 0.5% to 2% would have let a clearly less reliable version "win", so it was tightened to 0.75% to 1.5% (75% to 150% of the aim).
- **Why we did not simply widen the band to include 0%:** we considered it and turned it down: copy-yesterday stays near 0% short minutes at every setting, so a wider band would still leave it at a different level from everyone else. Reading each forecaster at exactly 1% fixes the problem for all of them.
- **How the reading works** (invented numbers, see screen 18): if one forecaster's re-tuned test points are (0.6% short, 100 spare server-hours) and (1.4%, 90), we read it at 1% as 95, halfway along the line. We never extend beyond the points we have: such a forecaster is reported as "not comparable at 1%".
- **We kept the original view too:** the results at the plain 1% target, with the tolerance, are still reported unchanged as the pre-agreed view.
- **Declared before looking:** the rule, the target grid and the interpolation were written down before anyone looked at electricity or savings.

## 8. Measuring the forecaster's own electricity
Time: 1 min

- The GPU's power is **measured** with its own sensor; CPU and memory are **estimated** (our cloud notebook has no sensor for them). Every result says which.
- We measure on a free-tier cloud GPU (Google Colab T4), **not** on the data-center GPUs, and we say so.
- Training energy is spread over a **28-day retraining interval** (monthly retraining is what a retail-forecasting study recommends): each exam day carries 1/28 of the training energy plus its own forecasting energy. Chronos-2 arrives pre-trained by someone else, so that pre-training is not counted; we say so.
- Each measurement is repeated 3 times; we keep the middle value.

> In one sentence: GPU electricity is measured, the rest is estimated, and training is spread over a 28-day retraining interval.

**Check:** Is the CPU's electricity measured?
**Answer:** No. It is a load-based estimate, and the results say so.

Deeper:

- **Why 28 days:** in practice a forecaster is retrained about monthly, not daily. A study of retraining frequency (Zanotti, 2025: [arXiv 2505.00356](https://arxiv.org/abs/2505.00356)) found that retraining every 2 to 4 weeks keeps accuracy and recommends monthly. It is about retail demand and measures compute time, so 28 days is an anchor, not a proof. We first charged training in full to every day; that overcharged our trained models next to Chronos-2 (which has no training cost to us), so we replaced it (D87).
- **Why Chronos-2's pre-training is left out:** it was done once by Amazon for every user; it is not a cost of our study.
- **The GPU's idle floor is included.** A GPU draws power even when idle; we count it, because a real deployment would pay it. A "net of idle" figure is shown as a check.
- **Why an estimate for the CPU:** Colab gives no CPU power sensor, so a standard tool estimates it from the load; every result says "measured" or "estimated".
- **Why a free-tier GPU:** it is what we can afford and repeat. We say plainly that a T4 is not an H100 and claim nothing about other hardware.

## 9. How we call a winner
Time: 1.5 min

- The rule is **fixed before results**: A beats B only if A saves more electricity **in total** and also **on at least 3 of the 4 days** (2 of 2 for sharing). Otherwise: "inconclusive".
- We make **no significance claims**: four days are too few.
- Headroom is a **ratio of totals** (all saved ÷ all extra), so one odd day cannot swing it.
- We report every model, not only the winner.

> In one sentence: a win must hold in total and on most days; mixed results are reported as inconclusive.

**Check:** With only four exam days, how do we avoid over-claiming?
**Answer:** We claim no statistical significance; a win has to hold in total and on at least 3 of 4 days, and mixed results are called inconclusive.

Deeper:

- **Why both a total and 3 of 4 days?** The total prevents one slightly-better day from deciding; the days rule prevents one huge day from carrying the total. Together they ask for a win that is both large and repeatable.
- **Three outcomes we agreed to report honestly** (screen 20): a clear win, a mixed result called inconclusive, and a forecaster that is worth less than its own electricity (headroom below 1).
- **No stars, no p-values:** with four days they would suggest precision we do not have.
- **Headroom as a ratio of totals:** one day with a tiny denominator cannot make the average ratio explode.

## 10. Rules that keep us honest
Time: 1 min

- **Nobody changes the method because of results they see.**
- **No tuning on exam days;** settings are fixed in advance.
- **Nobody checks their own work:** a second person or a separate AI checker does.
- **Every method decision is written down,** with who decided and why.
- **A small first test run came before the full run,** to catch mistakes cheaply.

> In one sentence: fixed rules, no peeking, independent checks, and everything written down.

**Check:** Why did we run a small first test before the full run?
**Answer:** To catch pipeline mistakes before spending most of the compute budget.

Deeper:

- **The idea in plain words:** decide how you will judge before you see the answer, write it down, and then judge that way. This stops us from unconsciously choosing the analysis that looks best.
- **The viewing rule:** a phase's results are first seen after that phase's go decision; afterwards we may read them as they arrive, but nothing about the method changes because of them. A change needs a new written decision and a rerun of what it affects.
- **What independent checking looked like:** a separate checking agent recomputed the first test's rows and found them identical to the runner's; another agent checked the matched analysis for completeness without reading any savings.
- **People decide, AI proposes:** about 60 numbered decisions are logged with who decided and why, so any of us can explain why a rule exists.

## 11. What we claim, and what we don't
Time: 1 min

| We can say | We do not say |
| --- | --- |
| For traffic like our test data, which option wastes the fewest server-hours at the same reliability | What Microsoft's or any real provider actually wastes or would save |
| Whether the options add up, and each forecaster's headroom | That wasted server-hours are saved electricity if servers would really be lent to other work |
| (Extension) whether the winner changes with the shape of demand | Anything about hardware we did not measure |
| Which forecaster wins, only once all four rounds are in | A winner from the first small run, or any statistical significance |

> In one sentence: a careful ranking for this setup, not a claim about the real world.

**Check:** Can we say how much a real cloud provider would save?
**Answer:** No. We use one provider's public demand and simulated servers.

Deeper:

- **What "for this setup" means:** one provider's public demand, one week per service, simulated servers, one measured GPU type. A different provider or hardware could rank things differently; our extension tests other demand patterns.
- **The switch-off assumption:** we assume spare servers can be switched off. If they are really lent to other work, the saving is "freed capacity", not electricity; wasted server-hours are reported either way.
- **Why no life-cycle (manufacturing) emissions:** a server switched off for a day saves electricity that day, but manufacturing emissions are avoided only if fewer servers are bought over years, which a day-level simulation cannot show.

## 12. Where we are now
Time: 2 min

| Part | Status (17 Nov) |
| --- | --- |
| The question and the method | Written down and fixed before anything ran |
| First small test run (chat, one round) | **Done, and checked independently** |
| Full run on chat (the remaining three rounds) | **Approved on 17 Nov; starting now** |
| Sharing servers, extra what-if runs, extensions | Not started; only if time allows |
| Checkpoint "forecaster comparison finished" | **Moved**; the new date is set once the first jobs report how long they took; later checkpoints may slip a few days |
| Fixed dates | Thursday talk (19 Nov), course presentation (3 Dec), final report (10 Dec) |

- **We can say today:** the question, the method, that the first run worked and was checked, and the plan.
- **We do not show today:** any number about results (electricity, savings, rankings), not even as "preliminary".

> In one sentence: the small test is done and checked; the full run is starting; we show no results yet.

**Check:** What may we say about results on Thursday?
**Answer:** That the first small run worked end to end and was checked independently, and that the full run is starting. No result numbers.

Deeper:

- **How the full run becomes an answer** (screen 20): every forecaster is run on three more rounds; each round is re-simulated at several reliability targets; values are read at 1% reliability; then the winner rule and the headroom rule are applied; then a separate check confirms the numbers trace to the code and data.
- **What can still change the plan:** a failed job, a disconnect, ETS and ARIMA not being ready, or the first timings showing the comparison finishes later than hoped. Each has a pre-agreed response (screen 13).
- **Why we moved a checkpoint, not the end dates:** the course dates are fixed; the checkpoint was a planning date set before we knew how long the runs take.

## 13. If time runs short
Time: 0.5 min

- We cut in a fixed order, decided in advance: **extensions, then extra what-if runs, then the neural network, then the first round.**
- Anything unfinished is **dropped and reported**, not hidden.

> In one sentence: if we run out of time, we cut in a pre-agreed order and say what we cut.

**Check:** What is cut first?
**Answer:** The extensions.

Deeper:

- **Why this order?** Extensions and extra what-if runs add new questions; the neural network is the slowest and least essential forecaster; the first round has the fewest training days. We would rather drop the least informative work than rush the core comparison.
- **Fixed before seeing results,** so cutting is never a way of hiding an unwelcome answer.

## 14. Check ourselves
Time: 5 min

Ask each question to someone different, then reveal the answer.

1. What are the three options, and which forecaster is "the bigger one"?
2. Define headroom in one sentence. What does "above 1" mean?
3. How far ahead is each forecast, and how often is it made?
4. What does the simulator count?
5. What is the practice day for, and why is it not the exam day?
6. Why do we compare forecasters at the same reliability, and what did we do when the first run missed our aim?
7. State the winner rule in one sentence.
8. Which part of the forecaster's electricity is measured, which is estimated?
9. What may we say about results on Thursday, and what not?
10. What is cut first if time runs short?
11. Teach-back: explain headroom to a friend outside the project in two sentences, using one number.
12. Why do we tune the safety buffer on a practice day and not the exam day, and what would go wrong otherwise?
13. A forecaster has fewer minutes with too few servers than another and uses less electricity. Is it better? What else do you need to know?
14. Name two ways our conclusions could be wrong and what we do about each.

**Answers.**

1. A: a better forecast (Chronos-2 is the bigger one); B: a smarter 99% target; C: sharing servers.
2. Electricity saved on idle servers ÷ the extra electricity the forecaster uses; above 1 the upgrade pays for itself.
3. 10 minutes ahead, every 5 minutes.
4. Minutes with too few servers, and wasted server-hours.
5. It sets the safety buffer; using the exam day would grade the forecaster on a day it had already seen.
6. A cheaper-looking forecaster might just be less reliable; the first run missed the aim, so we read each forecaster at exactly 1% by drawing a line between two nearby test points.
7. A wins if it saves more in total and on at least 3 of 4 days (2 of 2 for sharing); otherwise inconclusive.
8. GPU electricity is measured; CPU and memory are estimated.
9. That the first small run worked and was checked and the full run is starting; no result numbers, no winner.
10. The extensions.
11. Example: "If a computer program costs 1 kWh to run and saves 20 kWh of idle electricity, headroom is 20: it is worth running. If it costs 10 kWh and saves 8, headroom is 0.8: not worth it."
12. The buffer would be set using a day we then grade on, so the result would look better than it is. The exam day must stay unseen.
13. Not necessarily. We need to know whether they reached the same reliability; a forecaster that risks more users will look cheaper. We compare at the same reliability.
14. For example: only four exam days (no significance claims, win must hold in total and on 3 of 4 days); the cheap GPU (we claim nothing about other hardware).

## 15. A tiny worked day (invented numbers)
Time: 2 min

- *Invented numbers for understanding only; not data.* One server handles 10 units of demand per minute.
- The forecaster predicts 38 units for the next period; our safety buffer adds 6. We need 44, so we switch on **5 servers** (capacity 50).
- Real demand then arrives, minute by minute. Compare it with the capacity we switched on:

| Minute | Real demand | Servers needed | Servers on | Result |
| --- | --- | --- | --- | --- |
| 1 | 41 | 5 | 5 | fine |
| 2 | 47 | 5 | 5 | fine |
| 3 | 52 | 6 | 5 | **too few servers**: users wait |
| 4 | 39 | 4 | 5 | 1 spare server |
| 5 | 36 | 4 | 5 | 1 spare server |
| 6 | 44 | 5 | 5 | fine |

- In this toy hour: **1 minute with too few servers** out of 6, and **2 spare server-minutes**. A bigger buffer would remove the short minute but add spare servers. Tuning the buffer is finding the smallest one that keeps short minutes at our 1% aim.

> In one sentence: the buffer trades users waiting against wasted servers, and we tune it to a fixed reliability so every forecaster plays the same game.

**Check:** If we raise the safety buffer, what happens to the two things we count?
**Answer:** Minutes with too few servers go down, and wasted server-hours go up.

## 16. Why sharing can help (invented numbers)
Time: 2 min

- *Invented numbers for understanding only.* Chat is busy in the morning, coding in the afternoon.
- Separate fleets must each cover their own peak: chat needs 8 servers at 10:00, coding needs 8 at 15:00. **Total: 16 servers** kept ready.
- A shared pool only needs to cover the peak of the *combined* demand: at no moment are both at their peak, so the pool might need **10 servers**.
- The idle servers we save are **6**, and the pool also needs one forecaster instead of two, so it pays one forecaster's electricity.
- It does not always work: if both services peak at the same time, the pool saves little. That is why we test it on real traces, and why our extension asks whether the answer changes with the shape of demand.

> In one sentence: sharing helps when busy moments do not coincide, because the pool only has to cover the combined peak.

**Check:** When would sharing save almost nothing?
**Answer:** When both services peak at the same time, so the combined peak is about the sum of the two peaks.

## 17. Headroom, worked (invented numbers)
Time: 2 min

- *Invented numbers for understanding only.* Compare two forecasters against the baseline for one day:

| Forecaster | Idle electricity saved | Extra electricity used | Net saved | Headroom |
| --- | --- | --- | --- | --- |
| X (modest) | 60 kWh | 3 kWh | 57 kWh | 20 |
| Y (heavy) | 8 kWh | 10 kWh | -2 kWh | 0.8 |

- X is worth its electricity many times over. Y uses more than it saves: **headroom below 1**.
- If AI became **10 times more efficient**, Y's own electricity would fall to 1 kWh and its headroom would become 8. That is the second half of our research question: *when* does a bigger forecaster become worth it?
- Headroom depends on the fleet size too: more servers means more idle electricity to save, so the same forecaster pays off more.

> In one sentence: headroom turns "is the bigger model worth it" into a single ratio, and it moves with fleet size and hardware efficiency.

**Check:** Forecaster Y has headroom 0.8. What would make it worth using?
**Answer:** A larger fleet (more idle electricity to save) or more efficient AI (less electricity used by the forecaster), either of which pushes headroom above 1.

## 18. Comparing at the same reliability, as a picture (invented numbers)
Time: 2 min

- *Invented numbers for understanding only.* For each forecaster we re-tune the safety buffer to several reliability targets, which gives points of (share of minutes with too few servers, spare server-hours):

| Forecaster | Point 1 | Point 2 |
| --- | --- | --- |
| P | 0.6% short, 100 spare | 1.4% short, 90 spare |
| Q | 0.2% short, 95 spare | 0.5% short, 92 spare |

- **P** brackets 1%: its two points lie on either side of 1%, so the reading at 1% is the value halfway along the line, **95 spare server-hours**.
- **Q** never reaches 1%: both its points are below it. We cannot read it at 1% without guessing beyond what we measured, so we report Q as **"not comparable at 1%"**, never extrapolate.
- If we had compared P at 90 (its most relaxed point) with Q at 95 (its only information), P would look better only because it was allowed to risk more users.

> In one sentence: we read every forecaster at the same reliability by drawing a line between two measured points, and we never read beyond them.

**Check:** Why do we say Q is "not comparable at 1%" instead of estimating its value?
**Answer:** Both of Q's points are below 1%, so any value at 1% would be a guess beyond our data; we report it as not comparable.

## 19. How we could be wrong
Time: 3 min

| Risk | Why it matters | What we do about it |
| --- | --- | --- |
| One provider, one week per service | Another provider or season could rank things differently | Say so; the extension tests other demand patterns |
| Only four exam days | One odd day could drive a conclusion | No significance claims; win must hold in total and on 3 of 4 days; first round dropped as a check |
| A small chat fleet (4 to 8 servers) | Rounding to whole servers adds noise | Report whole servers and the unrounded figure |
| Energy measured on a cheap GPU | Not the hardware a data center uses | State it; claim nothing about other hardware |
| CPU energy is an estimate | No sensor on our cloud notebook | Label measured versus estimated on every result |
| "Spare servers can be switched off" | If they are lent out, the saving is freed capacity | Report wasted server-hours too, which do not need the assumption |
| Different reliability across forecasters | Makes raw electricity unfair | Compare at the same reliability |
| Choosing the analysis after seeing results | Quietly biases the answer | Rules and reading order fixed before looking; changes need a written decision |

> In one sentence: we know the weak points, we named them in advance, and each has a stated response.

**Check:** Name two risks and what we do about each.
**Answer:** For example: only four exam days, so we claim no significance and require a win in total and on 3 of 4 days; the cheap GPU, so we say we claim nothing about other hardware.

## 20. How the full run becomes an answer
Time: 3 min

- **Inputs:** every forecaster's forecasts, electricity logs and results for the remaining three rounds of chat.
- **Step 1:** re-simulate each round at several reliability targets (no new forecasts).
- **Step 2:** read every forecaster at the same reliability (1%) by drawing a line between two measured points.
- **Step 3:** net electricity saved against copy-yesterday, then headroom, then wasted server-hours.
- **Step 4:** apply the winner rule (total and at least 3 of 4 days) and the headroom rule; report everything.
- **Step 5:** a separate check that every number traces to the committed code and data.

Agreed wording, written before we see the results:

| If we find | We say |
| --- | --- |
| A saves more in total and on at least 3 of 4 days | "Under our setup, at the same reliability, A saved more electricity" |
| Mixed days, or one version cannot be compared at 1% | "Inconclusive", and we show both views |
| A forecaster with headroom below 1 | "Not worth its own electricity under our setup" |

> In one sentence: the full run goes from forecasts to a fixed reading order to wording we agreed before we saw any number.

**Check:** What do we say if A wins on only 2 of 4 days but wins in total?
**Answer:** Inconclusive: the win must hold on at least 3 of 4 days as well as in total.

## 21. Five decisions and the reasons behind them
Time: 3 min

| We chose | Why | What we turned down |
| --- | --- | --- |
| Demand in weighted tokens | One capacity works for chat, coding and the shared pool | Counting requests, or input tokens only |
| Aim 1% with a tolerance, then compare at the same reliability | Fair comparison; a saving must not be bought by making users wait | Comparing raw electricity; widening the tolerance until everyone fits |
| Fit once, then filter forward | Matches how a real system works and keeps models comparable | Refitting on the exam day; forecasting days ahead with trained models |
| Chronos-2 named "the bigger forecaster" in advance | The headline cannot be picked after seeing results | Choosing the best model afterwards |
| No result numbers on Thursday | We will not show numbers we cannot yet defend | "Preliminary" numbers from a single-round test |

> In one sentence: each rule exists to prevent a specific way of fooling ourselves.

**Check:** Pick one rule and say what mistake it prevents.
**Answer:** For example: naming Chronos-2 in advance prevents choosing the headline model after seeing which one looks best.

## 22. Common misunderstandings
Time: 2 min

| Someone might say | What is actually true |
| --- | --- |
| "The 99% version is 99% accurate." | It aims at a level enough 99% of the time, a safety margin, not an accuracy score |
| "More reliable is always better." | Not for electricity: extra reliability is bought with spare servers. We compare at the same reliability |
| "Headroom 1.5 means 50% more efficient." | It means it saves 1.5 times the electricity it uses |
| "Phase A showed which option wins." | It was one round and one test day; it showed the pipeline works |
| "Wasted server-hours are saved electricity." | Only if spare servers are really switched off; otherwise they are freed capacity |
| "The best forecaster wins." | The forecaster that saves the most net electricity at the same reliability wins, and only if it holds in total and on most days |

> In one sentence: most confusion comes from mixing up accuracy, reliability and saved electricity.

**Check:** Is a more accurate forecaster automatically the best?
**Answer:** No: the best one saves the most net electricity at the same reliability, after paying for its own electricity.

## Appendix A. Numbers to know
Time: reference

| Number | What it is | Where it comes from |
| --- | --- | --- |
| about 1.86 kW | Idle power of an 8-GPU data-center server (measured at the rack) | `cloud-forecasting/params.yaml` |
| 44 million | Requests in the two weeks of Azure trace (about 27.3M chat, 16.8M coding) | `cloud-forecasting/data/README.md` |
| 5 min and 10 min | How often we decide, and how far ahead the servers must be ready | `params.yaml`; `protocol.md` §4 |
| 1% (0.75% to 1.5%) | Share of minutes with too few servers we aim for, and the tolerance | `params.yaml`; decisions D70, D71 |
| 4 exam days | Chat 15 to 18 May, coding 13 to 16 May (sharing: 15 and 16 May) | `data/README.md`; `folds.csv` |
| 0.47 | Weight of input tokens versus output tokens in the demand measure | `params.yaml`; D52 |
| 10 forecasters | 6 normal goal, 3 at the 99% goal, 1 simple rule of thumb | `models.md` |
| 3 repeats | Electricity measurements per forecaster and round; middle value kept | `protocol.md` §3 |
| 600 and 1,500 minutes | Cloud GPU budget, expected and hard limit | `project/stages/step-2-3-contract.yaml` |
| 19 Nov, 3 Dec, 10 Dec | Thursday talk, course presentation, final report (fixed) | `cloud-forecasting/schedule.md` |

## Appendix B. Plain words and the project's own words
Time: reference

| On the screens | The repository says | Where |
| --- | --- | --- |
| first small test run | Phase A | decisions D70; `results/phase-a-note.md` |
| full run (remaining rounds) | Phase B | decision D79 |
| checkpoint "forecaster comparison finished" | H3 (moved, D80, D82) | `schedule.md` |
| checkpoint "all 30 configurations done" / "results frozen" | H4 / H5 (may slip, D82) | `schedule.md` |
| practice day / exam day | tune day / test day | `protocol.md` §3 |
| round (sliding the window one day) | fold | `protocol.md` §3 |
| safety buffer | margin | `interfaces.md` §6 |
| advance notice (10 min) | lead time | `params.yaml` |
| minute with too few servers | short minute | `protocol.md` §5 |
| wasted server-hours | spare server-hours | `protocol.md` §5 |
| reliability tolerance | reliability band (0.75% to 1.5%) | D70, D71 |
| same reliability | matched-reliability comparison | D72, D74 to D78 |
| net electricity saved | net energy saving (`net_saved_kwh`) | D56, D61, D76 |
| ratio of totals | headroom across days | D53 |
| copy-yesterday | `naive_yday` | `models.md` |
| simple rule of thumb | no-AI control (`control_hod`) | `models.md` |
| the 99% target | `*_q99` versions, 99th-percentile goal | `models.md` |
| classic textbook recipes | ETS (exponential smoothing) and ARIMA (`ets`, `arima`) | `models.md` |
| a separate checker | independent verifier (a second person or an AI agent) | `project/automation/README.md` |
| chat, coding, shared pool | the three series | `protocol.md` §3 |
| option A / B / C | bigger forecaster / smarter goal / sharing | `models.md` |
| decisions D52 to D86 | the decision log, in time order | `project/decisions.md` |

## Appendix C. Questions you may get
Time: reference

1. **What does "read each forecaster at exactly 1%" mean?** Each forecaster's safety buffer is tuned on a practice day, so on the exam day it never lands exactly on 1%. We measure several points, then read its value at 1% from the straight line between the two points on either side, like reading 10:30's temperature from the 10:00 and 11:00 readings. If all its points are on one side of 1%, we do not extend the line: we report it as not comparable at 1%.
2. **Why is the tolerance 0.75% to 1.5% and not 0% to 1.5%?** We compare electricity at the same service level, like two cars' fuel use at the same speed. A forecaster at 0% short minutes has bought its reliability with extra idle servers, so comparing it with one at 1% would punish it for being more careful, not for forecasting worse. A band starting at 0% would let very different reliability levels be compared again.
3. **Why division instead of subtraction for headroom?** We use both. Subtraction (net saving) says how much we save and decides the winner; division (headroom) says how many times over the forecaster pays for itself, i.e. how much more electricity it could use before it stops being worth it, which is our second research question. It also exposes fragile winners and does not grow with fleet size.
4. **Why does forecasting matter for energy at all?** Servers must start before demand arrives; a better forecast lets us keep fewer idle servers as a buffer, which saves their electricity.
5. **Why no results yet?** We froze the rules and ran a small first test before the full run; the full comparison needs all four rounds.
6. **How do you know a difference is real with four exam days?** We do not claim statistical significance; a win must hold in total and on at least 3 of 4 days.
7. **Why Chronos-2 and not your best model?** We named it in advance so the choice cannot depend on results; every model is still reported.
8. **Do your models see the exam day?** No; only data before each decision, as in real operation.
9. **How do you make models comparable?** Each gets its own safety buffer tuned to the same 1% aim on a practice day, and we read each at the same achieved reliability.
10. **Is CPU electricity measured?** No, estimated; GPU electricity is measured.
11. **Is a free-tier GPU credible for a data-center world?** It is a stated limit: we do not claim other hardware; the forecaster's electricity is also small next to idle servers.
12. **Is training charged fairly?** We spread each trained model's training energy over a 28-day retraining interval, because forecasters are retrained about monthly, not daily (a retail-forecasting study found 2 to 4 weeks keeps accuracy). Chronos-2 comes pre-trained and shared, so its pre-training is left out and stated as a boundary. We first charged training in full to every day; that was unfair to trained models and we replaced it.
13. **Why no life-cycle or manufacturing emissions?** Our saving is electricity from switching servers off; manufacturing emissions are avoided only if fewer servers are bought, which a day-level simulation does not model.
14. **How did you use AI?** AI wrote and checked code under rules; a separate checker cannot edit files; every method decision was taken by the team and written down.
15. **Why is the comparison not finished?** We chose to freeze and check the rules first; the stop order says what is cut if time runs short.

## Appendix D. Where to look next
Time: reference

- Decisions in time order: `project/decisions.md`; what still waits for people: `project/automation/decisions-waiting.md`; the board: `project/board.md`.
- The full rulebook: `cloud-forecasting/protocol.md`, `interfaces.md`, `models.md`, `notes/energy-accounting.md`, `params.yaml`.
- The talk: `meetings/checkin-slides-*.md`, `checkin-2026-11-19.md`, and the shared Canva deck.
- Study cards by person, with a self-test page: `project/explainers.md` and https://claude.ai/artifact/1QqKMBKYKgd2TTKe9ks5ii.
- This guide as a web page: https://claude.ai/artifact/X5ggw5w2HyE2mDVS7bHWsQ (private until shared from the page's Share menu). The file in the repository is the source; republish the page when it changes.

## Appendix E. Where our data and numbers come from (with links)
Time: reference

If someone asks "where does your data come from?": the demand is **Microsoft Azure's public LLM inference trace (2024)**, a real week of chat requests and a real week of coding requests; the idle power is a **published measurement**; everything else is a stated assumption with a source. All links below are taken from our own source files, and every downloaded file is pinned with a checksum.

| What we use | Source | Link | Where in our repository |
| --- | --- | --- | --- |
| Demand data: chat and coding requests, one week each (about 44 million requests), CC-BY 4.0 licence | Microsoft Azure LLM Inference Trace 2024; the dataset asks to cite DynamoLLM (Stojkovic et al., HPCA 2025) | [Dataset page](https://github.com/Azure/AzurePublicDataset/blob/master/AzureLLMInferenceDataset2024.md); [chat CSV](https://github.com/Azure/AzurePublicDataset/releases/download/dataset-llm-2024/AzureLLMInferenceTrace_conv_1week.csv); [coding CSV](https://github.com/Azure/AzurePublicDataset/releases/download/dataset-llm-2024/AzureLLMInferenceTrace_code_1week.csv) | `cloud-forecasting/data/README.md`; checksums in `data/SHA256SUMS` |
| Idle power of a server, about 1.86 kW (8 H100 GPUs, measured at the rack, whole node) | Latif et al. 2024, arXiv 2412.08602, Table 1 "Idle Node" | [arXiv:2412.08602](https://arxiv.org/abs/2412.08602) | `cloud-forecasting/params.yaml` |
| Upper end of the idle-power range, 2.7 kW (a modelling assumption, not a measurement) | Oviedo et al. (Microsoft), arXiv 2509.20241 | [arXiv:2509.20241](https://arxiv.org/abs/2509.20241) | `params.yaml` |
| Server capacity in tokens per second (and the half and double variations) | NVIDIA TensorRT-LLM v0.19 performance overview (Llama 3.1 70B, H100, 8-way tensor parallel); cross-checked with the ML.ENERGY leaderboard | [NVIDIA overview](https://nvidia.github.io/TensorRT-LLM/0.19.0/performance/perf-overview.html); [ML.ENERGY leaderboard](https://github.com/ml-energy/leaderboard) (commit 2bdd007) | `params.yaml` |
| About 10 minutes to bring a model server online; forecast-based scaling used in industry (ARIMA); the case for forecasting | SageServe (Jaiswal et al., POMACS 2025), Microsoft | [SageServe code and data](https://github.com/shashwatj07/SageServe) | `proposal.md` §2; `params.yaml` |
| The bigger forecaster: Chronos-2, a large pretrained forecasting model | Ansari et al., arXiv 2510.15821; weights `amazon/chronos-2` on Hugging Face (revision pinned in `protocol.md`) | [arXiv:2510.15821](https://arxiv.org/abs/2510.15821); [Hugging Face model](https://huggingface.co/amazon/chronos-2) | `background/forecasting-tools.md`; `protocol.md` §2 |
| Extension only: other companies' demand | Alibaba ServeGen (Xiang et al., arXiv 2505.09999); BurstGPT; Mooncake | [ServeGen](https://github.com/alibaba/ServeGen); [arXiv:2505.09999](https://arxiv.org/abs/2505.09999); [BurstGPT](https://github.com/HPMLL/BurstGPT); [Mooncake](https://github.com/kvcache-ai/Mooncake) | `data/README.md`; `background/other-traces.md` |
| Background cited in the proposal | Elsworth et al. arXiv 2508.15734 (energy of an AI request at Google scale); Epoch AI data insight 2024; Chung et al., ML.ENERGY, NeurIPS 2025; Wang et al. arXiv 2401.17644 | [arXiv:2508.15734](https://arxiv.org/abs/2508.15734); [arXiv:2401.17644](https://arxiv.org/abs/2401.17644) | `proposal.md` References |

**The software we use** (exact versions pinned in `cloud-forecasting/requirements.txt`): statsforecast 2.0.3 (the library that provides ETS and ARIMA), LightGBM 4.6.0, PyTorch 2.8.0 (the neural network and Chronos-2), chronos-forecasting 2.3.2, CodeCarbon 3.0.7 (estimating CPU and memory energy), transformers 4.57.1. The simulator and the runner are our own code in `cloud-forecasting/src/`.

**If asked:**
- *Is the data real?* Yes: Microsoft's public release, real requests from Azure, 2024, with timestamps and token counts but no request text.
- *Can we share it?* It is public under CC-BY 4.0; our repository does not store the raw files, only a script and checksums to fetch them.
- *Why only one provider?* Public request-level traces with both input and output tokens are rare; other companies' traces are used only as an extension.
- *Where does 1.86 kW come from?* A published measurement of an idle 8-H100 server at the rack (Latif et al. 2024), so it includes the whole machine.
