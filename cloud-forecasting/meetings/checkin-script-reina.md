> **What this file is for:** Reina's spoken script for the 19 Nov check-in (her pages only), timed at 140 words per minute, with the hand-off lines, the pages whose wording changed since 17 Nov, and what to cut if time runs short. **New (19 Nov, Reina's AI):** the plan page now says Phase B has run and that the matched comparison is paused by a pre-declared check (no result numbers, D80); the headroom page no longer says training happens every day (D87). **Also 19 Nov:** Q&A answers on why these three demand traces, on chat + coding versus chat + API, and on how the comparisons work (with a table of models per comparison). **Steven's cross-check (AI-61, D89):** the team is introduced once (cover only); page 4 says "demand ten minutes ahead"; page 7 says the independent check covered the runs; the Phase B sentence for page 8 is dropped (D80); the Q&A headroom example is labelled as made-up numbers; page 9 speaking order is David, Steven, then Reina with the summary.

# Reina's check-in script (19 Nov)

## Page 1: Cover  (target 0:10, about 23 words; this text 28 words, about 12 s)

Hi everyone. We are team THE CHILI, and our project is about cutting the electricity that AI servers waste while they wait. I'm Reina, with David and Steven.

## Page 2: The problem  (target 1:00, about 140 words; this text 121 words, about 52 s)

Think about a chatbot. Behind it sit GPU servers, and a server takes minutes to start. So a provider cannot wait for users to arrive. It forecasts demand and switches servers on in advance, with a safety margin on top. That margin is the problem. A server that is on but not needed still draws power: one idle eight-GPU H100 server draws about one point eight six kilowatts. Multiply that by many servers and many hours, and you get electricity spent on servers waiting for nobody. There is a second side. Switch on too few, and users wait. So our question is not how to use the fewest servers. It is how to waste less electricity at the same reliability.

## Page 3: Three ways to waste less, and headroom  (target 1:00, about 140 words; this text 137 words, about 59 s)

We study three ways. A: a bigger forecaster, a better model of demand. In our test that is Chronos-2, a pre-trained model from Amazon. B: a smarter goal. Instead of predicting the average, the model predicts a level that is enough ninety-nine percent of the time. C: sharing servers, so two services use one pool and their busy periods partly cancel out. Our first question is which of these saves the most idle electricity, and whether they add up when combined. Our second question has a twist: the forecaster itself uses electricity, for training, which we spread over a month of use, and for forecasting. So we compute headroom: the idle electricity a model saves, divided by the extra electricity it uses. Above one, the upgrade pays for itself. Below one, it costs more than it saves.

## Page 4: How a forecaster fits in  (target 0:45, about 105 words; this text 101 words, about 43 s)

Here is how it fits together. We start from past demand. The forecaster, option A, predicts demand ten minutes ahead. We add a safety buffer, and option B is about how that buffer is chosen. That decides how many servers we switch on, and option C is whether those servers are one shared pool or two. Then real demand arrives, and we count two things: minutes when we had too few servers, and server-hours we kept on for nothing. The forecaster's own electricity is subtracted from what it saves. That is headroom again. David will now show how we test this.

## Page 7: Plan and where we are  (target 1:00; this text 87 words, about 37 s)

Where are we? Before running anything, we fixed the rules: the protocol, the file formats, and the checks. Then we ran a small first batch, one fold of the chat service, end to end, and an independent check confirmed the runs were complete and traceable. Since then, the remaining folds have run. We are not showing result numbers today. Before anyone looked at electricity or savings, a check we wrote in advance told us to pause, and we are fixing that first, so every comparison stays fair.

## Page 8: What the first small test taught us  (target 0:30, about 70 words; this text 63 words, about 27 s)

One lesson from the first test. Most forecasters came out more reliable than we aimed for, so comparing raw electricity would be unfair. So we compare at the same reliability, reading each forecaster at exactly one percent from two nearby test points. We decided that before looking at any electricity result. And one test day shows the pipeline works, not which option wins.

## Page 9: Who did what (your line only)  (target 0:10, about 30 words; this text 21 words, about 9 s)

I wrote the question, the rulebook for a fair comparison, and the headroom calculation, set up Chronos-2, and coordinated the project.

