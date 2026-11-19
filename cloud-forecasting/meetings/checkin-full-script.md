> **What this file is for:** the whole 19 Nov check-in talk in speaking order, all three speakers, to rehearse from: who speaks on each page, the hand-off lines, where to point on each slide, and a running clock at 140 words per minute. **New (19 Nov 2026, Reina's AI):** assembled from the three scripts without changing them (Reina `checkin-script-reina.md` here; David `checkin-script-david.md` on `david/meeting-prep` f7e05aa; Steven `checkin-script-steven.md` on `steven/meeting-prep` ff30dbb). Two cuts are applied to bring the talk under 9:30 (Reina, 19 Nov): Reina's page 9 closing summary is dropped, and David's sentence on token weighting is cut (David to confirm; it stays in his Q&A answers).

# Full check-in script (19 Nov, 10-minute slot, target 9:30)

**Running time:** about 9:25 including about 3 s per slide change (10 changes). Words: Reina 641, David 293, Steven 316. No result number is said anywhere (D80).

**If a rehearsal runs long, cut in this order** (each person's own list, merged):
1. Reina p7: the stop-rules sentence ("The plan also has stop rules… reported."), about 15 s.
2. Steven p6: "which is why we forecast ten minutes ahead" (about 2 s) and "because in practice a model is retrained about monthly, not daily." (about 4 s).
3. David p5: "Ten minutes is roughly how long a server needs to start." (about 4 s).
4. Reina p4: "We add a safety buffer, and option B is about how that buffer is chosen." (about 6 s).
5. Reina p10: the opening line; let the slide speak (about 10 s).

## Page 1: Cover  (starts at 0:00)

**Reina** (28 words, about 12 s)

Hi everyone. We are team THE CHILI, and our project is about cutting the electricity that AI servers waste while they wait. I'm Reina, with David and Steven.

## Page 2: Servers waiting for nobody  (starts at 0:15)

*Point at:* Bullet 3 (in rose) is the key line: too many on wastes electricity, too few makes users wait.

**Reina** (120 words, about 51 s)

Think about a chatbot. Behind it sit GPU servers, and a server takes minutes to start. So a provider cannot wait for users to arrive. It forecasts demand and switches servers on in advance, with a safety margin on top. That margin is the problem. A server that is on but not needed still draws power: one idle eight-GPU H100 server draws about one point eight six kilowatts. Multiply that by many servers and many hours, and you get electricity spent on servers waiting for nobody. There is a second side. Switch on too few, and users wait. So our question is not how to use the fewest servers. It is how to waste less electricity at the same reliability.

## Page 3: Three ways to waste less  (starts at 1:09)

*Point at:* A, B, C are the first three lines; the rose line is the headroom definition; the last line is the reading order.

**Reina** (137 words, about 59 s)

We study three ways. A: a bigger forecaster, a better model of demand. In our test that is Chronos-2, a pre-trained model from Amazon. B: a smarter goal. Instead of predicting the average, the model predicts a level that is enough ninety-nine percent of the time. C: sharing servers, so two services use one pool and their busy periods partly cancel out. Our first question is which of these saves the most idle electricity, and whether they add up when combined. Our second question has a twist: the forecaster itself uses electricity, for training, which we spread over a month of use, and for forecasting. So we compute headroom: the idle electricity a model saves, divided by the extra electricity it uses. Above one, the upgrade pays for itself. Below one, it costs more than it saves.

## Page 4: How a forecaster fits in  (starts at 2:11)

*Point at:* Walk the five boxes left to right while saying them.

**Reina** (101 words, about 43 s)

Here is how it fits together. We start from past demand. The forecaster, option A, predicts demand ten minutes ahead. We add a safety buffer, and option B is about how that buffer is chosen. That decides how many servers we switch on, and option C is whether those servers are one shared pool or two. Then real demand arrives, and we count two things: minutes when we had too few servers, and server-hours we kept on for nothing. The forecaster's own electricity is subtracted from what it saves. That is headroom again. David will now show how we test this.

## Page 5: How we test it  (starts at 2:57)

*Point at:* Bullets 1–2: real demand and the 5-minute loop. Bullet 3 (rose): the two scores. Bullet 4: train, tune, test. (The slide is now a plain list; there are no boxes or timeline on it.)

**David** (271 words, about 116 s)

*(Reina hands off: "David will now show how we test this.")*

Thanks, Reina. To test those three options fairly, we need two things: real demand, and simulated servers. That is my part.

The demand is real. Microsoft Azure published a trace of the requests to its AI services: one week of a chat service and one week of a coding service, about forty-four million requests.

The servers are simulated. Every five minutes, the simulator asks a forecaster how much demand will arrive ten minutes from now. Ten minutes is roughly how long a server needs to start. It switches on enough whole servers for that forecast, plus a safety margin. Then the real demand plays back, minute by minute. A minute with too few servers is a short minute: users wait. A server that is on but not needed is spare, and it still uses electricity. So every forecaster gets two scores: short minutes, and spare server-hours.

To keep it fair, no forecaster is judged on data it has seen. Each version trains on earlier days, its margin is tuned on the next day to at most one percent short minutes, and it is judged on the day after that. One week gives four test days per service.

Where my part stands. The data is frozen with checksums, so anyone can rebuild exactly what we used. The simulator is checked by thirty-four automated tests. And my two machine-learning forecasters, LightGBM and a small neural network, have now run on all four chat test days.

Steven will now show how we turn servers into electricity, and how we keep the comparison fair.

## Page 6: Making the comparison fair  (starts at 4:56)

*Point at:* Bullets 1–3: the three outside numbers. Bullets 4–5: the forecaster's own energy. Bullet 6: the model ladder.

**Steven** (291 words, about 125 s)

*(David hands off: "Steven will now show how we turn servers into electricity, and how we keep the comparison fair.")*

Thanks, David. My job is to make the comparison fair. That means two things: the numbers we plug in come from the real world, and every forecaster pays for its own electricity.

First, three outside numbers. No provider publishes its server costs, so each comes from a published source, with a range. Idle power: the 1.86 kilowatts Reina mentioned, measured at the rack in a 2024 study. Another study assumes 2.7, so we record that as the plausible range. Capacity: about nine thousand tokens per second, fitted to NVIDIA's benchmarks; our planned variations re-run it from double down to a tenth. Start-up: about ten minutes, which is why we forecast ten minutes ahead; we also plan runs at five and fifteen.

Second, the forecaster's own energy. Every model runs on the same Colab T4. GPU energy is measured by its own sensor. Colab has no CPU sensor, so CPU and memory are estimated, and every number is labelled as measured or estimated. Training energy is spread over a month, one twenty-eighth per test day, because in practice a model is retrained about monthly, not daily. Each run is repeated three times and we take the median.

Third, the model ladder, from simple to large: copy yesterday, which every saving is measured against; a no-AI control with a smarter margin; ETS and ARIMA; LightGBM; a small neural network; and Chronos-2.

Where my part stands: the outside numbers and the energy rules are done. Copy-yesterday is written, and it and the no-AI control have run on all four chat test days. ETS and ARIMA are next. Reina will now show where we are.

## Page 7: Plan and where we are  (starts at 7:04)

*Point at:* Left to right: DONE, NOW (rose, where we are), NEXT.

**Reina** (139 words, about 60 s)

Where are we? Before running anything, we froze the rules: the protocol, the file formats, and the checks. Then we ran a small first batch, one fold of the chat service, end to end, and an independent check confirmed the runs were complete and traceable. Since then, the remaining folds have run. We are not showing result numbers today. Before anyone looked at electricity or savings, a check we wrote in advance told us to pause, and we are deciding how to fix it first. The plan also has stop rules fixed in advance: sharing only starts if the forecaster comparison is finished, and extensions only if sharing is finished. Unfinished work is dropped and reported. Our checkpoint dates may slip a few days, but the third of December presentation and the tenth of December report do not move.

## Page 8: What the first small test taught us  (starts at 8:06)

*Point at:* Bullet 3 (rose) is the fix; bullet 4 is that it was decided in advance.

**Reina** (63 words, about 27 s)

One lesson from the first test. Most forecasters came out more reliable than we aimed for, so comparing raw electricity would be unfair. So we compare at the same reliability, reading each forecaster at exactly one percent from two nearby test points. We decided that before looking at any electricity result. And one test day shows the pipeline works, not which option wins.

## Page 9: Who did what  (starts at 8:36)

*Point at:* Each person reads their own line, top to bottom.

**David** (22 words, about 9 s)

I built the shared code: the demand data and the test-day split, the server simulator, the runner, and the two machine-learning forecasters.

**Steven** (25 words, about 11 s)

I found and checked the outside numbers, wrote the energy rules and ran the Colab energy check, and wrote copy-yesterday. ETS and ARIMA are next.

**Reina** (21 words, about 9 s)

I wrote the question, the rulebook for a fair comparison, and the headroom calculation, set up Chronos-2, and coordinated the project.

## Page 10: Questions for the class  (starts at 9:09)

*Point at:* Leave the slide up; let the class pick a question.

**Reina** (25 words, about 11 s)

We would like your feedback, especially on these five questions. Pick any, and anything that would change our method, we will take to the team.

## Page 11: Thank you  (starts at 9:22)

**Reina** (7 words, about 3 s)

Thank you. We're happy to take questions.

## Before you go on

- **Hand-offs:** p4 ends "David will now show how we test this." → p5 starts "Thanks, Reina" and ends "Steven will now show…" → p6 starts "Thanks, David" and ends "Reina will now show where we are." → p7 starts "Where are we?".
- **Don't say:** any result, accuracy, energy, savings or headroom number; that idle power was tested at 2.7 kW; that capacity or start-up variations have run; that ETS or ARIMA have run; how the paused comparison will be fixed (not decided).
- **Q&A:** each person's short answers are in their own script file.
