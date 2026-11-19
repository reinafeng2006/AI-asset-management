> **What this file is for:** David's spoken script for the 19 Nov check-in (his page and his line only), timed at 140 words per minute like Reina's, with hand-offs, what to cut if time runs short, every number he says with its file, and short answers to likely questions. **New (19 Nov 2026, David's AI):** written against the 11-page Canva deck (his page is now page 5, after Reina's pipeline diagram on page 4, so the script does not repeat the pipeline); the status now says his forecasters ran on all four chat test days (Phase A and B), with no result numbers (D80).

# David's check-in script (19 Nov)

## Page 5: How we test it  (target 2:00, about 280 words; this text 277 words, about 1:59)

*(Reina hands off: "David will now show how we test this.")*

Thanks, Reina. To test those three options fairly, we need two things: real demand, and simulated servers. That is my part.

The demand is real. Microsoft Azure published a trace of the requests to its AI services: one week of a chat service and one week of a coding service, about forty-four million requests. We count demand in tokens, weighting input and output tokens by how much work each one costs.

The servers are simulated. Every five minutes, the simulator asks a forecaster how much demand will arrive ten minutes from now. Ten minutes is roughly how long a server needs to start. It switches on enough whole servers for that forecast, plus a safety margin. Then the real demand plays back, minute by minute. A minute with too few servers is a short minute: users wait. A server that is on but not needed is spare, and it still uses electricity. So every forecaster gets two scores: short minutes, and spare server-hours.

To keep it fair, no forecaster is judged on data it has seen. Each version trains on earlier days, its margin is tuned on the next day to at most one percent short minutes, and it is judged on the day after that. One week gives four test days per service.

Where my part stands. The data is frozen with checksums, so anyone can rebuild exactly what we used. The simulator is checked by thirty-four automated tests. And my two machine-learning forecasters, LightGBM and a small neural network, have now run on all four chat test days.

Steven will now show how we turn servers into electricity, and how we keep the comparison fair.

## Page 9: Who did what (your line only)  (target 0:10; this text 22 words, about 9 s)

I built the shared code: the demand data and the test-day split, the server simulator, the runner, and the two machine-learning forecasters.

**Total: about 299 words, about 2:08 at 140 words per minute** (page 5 alone is just under 2:00). If you run long in rehearsal, use the cuts below; do not add words.

## Pace and hand-offs

- **Before you:** Reina's page 4 (the pipeline diagram) ends with "David will now show how we test this." Start with "Thanks, Reina."
- **After you:** Steven's page 6. Your last sentence hands over to him.
- **Point at the slide**, not the screen behind you: the five boxes at the bottom are the "simulated servers" paragraph; the timeline under them is the "to keep it fair" paragraph.
- **Don't say** "next, I run them on the remaining days" (the old notes): those runs are done. **Don't give** any result, accuracy or energy number, and don't explain the pause on the matched comparison: Reina covers the status on page 7.

## If time runs short (cut in this order)

1. Drop "We count demand in tokens, weighting input and output tokens by how much work each one costs." (about 6 s)
2. Drop "Ten minutes is roughly how long a server needs to start." (about 4 s)
3. Drop "so anyone can rebuild exactly what we used." (about 3 s)

## Every number you say, and its file

| You say | File |
| --- | --- |
| one week each, chat and coding | `cloud-forecasting/data/README.md`:20–24 |
| about forty-four million requests (27,303,999 + 16,803,695) | `cloud-forecasting/data/README.md`:28 |
| every five minutes | `cloud-forecasting/src/simulator.py`:91 (capacity × 300 s per interval) |
| ten minutes ahead / about the start-up time | `cloud-forecasting/params.yaml`:55 (`lead_min_main: 10`, range 5–15) |
| at most one percent short minutes | `cloud-forecasting/params.yaml`:56 (`shortage_target: 0.01`) |
| four test days per service | `cloud-forecasting/data/README.md`:97 (chat 15–18 May, coding 13–16 May) |
| thirty-four automated tests | re-counted 19 Nov on `claude/epic-curie-tkkfp5`: `test_simulator` 32 + `test_independent_simulator` 2, all pass |
| ran on all four chat test days | `cloud-forecasting/results/phase-a-note.md` (fold 1); Phase B merge `3e7156d` (folds 2–4); status only, no values |

## Likely questions for you (short answers)

- **"Why simulate instead of using real servers?"** We can't switch real GPU servers on and off for a week. The simulator replays real demand against each forecaster under exactly the same rules, so the only thing that differs is the forecaster.
- **"Isn't the fleet tiny?"** Yes: the chat service needs only a handful of servers, so rounding up to whole servers matters. It's one of our questions to you on the last slide.
- **"Only four test days: is that enough?"** Each Azure trace is one week. We make no significance claims: a win must hold in total and on at least three of four days. A longer trace (BurstGPT, about four months) is the planned second test case (D88).
- **"Could the forecaster see the test day?"** No. It trains only on earlier days, the margin is tuned on a separate day, and tests check that changing future data does not change any forecast (`src/tests/test_ml.py`, `test_stat.py`).
- **"Why weight tokens?"** Output tokens cost far more work than input tokens, so a plain count would misstate how busy a server is. An input token counts as 0.47 of an output token, estimated from NVIDIA's benchmark results (`params.yaml` `w`, tested 0.44–0.83; D52).
- **"What did Colab disconnects do to the runs?"** The runner checkpoints after every group, and a disconnect means re-running only the missing versions with the same command; Phase A had one such resume, recorded in `results/phase-a-note.md`.