*Speaking order on this page: David, then Steven, then you last. No closing summary sentence: it repeated the three lines and the talk was about 16 s over (dropped 19 Nov, Reina).*

## Page 10: Questions for the class (opening)  (target 0:10, about 25 words; this text 25 words, about 11 s)

We would like your feedback, especially on these five questions. Pick any, and anything that would change our method, we will take to the team.

## Page 11: Thank you  (target 0:05, about 10 words; this text 7 words, about 3 s)

Thank you. We're happy to take questions.

**Total: 589 words, about 4.2 minutes at 140 words per minute.** David and Steven speak about 2:00 each (pages 5 and 6), the page 9 line is only yours, and the whole talk is 10 minutes.

## Pace and hand-offs

- Pages are numbered as in the 11-page deck saved in Canva on 17 Nov (`checkin-slides-reina.md`, "Deck order and timing"). If your deck numbers differ, follow the page names. Pages 4 and 8 (the diagram and the test lesson) are assumed to be yours; if David or Steven read them, drop them from your time.
- After page 4 you hand off to David ("David will now show how we test this"). Steven follows David. You pick up again at page 7, so start with "Where are we?".
- At 140 words per minute your script is about 4.2 minutes, so you have roughly 50 seconds of slack on top of the planned 5 minutes. Do not add words; pauses at slide changes will use it.

## If time runs short (cut in this order)

1. On page 4, drop "We add a safety buffer, and option B is about how that buffer is chosen." and keep the rest: saves about 6 s.
2. On page 10, drop the opening line and let the slide speak: saves about 10 s.

## What changed since the 17 Nov notes (so you do not say the old version)

