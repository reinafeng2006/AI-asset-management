> **What this file is for:** the screen-by-screen guide that the team goes through together in the 17 Nov meeting (projected, about 16 minutes plus a 5-minute check), so that David, Steven and Reina leave with the same understanding of the study, in plain words that someone outside the project would follow. **New (17 Nov 2026, Reina's AI):** rewritten from a long document into short screens at Reina's request; project shorthand (H1 to H5, Phase A and B, decision numbers, fold, margin and similar) is translated on the screens, and the full translation table is in Appendix B so the repository's own terms can still be found.

# Alignment guide: THE CHILI 🌶️

**How to run it (host notes, not shown on the web page).** Project the page ("Present" mode, arrow keys to move). Read each screen's one-sentence version aloud, then ask the screen's check question to a different person each time. About 16 minutes for screens 1 to 13, then 5 minutes for screen 14. If the meeting is short: go quickly over screens 4, 8, 10 and 13 (30 seconds each), and let each person do screen 14 alone afterwards. Anything that does not match a decision record is wrong here: the record wins, and the guide is corrected. Status date: 17 Nov 2026. This guide contains no result numbers.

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

## 2. Three ways to waste less
Time: 1.5 min

- **A. A better forecast.** A bigger, smarter forecasting model (for us: Chronos-2, a large pretrained forecasting model).
- **B. A smarter target.** Instead of predicting the average demand, the same model predicts a level that is enough **99% of the time**. The buffer grows when demand is jumpy and shrinks when it is calm.
- **C. Sharing servers.** Chat and coding services use one pool instead of two, so their busy moments partly cancel out.
- Our questions: which one saves the most? Do they add up or overlap? When is a bigger forecaster worth its own electricity?

> In one sentence: better forecast, smarter target, or shared servers: which saves the most idle electricity?

**Check:** What does option B change, compared with just using the average forecast?
**Answer:** It aims for "enough demand covered 99% of the time", so the buffer adapts: larger when demand is unpredictable, smaller when it is calm.

## 3. The twist: the forecaster uses electricity too
Time: 1.5 min

- Training the forecaster every day and running it also costs electricity.
- **Headroom = electricity saved on idle servers ÷ extra electricity the forecaster uses.**
- **Above 1:** the upgrade pays for itself. **Below 1:** it uses more than it saves.
- We read results in this order: **net electricity saved** (saved minus the forecaster's extra), then headroom, then wasted server-hours.

> In one sentence: a bigger forecaster is only worth it if it saves more electricity than it uses.

**Check:** A forecaster has a headroom of 0.5. What does that mean?
**Answer:** It uses twice as much extra electricity as it saves, so it is not worth it.

## 4. The forecasters we compare
Time: 1 min

- **Copy-yesterday:** predict that today looks like yesterday. This is our simple baseline.
- **A simple rule of thumb:** copy-yesterday plus a safety buffer that depends on the hour of the day (a "no AI" comparison).
- **Classical statistics** (two standard methods; added once ready).
- **Machine learning:** a gradient-boosted tree model and a small neural network.
- **Chronos-2:** a large pretrained forecasting model, our "bigger forecaster".
- Each exists in two versions: the normal goal, and the 99% goal (except the baselines).

> In one sentence: a ladder from the simplest guess to a big pretrained model.

**Check:** Which model counts as "the bigger forecaster", and why was it named in advance?
**Answer:** Chronos-2. We named it before seeing any results so we cannot pick the best one afterwards.

## 5. How we test without a data center
Time: 1.5 min

- **Real demand:** Microsoft Azure's public trace: one week of a chat service (12 to 18 May 2024) and one week of a coding service (10 to 16 May 2024), **44 million requests**.
- **A simulator plays the provider:** every **5 minutes** it decides how many servers to run for the period that starts **10 minutes later** (about a server's start-up time).
- Then the real demand arrives minute by minute, and we count two things: **minutes with too few servers**, and **wasted server-hours** (servers on but not needed).
- Demand is measured in tokens, with input and output weighted by how much work each is.

> In one sentence: we replay real demand against a simulated provider and count the misses and the waste.

**Check:** What two things does the simulator count?
**Answer:** Minutes with too few servers (users would wait) and wasted server-hours (servers on but not needed).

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

## 7. Same reliability, or no comparison
Time: 1.5 min

- A forecaster can look cheap just because it risks more minutes with too few servers.
- So we only compare at the **same reliability**: our aim is 1% of minutes with too few servers, with a tolerance of 0.75% to 1.5%.
- In the first small test run, most forecasters ended up **more reliable than aimed**, so their energy could not be compared directly.
- Our fix: read each forecaster **at exactly 1%** by drawing a line between two nearby test points, and never go beyond the points we have.
- We decided this **before anyone looked** at electricity or savings.

> In one sentence: we only compare forecasters at the same reliability, so a saving is never bought by making users wait.

**Check:** Why not just compare the electricity each forecaster used?
**Answer:** Because they reached different reliability; a less reliable one would look cheaper unfairly.

## 8. Measuring the forecaster's own electricity
Time: 1 min

- The GPU's power is **measured** with its own sensor; CPU and memory are **estimated** (our cloud notebook has no sensor for them). Every result says which.
- We measure on a free-tier cloud GPU (Google Colab T4), **not** on the data-center GPUs, and we say so.
- Training counts **in full** against every exam day, which is conservative against bigger models.
- Each measurement is repeated 3 times; we keep the middle value.

> In one sentence: GPU electricity is measured, the rest is estimated, and training is charged in full.

**Check:** Is the CPU's electricity measured?
**Answer:** No. It is a load-based estimate, and the results say so.

## 9. How we call a winner
Time: 1.5 min

- The rule is **fixed before results**: A beats B only if A saves more electricity **in total** and also **on at least 3 of the 4 days** (2 of 2 for sharing). Otherwise: "inconclusive".
- We make **no significance claims**: four days are too few.
- Headroom is a **ratio of totals** (all saved ÷ all extra), so one odd day cannot swing it.
- We report every model, not only the winner.

> In one sentence: a win must hold in total and on most days; mixed results are reported as inconclusive.

**Check:** With only four exam days, how do we avoid over-claiming?
**Answer:** We claim no statistical significance; a win has to hold in total and on at least 3 of 4 days, and mixed results are called inconclusive.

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

## 13. If time runs short
Time: 0.5 min

- We cut in a fixed order, decided in advance: **extensions, then extra what-if runs, then the neural network, then the first round.**
- Anything unfinished is **dropped and reported**, not hidden.

> In one sentence: if we run out of time, we cut in a pre-agreed order and say what we cut.

**Check:** What is cut first?
**Answer:** The extensions.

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
| classical statistics | ETS and ARIMA (`ets`, `arima`) | `models.md` |
| a separate checker | independent verifier (a second person or an AI agent) | `project/automation/README.md` |
| chat, coding, shared pool | the three series | `protocol.md` §3 |
| option A / B / C | bigger forecaster / smarter goal / sharing | `models.md` |
| decisions D52 to D86 | the decision log, in time order | `project/decisions.md` |

## Appendix C. Questions you may get
Time: reference

1. **Why does forecasting matter for energy at all?** Servers must start before demand arrives; a better forecast lets us keep fewer idle servers as a buffer, which saves their electricity.
2. **Why no results yet?** We froze the rules and ran a small first test before the full run; the full comparison needs all four rounds.
3. **How do you know a difference is real with four exam days?** We do not claim statistical significance; a win must hold in total and on at least 3 of 4 days.
4. **Why Chronos-2 and not your best model?** We named it in advance so the choice cannot depend on results; every model is still reported.
5. **Do your models see the exam day?** No; only data before each decision, as in real operation.
6. **How do you make models comparable?** Each gets its own safety buffer tuned to the same 1% aim on a practice day, and we read each at the same achieved reliability.
7. **Is CPU electricity measured?** No, estimated; GPU electricity is measured.
8. **Is a free-tier GPU credible for a data-center world?** It is a stated limit: we do not claim other hardware; the forecaster's electricity is also small next to idle servers.
9. **Is training charged fairly?** Yes: in full against every exam day, which is conservative against bigger models.
10. **Why no life-cycle or manufacturing emissions?** Our saving is electricity from switching servers off; manufacturing emissions are avoided only if fewer servers are bought, which a day-level simulation does not model.
11. **How did you use AI?** AI wrote and checked code under rules; a separate checker cannot edit files; every method decision was taken by the team and written down.
12. **Why is the comparison not finished?** We chose to freeze and check the rules first; the stop order says what is cut if time runs short.

## Appendix D. Where to look next
Time: reference

- Decisions in time order: `project/decisions.md`; what still waits for people: `project/automation/decisions-waiting.md`; the board: `project/board.md`.
- The full rulebook: `cloud-forecasting/protocol.md`, `interfaces.md`, `models.md`, `notes/energy-accounting.md`, `params.yaml`.
- The talk: `meetings/checkin-slides-*.md`, `checkin-2026-11-19.md`, and the shared Canva deck.
- Study cards by person, with a self-test page: `project/explainers.md` and https://claude.ai/artifact/1QqKMBKYKgd2TTKe9ks5ii.
- This guide as a web page: https://claude.ai/artifact/X5ggw5w2HyE2mDVS7bHWsQ (private until shared from the page's Share menu). The file in the repository is the source; republish the page when it changes.
