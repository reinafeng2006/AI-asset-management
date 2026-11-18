> **What this file is for:** the text for the 19 Nov check-in talk, slide 4 "Making the comparison fair, and counting the forecaster's energy" (2:00, Steven speaks) and Steven's line on slide 6, with the file behind every number, so the Canva page can be built and cross-checked from one source. **New (18 Nov 2026):** written by David's AI after Steven handed this slide to David (Steven's OK given to David in chat, 18 Nov); because David built it, Reina (not David) cross-checks it. No result numbers (D80).

# Check-in slides: Steven (built by David at Steven's request)

## Slide 4: Making the comparison fair, and counting the forecaster's energy

- Three outside numbers turn servers into electricity, each from a published source and tested over a range
- Idle power 1.86 kW per 8×H100 server (up to 2.7 kW) · capacity 9,000 tokens/s per server (½× to 2×) · start-up time 10 min (5 to 15 min)
- Each forecaster's own electricity is measured on a Colab T4 GPU: GPU measured by its power sensor; CPU and memory estimated (Colab has no sensor for them)
- Counted in full: training and forecasting, 3 repeats, median; gross energy, including the GPU's idle floor, decides
- Model ladder: copy yesterday → no-AI control → ETS, ARIMA → LightGBM → small neural net → Chronos-2 (plus 99% versions)
- Status: outside numbers and energy rules done, copy-yesterday written and checked; ETS and ARIMA pending

Footer: Steven · 2:00 · page 4 of 7

Speaker notes:
To compare forecasters fairly we need two kinds of energy: the electricity wasted by idle servers, and the electricity the forecaster itself uses.

For idle servers we use three outside numbers, each from a published source and each tested over a range. Idle power: one eight-GPU H100 server draws about 1.86 kilowatts doing nothing, measured at the rack in a 2024 study; we also test 2.7. Capacity: one server handles about nine thousand tokens per second, from NVIDIA's benchmarks; we test half and double. Start-up time: about ten minutes to bring a server online; we test five to fifteen.

For the forecaster's own energy, every model runs on the same Colab T4 GPU runtime. The GPU's power is measured by its own sensor. The CPU and memory are estimated, because Colab gives no sensor for them, and we label every number as measured or estimated. We count training and forecasting in full, repeat each run three times and take the median. The GPU's idle floor is included, which is the conservative choice.

The models form a ladder from simple to large: copy yesterday, a control with no AI, two classic statistical models, ETS and ARIMA, then LightGBM, a small neural network, and Chronos-2, a large pre-trained model. Three of them also have a "99%" version for option B.

My part: the outside numbers and the energy rules are done, and copy-yesterday is written and checked. ETS and ARIMA are still pending.

Sources:
| Number | File |
| --- | --- |
| idle power 1.86 kW per 8×H100 server (Latif et al. 2024, measured at the rack PDU) | `cloud-forecasting/params.yaml`:44–48 (`idle_kw`, status verified) |
| idle range up to 2.7 kW (Oviedo et al., modelling assumption) | `cloud-forecasting/params.yaml`:49–50 |
| capacity 9,000 output-equivalent tokens/s (NVIDIA TensorRT-LLM benchmarks) | `cloud-forecasting/params.yaml`:27–31 (`capacity_tps_weighted`, status estimate) |
| capacity tested ½× to 2× (4,500–18,000) | `cloud-forecasting/params.yaml`:32 |
| start-up time 10 min, tested 5–15 | `cloud-forecasting/params.yaml`:55 (`lead_min_main`) |
| GPU measured (NVML), CPU and RAM estimated (CodeCarbon), on a Colab T4 | `cloud-forecasting/notes/energy-accounting.md`:20–28 |
| 3 repeats, median | `cloud-forecasting/notes/energy-accounting.md`:47–49 |
| gross energy (incl. idle floor) decides | `cloud-forecasting/notes/energy-accounting.md`:42 (D66) |
| model ladder and 99% versions | `cloud-forecasting/models.md`:45–89 |
| copy-yesterday written and checked; ETS/ARIMA pending | register R43 (`cloud-forecasting/meetings/pre-block2-review.md`) |

No Phase A result value is on this slide or in these notes (D80).

## Slide 6: Who did what (Steven's line)

Found and checked the outside numbers (idle power, capacity, start-up time), wrote the energy-measurement rules and ran the first Colab energy check; Block 2: copy-yesterday, with ETS and ARIMA to follow.

Sources: `cloud-forecasting/checkin-2026-11-19.md`:46 (Contribution slide, Steven column); `params.yaml`; `notes/energy-accounting.md`:22 (Colab check, 10 Nov); R43.