- **Page 7 (status):** Phase B has run; the matched comparison is paused by a pre-declared check (contract C3, decisions-waiting #36). No counts, no energy or savings values, per D80 and because nobody has viewed them. Do not say that the team has decided how to fix it: it has not. If asked, the answer is: "Our rule says that if too few forecasters can be compared at the same reliability, we stop and decide how to fix it before looking at any electricity results."
- **Page 3:** the old notes said the forecaster trains "every day". D87 (18 Nov) changed this to training spread over a month, so the script says so. Check that the Canva page text and speaker notes do not still say "training every day".
- **Page 8:** the old text only described the first test. It still holds. Do not add the Phase B finding (that some test days were harder than their tuning days): it describes a Phase B observation, which D80 keeps off the slides (decided 19 Nov, AI-61, D89).

## Likely questions on your pages (short answers)

- **Why no results?** The first approved comparison is not complete, and our own fairness check paused it. We would rather say that than show a number we cannot defend.
- **Why a ratio for headroom, not a difference?** The difference decides the winner; the ratio shows how safe the win is (with made-up numbers: a saving of 60 against 540 kWh, and one of 57 against 3 kWh, are very different wins). See the alignment guide, Appendix C.
- **Why 28 days for training?** Forecasters are retrained about monthly in practice; a retail-forecasting study found 2 to 4 weeks keeps accuracy and recommends monthly. It is an anchor, not a proof (D87).
- **Why these three demand traces (Azure, BurstGPT, Alibaba)?** "They aren't a random sample of companies; we picked them for their different demand patterns. Azure is Microsoft's cloud platform. Our main test is Microsoft's Azure LLM trace: two of its LLM services, chat and coding, with token counts, so we can test sharing servers. But it's only one week. BurstGPT also runs on Azure, but it is a different service: ChatGPT and GPT-4 traffic over about four months, small, very bursty and mostly API calls. So it's our next test case, with many more test days. Alibaba is the only other company: its demand has a much weaker daily rhythm and bigger swings. We've looked at it but haven't tested on it. Other public traces, like Moonshot's Mooncake, cover only one hour, so there's no daily cycle to forecast." If asked "so two of the three are Microsoft?": "Yes. Azure and BurstGPT are both on Microsoft Azure but are different services with very different traffic. Alibaba is our check on another company, and so far we have only surveyed it." Names: Microsoft does not name the two services in its trace (only "Conversation" and "Code"; AzurePublicDataset page); don't say Copilot. BurstGPT is ChatGPT (GPT-3.5) and GPT-4; Alibaba's is Model Studio (Bailian). Background: the Azure trace is chat + coding, 1 week each, about 44 M requests (`data/README.md`); BurstGPT is ChatGPT (GPT-3.5) and GPT-4 served on Microsoft Azure (BurstGPT README, checked 19 Nov); we use files 1+2, 121 days and 5.29 M requests (D88), and the release has a further 110 days in file 3; about 89% API traffic and about 170× smaller than Azure chat (D88); Alibaba ServeGen is Model Studio, 14 days, time of day explains 8% of the variation against 29% for Azure chat and 61% for coding (`background/other-traces.md`, a first look, not independently checked).
- **What is the difference between "chat + coding" and "chat + API"?** "Azure's trace is split by what the service does: a chat service and a coding service. BurstGPT is split by how people call the model: people chatting in a chat window, or software calling it through the API." Background:
  - *Chat* (Azure and BurstGPT): people typing into a chatbot. Each request re-sends the conversation, so inputs are long and answers medium (Azure chat: about 1,630 input tokens per 106 output). Follows waking hours; time of day explains 29% of the variation, peaks 1.8× the average.
  - *Coding* (Azure): programmers using an AI coding assistant. A big chunk of code in, a few lines out (about 2,500 input tokens per 23 output). Follows working hours most strongly: time of day explains 61%, peaks 3.2× the average.
  - *API* (about 89% of BurstGPT): software, not a person (apps, back-end services, batch jobs). Not tied to human routines and very spiky.
  - So: chat and coding are human-facing and fairly predictable; API traffic is machine-driven and harder to forecast, which is why BurstGPT is a useful second test.
  - Sources: `params.yaml` (token ratios), `background/other-traces.md` (time-of-day shares, peaks; a first look), D88 (API share, from the 6 Nov data check, not independently re-checked). Don't name products (Microsoft does not; not Copilot).
- **Do you compare horizontally and vertically?** "Yes. Within each option we change one thing at a time against the same baseline; then we put all three options on one scale, net electricity saved against copy yesterday, so they can be compared directly and combined." Background:
  1. *Within each option* (does it save electricity?): A goes up the model ladder; B compares each model with its own 99% twin (only the goal changes); C runs the same model on one shared pool against two separate fleets (only the fleet changes).
  2. *Across options* (which saves most?): all three as net electricity saved against copy yesterday (exact goal, separate fleets), compared on chat + coding, 15–16 May, the only days with a shared-pool run (D64).
  3. *Combinations* (do they add up?): every run is a cell of forecaster × goal × fleet (2 × 2 × 2); the table shows whether options together save more or less than their separate gains (descriptive only).
  - Every comparison: same reliability (read at exactly 1% short minutes), and a winner must win in total and on at least 3 of 4 test days (2 of 2 for the pool); otherwise "inconclusive".

  **Which models each comparison uses** (`models.md`; protocol §5 rule 4):

  | Comparison | Versions compared | Fleet | Test days |
  | --- | --- | --- | --- |
  | Baseline for everything | copy yesterday (`naive_yday`), expected-value goal | separate chat and coding | — |
  | A, within (bigger forecaster) | copy yesterday → ETS, ARIMA → LightGBM → neural net → Chronos-2, all expected-value; headline Chronos-2 against copy yesterday | separate | chat 15–18 May, coding 13–16 May |
  | B, within (smarter goal) | LightGBM against LightGBM 99%; neural net against neural net 99%; Chronos-2 against Chronos-2 99% | separate | same as A |
  | C, within (sharing servers) | the same model on the shared pool against chat + coding added together (the separate pair pays for two forecasters, the pool for one) | pool against separate | 15–16 May |
  | Across options | A = Chronos-2; B = 99% twin minus its expected-value version; C = pooled minus separate; all as net saving against copy yesterday | chat + coding | 15–16 May |
  | Combinations | forecaster × goal × fleet, 2 × 2 × 2 cells | both | 15–16 May |
  | No-AI control (not an option) | copy yesterday with an hour-of-day margin (`control_hod`) against copy yesterday | separate | same as A |

  ETS and ARIMA have no 99% twin, so they appear only in A; they are not written yet (Steven). Open detail, don't claim it: which two forecasters fill the 2 × 2 × 2 table is not spelled out in the protocol, and copy yesterday has no 99% twin.
- **Why only four test days?** Each Azure trace is one week. BurstGPT (about 121 days) is the planned second test case after this phase (D88).
