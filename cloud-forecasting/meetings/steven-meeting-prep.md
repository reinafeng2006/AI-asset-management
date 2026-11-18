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
