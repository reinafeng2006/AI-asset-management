> **What this file is for:** Reina's spoken script for the 19 Nov check-in (her pages only), timed at 140 words per minute, with the hand-off lines, the pages whose wording changed since 17 Nov, and what to cut if time runs short. **New (19 Nov, Reina's AI):** the plan page now says Phase B has run and that the matched comparison is paused by a pre-declared check (no result numbers, D80); the headroom page no longer says training happens every day (D87). **Also 19 Nov (Steven's cross-check, AI-59):** the team is introduced once (cover only); page 4 says "demand ten minutes ahead"; page 7 says the independent check covered the runs; the Phase B sentence for page 8 is dropped (D80); the Q&A headroom example is labelled as made-up numbers; page 9 speaking order is David, Steven, then Reina with the summary.

# Reina's check-in script (19 Nov)

## Page 1: Cover  (target 0:10, about 23 words; this text 28 words, about 12 s)

Hi everyone. We are team THE CHILI, and our project is about cutting the electricity that AI servers waste while they wait. I'm Reina, with David and Steven.

## Page 2: The problem  (target 1:00, about 140 words; this text 121 words, about 52 s)

Think about a chatbot. Behind it sit GPU servers, and a server takes minutes to start. So a provider cannot wait for users to arrive. It forecasts demand and switches servers on in advance, with a safety margin on top. That margin is the problem. A server that is on but not needed still draws power: one idle eight-GPU H100 server draws about one point eight six kilowatts. Multiply that by many servers and many hours, and you get electricity spent on servers waiting for nobody. There is a second side. Switch on too few, and users wait. So our question is not how to use the fewest servers. It is how to waste less electricity at the same reliability.

## Page 3: Three ways to waste less, and headroom  (target 1:00, about 140 words; this text 137 words, about 59 s)

We study three ways. A: a bigger forecaster, a better model of demand. In our test that is Chronos-2, a pre-trained model from Amazon. B: a smarter goal. Instead of predicting the average, the model predicts a level that is enough ninety-nine percent of the time. C: sharing servers, so two services use one pool and their busy periods partly cancel out. Our first question is which of these saves the most idle electricity, and whether they add up when combined. Our second question has a twist: the forecaster itself uses electricity, for training, which we spread over a month of use, and for forecasting. So we compute headroom: the idle electricity a model saves, divided by the extra electricity it uses. Above one, the upgrade pays for itself. Below one, it costs more than it saves.

## Page 4: How a forecaster fits in  (target 0:45, about 105 words; this text 101 words, about 43 s)

Here is how it fits together. We start from past demand. The forecaster, option A, predicts demand ten minutes ahead. We add a safety buffer, and option B is about how that buffer is chosen. That decides how many servers we switch on, and option C is whether those servers are one shared pool or two. Then real demand arrives, and we count two things: minutes when we had too few servers, and server-hours we kept on for nothing. The forecaster's own electricity is subtracted from what it saves. That is headroom again. David will now show how we test this.

## Page 7: Plan and where we are  (target 1:00, about 140 words; this text 139 words, about 60 s)

Where are we? Before running anything, we froze the rules: the protocol, the file formats, and the checks. Then we ran a small first batch, one fold of the chat service, end to end, and an independent check confirmed the runs were complete and traceable. Since then, the remaining folds have run. We are not showing result numbers today. Before anyone looked at electricity or savings, a check we wrote in advance told us to pause, and we are deciding how to fix it first. The plan also has stop rules fixed in advance: sharing only starts if the forecaster comparison is finished, and extensions only if sharing is finished. Unfinished work is dropped and reported. Our checkpoint dates may slip a few days, but the third of December presentation and the tenth of December report do not move.

## Page 8: What the first small test taught us  (target 0:30, about 70 words; this text 63 words, about 27 s)

One lesson from the first test. Most forecasters came out more reliable than we aimed for, so comparing raw electricity would be unfair. So we compare at the same reliability, reading each forecaster at exactly one percent from two nearby test points. We decided that before looking at any electricity result. And one test day shows the pipeline works, not which option wins.

## Page 9: Who did what (your line only)  (target 0:10, about 30 words; this text 21 words, about 9 s)

I wrote the question, the rulebook for a fair comparison, and the headroom calculation, set up Chronos-2, and coordinated the project.

*Speaking order on this page: David, then Steven, then you last. After your line, close with the summary sentence saved on 17 Nov (`checkin-slides-reina.md`:87): "We split the work by strength: David built the test, Steven tied it to real-world numbers and energy, and Reina wrote the rules we compare by and coordinated the project." (about 25 words, 11 s, which uses most of the slack.)*

## Page 10: Questions for the class (opening)  (target 0:10, about 25 words; this text 25 words, about 11 s)

We would like your feedback, especially on these five questions. Pick any, and anything that would change our method, we will take to the team.

## Page 11: Thank you  (target 0:05, about 10 words; this text 7 words, about 3 s)

Thank you. We're happy to take questions.

**Total: 642 words, about 4.6 minutes at 140 words per minute.** David and Steven speak about 2:00 each (pages 5 and 6), the page 9 line is only yours, and the whole talk is 10 minutes.

## Pace and hand-offs

- Pages are numbered as in the 11-page deck saved in Canva on 17 Nov (`checkin-slides-reina.md`, "Deck order and timing"). If your deck numbers differ, follow the page names. Pages 4 and 8 (the diagram and the test lesson) are assumed to be yours; if David or Steven read them, drop them from your time.
- After page 4 you hand off to David ("David will now show how we test this"). Steven follows David. You pick up again at page 7, so start with "Where are we?".
- At 140 words per minute your script is about 4.6 minutes, so you have roughly 25 seconds of slack on top of the planned 5 minutes. Do not add words; pauses at slide changes will use it.

## If time runs short (cut in this order)

1. On page 7, drop the sentence about stop rules (keep the dates sentence): saves about 15 s.
2. On page 4, drop "We add a safety buffer, and option B is about how that buffer is chosen." and keep the rest: saves about 6 s.
3. On page 10, drop the opening line and let the slide speak: saves about 10 s.

## What changed since the 17 Nov notes (so you do not say the old version)

- **Page 7 (status):** Phase B has run; the matched comparison is paused by a pre-declared check (contract C3, decisions-waiting #36). No counts, no energy or savings values, per D80 and because nobody has viewed them. Do not say that the team has decided how to fix it: it has not. If asked, the answer is: "Our rule says that if too few forecasters can be compared at the same reliability, we stop and decide how to fix it before looking at any electricity results."
- **Page 3:** the old notes said the forecaster trains "every day". D87 (18 Nov) changed this to training spread over a month, so the script says so. Check that the Canva page text and speaker notes do not still say "training every day".
- **Page 8:** the old text only described the first test. It still holds. Do not add the Phase B finding (that some test days were harder than their tuning days): it describes a Phase B observation, which D80 keeps off the slides (decided 19 Nov, AI-59).

## Likely questions on your pages (short answers)

- **Why no results?** The first approved comparison is not complete, and our own fairness check paused it. We would rather say that than show a number we cannot defend.
- **Why a ratio for headroom, not a difference?** The difference decides the winner; the ratio shows how safe the win is (with made-up numbers: a saving of 60 against 540 kWh, and one of 57 against 3 kWh, are very different wins). See the alignment guide, Appendix C.
- **Why 28 days for training?** Forecasters are retrained about monthly in practice; a retail-forecasting study found 2 to 4 weeks keeps accuracy and recommends monthly. It is an anchor, not a proof (D87).
- **Why only four test days?** Each Azure trace is one week. BurstGPT (about 121 days) is the planned second test case after this phase (D88).
