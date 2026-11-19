> **What this file is for:** Steven's own pre-meeting items for 18 Nov (Chicago): evidence for his ETS/ARIMA answer (R43 part 2), the exact commands for his Phase B CPU jobs, and his cross-check of Reina's Canva pages 1, 2, 5 and her page-6 line. **New:** slide 4 and Steven's page-6 line were already written and built in Canva by David's AI at Steven's request (`checkin-slides-steven.md` on `david/meeting-prep`, Reina cross-checks them), so this file holds no slide text and does not compete with that version.

# Steven's meeting prep (18 Nov)

**Rules followed:** no file in `results/` was opened for values (D70, D72, D78); decisions are Steven's, the AI only lays out options.

## Cross-check of Reina's pages 1, 2, 5 and her page-6 line (Canva "AI Check-In", read 18 Nov)

Every number and claim was compared with the file behind it.

| Page | Claim | File | Verdict |
| --- | --- | --- | --- |
| 1 | Idle eight-GPU H100 server about 1.86 kW | `params.yaml` `idle_kw` (Latif et al. 2024); `proposal.md` §1 | OK |
| 1 | Servers take minutes to start; switched on in advance plus a margin | `proposal.md` §1; `params.yaml` `lead_min_main` | OK |
| 2 | Options A, B (99% level), C; RQ1 and RQ2 | `proposal.md` §1 | OK |
| 2 | Headroom = saved ÷ extra, above 1 = worth it | `proposal.md` §2.3 item 4; `interfaces.md` §8 | OK |
| 2 | RQ1 "saves the most idle electricity" | `project/decisions.md` D61, `models.md` "How results are read" | **Optional fix:** since D61 the primary outcome is *net* saving (idle saved minus the forecaster's own electricity). Suggested: "RQ1: which option saves the most electricity, after the forecaster's own use, and do they add up?" |
| 5 | Rules fixed before any run; Phase A ran end to end, checked independently | `results/phase-a-note.md`; `project/decisions.md` D70, D77 | OK |
| 5 | Stop rule (Stage 3 only if Stage 2 done; extensions only if Stage 3 done; unfinished dropped and reported) | `protocol.md` §7 | OK; dates left out on purpose (D82; Reina's own note asks her to confirm that reading) |
| 5 | 3 Dec and 10 Dec fixed; gate dates may slip a few days | `project/decisions.md` D80, D82 | OK |
| 5 | No result numbers | D80 | OK: none on pages 1, 2, 5 |
| 6 | Reina: proposal, rulebook (protocol, interfaces, contract), Chronos-2, headroom; assembles the deck | `schedule.md` "Code and file owners" (Reina: `protocol.md`, `interfaces.md`, contract, `src/models/chronos.py`, `src/headroom.py`) | OK |

Post in the team chat: "Steven: pages 1, 2, 5 and Reina's line OK; one optional wording fix on page 2 RQ1 (net saving, D61)."

## ETS and ARIMA status (R43 part 2): evidence for Steven's yes / no / "yes if X"

- **What exists:** `src/models/stat.py` (62 lines) has only `naive_yday`; `VERSIONS = {"naive_yday": ...}` and `FIT = {}`. Tests in `src/tests/test_stat.py` check that `ets` and `arima` are *not* registered yet. `models.md` specifies the method (D52 season method: remove an hour-of-day profile from the training days, fit non-seasonal AutoETS and AutoARIMA, statsforecast 2.0.3, `forward()` to filter without refitting, `FIT`/`clear()` so training is timed separately).
- **What is missing:** all ETS/ARIMA code and tests, and one decision that is Steven's (R55, level 2): how the hour-of-day profile is built (mean or median; 24 hourly values or 288 five-minute slots) and that it is also removed from the observations passed to `forward()`.
- **Realistic effort:** about 2–3 hours of AI-assisted coding and tests once R55 is decided (the library's `forward()` behaviour was already confirmed in review R05), plus one relay batch for the non-author check (about 100–150k agent tokens, on David's or Reina's AI: the owner rule forbids Steven's AI from checking Steven's code). Then Colab CPU time for 4 folds × 3 series.
- **Who can check it:** David's or Reina's AI, as a verifier in a relay leg.
- **Options for Steven's answer:** "yes if R55 is decided today and David's or Reina's AI can verify by [day]"; or "no: Phase B runs without them; the status slide says pending".

## Phase B CPU jobs (naive_yday, control_hod): commands, not run

Not run by the AI. D79 (Phase B go: chat, folds 2–4, lead 10) is recorded in `project/decisions.md`; Steven confirms or objects, then runs these himself. `python -m src.runner --help` works (checked 18 Nov; options `--series --fold --lead --versions --repeats --capacity-scale --shortage-target --approval`). Every version runs on the same Colab T4 runtime, CPU versions included (D52, `notes/energy-accounting.md` §2); remove Colab's preinstalled torchvision first (R74, `data/README.md`).

One (version group, fold) at a time, from `cloud-forecasting/`. `control_hod` reuses `naive_yday`'s forecast file, so they go together:

```bash
python -m src.runner --series chat --fold 2 --lead 10 --versions naive_yday,control_hod --repeats 3 --approval D79
python -m src.runner --series chat --fold 3 --lead 10 --versions naive_yday,control_hod --repeats 3 --approval D79
python -m src.runner --series chat --fold 4 --lead 10 --versions naive_yday,control_hod --repeats 3 --approval D79
```

After each fold: commit the forecasts, energy files and `runs.csv` rows, then run `python project/automation/check_all.py` and `python -m unittest discover -s cloud-forecasting/src/tests -p 'test_*.py'`; a failure stops that module. On a Colab disconnect, re-run the same command unchanged with `--versions` set to the missing versions only (D79 "Reuse"). Post the wall-clock minutes of the first fold in the team chat. `ets` and `arima` are added only if written and checked by a non-author (D79 "Scope").

## Colab environment check (`data/colab_env_check.py`), run 18 Nov 2026, 11:30 UTC, Steven's Colab account

Setup check only (not Phase A; no forecast, no result file). Fresh Colab notebook, runtime type **T4 GPU**; `requirements.txt` and the check script written into the runtime from this branch (the repository is private, so Colab could not clone it); `pip install -r requirements.txt`, then `pip uninstall torchvision torchaudio` (R74); the check run with `!python` (a fresh interpreter, so no session restart was needed). **Result: all checks passed.**

```text
python 3.13.16 on Linux-6.6.159+-x86_64-with-glibc2.39
numpy          2.2.6        pin 2.2.6 ok
pandas         2.2.3        pin 2.2.3 ok
statsforecast  2.0.3        pin 2.0.3 ok
lightgbm       4.6.0        pin 4.6.0 ok
torch          2.8.0+cu128  pin 2.8.0 ok
chronos        2.3.2        pin 2.3.2 ok
codecarbon     3.0.7        pin 3.0.7 ok
yaml           6.0.3        pin 6.0.3 ok
transformers   4.57.1       pin 4.57.1 ok
accelerate     1.11.0       pin 1.11.0 ok
cuda available: True | torch CUDA build: 12.8
gpu: Tesla T4
cuda matmul ok: True
nvml power now (W): 29.511
codecarbon 10 s: cpu 0.000118 kWh, ram 2.78e-05 kWh, cpu Intel(R) Xeon(R) CPU @ 2.00GHz x2 threads
RESULT: all checks passed
```

Notes: pip reported only conflicts with Colab's own preinstalled packages that the project does not use (gradio, gradio-client and the removed torchvision). CodeCarbon logged "Linux OS detected: Please ensure RAPL files exist", i.e. no RAPL on Colab, so CPU stays estimated, as `notes/energy-accounting.md` §2 says. The idle GPU drew about 29.5 W just after the matmul, close to the warm-idle value in §3. Lines containing "warn" were filtered from the display.

## Briefs for Steven's own answers (Steven decides; the AI does not)

- **#3, D52 (confirm or object).** The 20 method choices Reina made at the 12 Nov H1 meeting, each the AI's recommendation (weighted tokens, the ETS/ARIMA season method, devices per model, the reliability band from a pre-test check, the winner rule, the capacity grid, and others). Options: confirm; or object to a named item, which becomes a recorded amendment. Note: Steven's own later decision D66 (gross energy decides) builds on D52 without conflict.
- **#5, field-log consent (D-P5).** `project/workflow-field-log.md` records how the AI workflow performed, for Reina's research-workflow project. With consent it may also record Steven's time and AI use; without it, only what is visible in git. Options: consent; consent to artifacts only (no time or effort); decline.
- **#25 (option C band).** Already recorded by Reina as D85, option (a): combined short-minute share, each fleet's share also reported. Steven may confirm or object.
- **R105 (GPU idle-baseline flag, level 2, Steven may veto).** In Phase A, 8 of 12 GPU repeats never cooled below 15 W before the idle baseline, so their net-of-idle check is flagged. Gross energy, which decides winners (D66), is unaffected. Options: (a) report net as flagged; (b) use only repeats that reached 15 W for the net check. Nothing is needed from Steven before Phase B runs: the rule for Phase B is already in `notes/energy-accounting.md` §3 (wait up to 180 s, then log and flag). Steven's CPU versions have no GPU baseline at all (D52, R41).

## Page 6 script, "Making the comparison fair" (2:00, about 275 words; 18 Nov evening)

For the speaker notes of page 6 in Canva design DAHbVFEzVsA (Steven cannot edit that design; Reina or Steven pastes it in). Every number traces to `params.yaml` (`idle_kw` 1.86, range 1.86–2.7; `capacity_tps_weighted` about 9,000, varied 1/2x and 2x; `lead_min_main` 10, range 5–15) and D87 (training ÷ 28). No result numbers (D80).

"Thanks, David. My job is to make the comparison fair. That means two things: the numbers we plug in come from the real world, and every forecaster pays for its own electricity.

First, three outside numbers. No provider publishes its server costs, so each comes from a published source and is tested over a range. Idle power: an eight-GPU H100 server draws about 1.86 kilowatts doing nothing, measured at the rack in a 2024 study. Another study assumes 2.7, so we test up to that. Capacity: about nine thousand tokens per second, fitted to NVIDIA's benchmarks; we test half and double. Start-up: about ten minutes to bring a server online, which is why we forecast ten minutes ahead; we test five to fifteen. If a ranking flips inside these ranges, we report it.

Second, the forecaster's own energy. Every model runs on the same Colab T4. GPU energy is measured by its own sensor. Colab has no CPU sensor, so CPU and memory are estimated, and every number is labelled as measured or estimated. Training energy is spread over a month, one twenty-eighth per test day, because in practice a model is retrained about monthly, not daily. Each run is repeated three times and we take the median.

Third, the model ladder, from simple to large: copy yesterday, which every saving is measured against; a no-AI control with a smarter margin; ETS and ARIMA; LightGBM; a small neural network; and Chronos-2.

Where my part stands: the outside numbers and the energy rules are done, and copy-yesterday and the control are written and have run. ETS and ARIMA are next. Reina will now show the plan."
