> **What this file is for:** Steven's spoken script for the 19 Nov check-in (his page and his line only), timed at 140 words per minute like David's and Reina's, with hand-offs, what to cut if time runs short, every number he says with its file, and short answers to likely questions. **New (18 Nov 2026, Steven's AI):** written against the 11-page Canva deck (his page is page 6, "Making the comparison fair", after David's page 5); the status says copy-yesterday and the no-AI control ran on chat folds 2–4 in Phase B, with no result numbers (D80); training energy follows D87 (÷ 28). **New (18 Nov, after David's AI cross-check `f7e05aa`):** idle power is described as a recorded range, not a tested one (no planned variation re-runs it, `protocol.md` §3 item 9); the "ranking flips" sentence is removed (no protocol rule); capacity and start-up are described as planned variations (Block 3, not yet run); the control is described as run, not written by Steven (its margin shape is David's, interfaces §6); line references cite `claude/epic-curie-tkkfp5`.

# Steven's check-in script (19 Nov)

## Page 6: Making the comparison fair  (target 2:00, about 280 words; this text 271 words, about 1:56)

*(David hands off: "Steven will now show how we turn servers into electricity, and how we keep the comparison fair.")*

Thanks, David. My job is to make the comparison fair. That means two things: the numbers we plug in come from the real world, and every forecaster pays for its own electricity.

First, three outside numbers. No provider publishes its server costs, so each comes from a published source, with a range. Idle power: the 1.86 kilowatts Reina mentioned, measured at the rack in a 2024 study. Another study assumes 2.7, so we record that as the plausible range. Capacity: about nine thousand tokens per second, fitted to NVIDIA's benchmarks; our planned variations re-run it from double down to a tenth. Start-up: about ten minutes, which is why we forecast ten minutes ahead; we also plan runs at five and fifteen.

Second, the forecaster's own energy. Every model runs on the same Colab T4. GPU energy is measured by its own sensor. Colab has no CPU sensor, so CPU and memory are estimated, and every number is labelled as measured or estimated. Training energy is spread over a month, one twenty-eighth per test day, because in practice a model is retrained about monthly, not daily. Each run is repeated three times and we take the median.

Third, the model ladder, from simple to large: copy yesterday, which every saving is measured against; a no-AI control with a smarter margin; ETS and ARIMA; LightGBM; a small neural network; and Chronos-2.

Where my part stands: the outside numbers and the energy rules are done. Copy-yesterday is written, and it and the no-AI control have run on all four chat test days. ETS and ARIMA are next. Reina will now show where we are.

## Page 9: Who did what (your line only)  (target 0:10; this text 25 words, about 11 s)

I found and checked the outside numbers, wrote the energy rules and ran the Colab energy check, and wrote copy-yesterday. ETS and ARIMA are next.

**Total: about 296 words, about 2:07 at 140 words per minute** (page 6 alone is just under 2:00). If you run long in rehearsal, use the cuts below; do not add words.

## Pace and hand-offs

- **Before you:** David's page 5 ends with "Steven will now show how we turn servers into electricity, and how we keep the comparison fair." Start with "Thanks, David."
- **After you:** Reina's page 7 (plan and where we are). Your last sentence hands over to her.
- **Point at the slide:** bullets 1–3 are the "three outside numbers" paragraph, bullets 4–5 the "forecaster's own energy" paragraph, bullet 6 the ladder.
- **Don't give** any result, accuracy, energy or headroom number, including the Chronos-2 trial's forecasting energy (feasibility output, not for slides). **Don't explain** the pause on the matched comparison: Reina covers the status on page 7.
- **Don't say** ETS/ARIMA have run: they are not written yet (`src/models/stat.py` registers only `naive_yday`).
- **Don't say** idle power is "tested" or re-run at 2.7 kW, or that capacity and start-up variations have run: idle power is a recorded range only, and the capacity and lead-time variations are planned for Block 3 (`protocol.md` §3 item 9). The Canva page 6 bullets still say "tested"; see "Slide text" below.

## If time runs short (cut in this order)

1. Drop "which is why we forecast ten minutes ahead" (about 2 s; David's p5 already says it)
2. Drop "because in practice a model is retrained about monthly, not daily." (about 4 s)
3. Drop "Another study assumes 2.7, so we record that as the plausible range." (about 5 s)

## Every number you say, and its file

| You say | File |
| --- | --- |
| about 1.86 kilowatts idle, measured at the rack, 2024 study | `cloud-forecasting/params.yaml`:44–48 (`idle_kw`, Latif et al. 2024, arXiv 2412.08602, Table 1) |
| another study assumes 2.7, recorded as the plausible range | `cloud-forecasting/params.yaml`:49–50 (range [1.86, 2.7]; Oviedo et al., arXiv 2509.20241, an assumption, not a measurement); not a planned variation (`protocol.md` §3 item 9) |
| about nine thousand tokens per second, NVIDIA benchmarks | `cloud-forecasting/params.yaml`:27–31 (`capacity_tps_weighted: 9000` = 13,800 × 0.65 latency factor) |
| planned variations re-run capacity from double down to a tenth | `cloud-forecasting/protocol.md` §3 item 9 (grid ×2, ×1, ½, ¼, 1/10, margin re-tuned at each; D52); `params.yaml`:32 records [4500, 18000] |
| about ten minutes start-up; planned runs at five and fifteen | `cloud-forecasting/params.yaml`:55 (`lead_min_main: 10`, range 5–15); `protocol.md` §3 item 9 (re-forecast at 5 and 15 min) |
| GPU measured, CPU and memory estimated | `cloud-forecasting/notes/energy-accounting.md`:22–28 (NVML measured; CodeCarbon estimated; no RAPL on Colab, confirmed 10 Nov) |
| training spread over a month, one twenty-eighth per test day | D87 (18 Nov); `notes/energy-accounting.md` §1 |
| three repeats, median | `cloud-forecasting/notes/energy-accounting.md` §4 |
| copy-yesterday and the control have run on all four chat test days | fold 1: `results/phase-a-note.md`; folds 2–4: `steven/phase-b` commits `c756439`, `843fa01`, `4eee5e8` (D79), merged into `results/runs.csv` on `claude/epic-curie-tkkfp5`; status only, no values |

## Likely questions for you (short answers)

- **"Where do your hardware numbers come from, and what if they're wrong?"** Published sources, listed in `params.yaml`, each labelled as an estimate. Capacity and start-up time are re-run as planned variations. Idle power is recorded with its range, not re-run.
- **"Why not re-run idle power at 2.7 kW?"** It isn't in the plan. Idle electricity is spare server-hours × idle power, so a higher value scales every version's idle saving by the same factor (about 1.45×) while the forecaster's own energy stays the same. Whether to report that is a team decision; we'd take it as a suggestion.
- **"Is the CPU energy measured?"** No. Colab has no CPU sensor, so CPU and memory are estimated with CodeCarbon and labelled as such; only the GPU is measured.
- **"Isn't a Colab T4 unrealistic next to H100 servers?"** Yes, it's cheaper hardware, so it is a stand-in for the forecaster's cost, not the server's. It's one of our questions to you on page 10.
- **"Why spread training over 28 days?"** In practice a forecaster is retrained about monthly, not daily; a retraining-frequency study found 2–4 weeks keeps accuracy (Zanotti, arXiv 2505.00356). Chronos-2's pre-training is shared and not counted, and we say so.
- **"Why weighted tokens?"** A server spends time both reading input and writing output. Weighting input at 0.47 of an output token gives one capacity that fits chat, coding and the shared pool (D52).
- **"Why copy-yesterday as the baseline?"** It's what an operator could do with no model at all, so any saving we report is what forecasting adds.
- **"Why not scale idle power in the 'more efficient AI' variant?"** If both fell by the same factor, the ratio of saved to used electricity wouldn't change, so the variant would show nothing (D52, D-M3).

## Slide text (Canva page 6, Steven to edit by hand)

The page's bullets say "tested" for all three outside numbers, but none of those variations has run, and idle power is not planned to. Suggested wording:

- Idle power: 1.86 kW per 8×H100 server (range up to 2.7 kW)
- Capacity: 9,000 tokens/s per server (planned: ×2 down to 1/10)
- Start-up time: 10 min (planned: 5 and 15 min)

The training bullet already says "spread over a month (÷ 28)", so the cross-check's finding 2 ("Counted in full") is already fixed in design DAHbVFEzVsA.
