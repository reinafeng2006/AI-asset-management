> **What this file is for:** It sets out the evidence for David's two open sign-offs on the report walkthrough: the D112 hash exception and the carbon inputs. It found that both check out, and that the carbon sign-off was already recorded on 2 Dec, so David can answer each with one yes or no. It was prepared by David's AI on 11 Dec at commit 43fb925 and is **not** a sign-off: only David can give that.

# Sign-off prep for David, 11 Dec 2026

## 1. D112: CRLF exception in the demand-shift hash check

**The question for David:** Is it acceptable that `src/shift.py` also accepts the BurstGPT LightGBM forecasts when their hash matches *after Windows line endings are restored*? (D112, `project/decisions.md:782`; David owns the guard.)

**What the code does** (`src/shift.py:300–318`): each forecast file must hash to the `forecast_sha256` recorded with the main study's shaped runs. For `burstgpt*` series only, it also accepts the hash of the same bytes with every line ending turned into CRLF. A file is accepted only if it matches exactly one recorded hash. Chat keeps the strict check.

**Checks run today (11 Dec):**

| Check | Result |
| --- | --- |
| BurstGPT LightGBM folds 4, 8, 13, 16: the file has no CR in it, and its LF hash does **not** match the recorded hash | as expected, all 4 |
| Same files, CRLF restored: does the hash match the recorded one? | **yes, all 4** (one recorded hash per fold) |
| Chat folds 1, 2: does the plain hash match? | yes; the CRLF version does not, so the exception is not needed or used there |
| Why CRLF? | David ran the BurstGPT forecasts on his Windows machine on 2 Dec (board D5; first commit `5a27f76`); the checkout here has LF |
| Share-0 baseline must reproduce the main runs exactly, or nothing is written (second guard) | the outputs exist (`results/exploration/shift_v2/`, `819dfd4`: "750 runs, baseline exact"), so it passed; earlier recount: 10/10 chat, 20/20 BurstGPT equal |
| `pytest src/tests/test_shift.py` | 13 passed |
| Main study code untouched? | `src/simulator.py` and `src/resimulate.py` have not changed since 13/16 Nov |

**Gap:** no test covers the hash check itself, either the CRLF case or a deliberately changed file being refused. This is not a blocker, because the exact-baseline check would also catch changed content. It could be a follow-up.

**What the exception can and cannot let through:** it can only accept a file whose content differs from the recorded one in line endings. Any change to a number changes the hash both ways, and the baseline check would also fail.

**Recommendation:** accept the exception. Proposed wording for David (only if he agrees):
> "D112 reviewed (David, 11 Dec): CRLF exception accepted for BurstGPT only; checked all 4 folds match only with CRLF restored, chat matches directly, baseline exact. Follow-up: add a test for the hash check."

## 2. Carbon inputs (sprint S2)

**The question for David:** Do you confirm the carbon inputs (`data/carbon/`) used by the report?

**Already recorded:** `project/board.md:104`: "Signed off by David (2 Dec, 06:38 UTC): D1 and S2". So David signed off S2 on 2 Dec.

**Stale lines that still say "waiting":**
- `data/carbon/README.md:50` says "Waiting for David's sign-off (sprint S2)".
- The walkthrough page's carbon flag (b16) is probably built from that line.

**Checks run today:** `sha256sum -c SHA256SUMS` in `data/carbon/` gives all 6 OK (`carbon_profiles_may2024.csv`, `carbon_exact_hours_2024-05-10_19_utc.csv`, `profiles.csv`, `exact_hours.csv`, `egrid_sanity_check.csv`, `build_carbon_profiles.py`). So the files are the same ones verified on 30 Nov and signed off on 2 Dec. The profile ranges were also recomputed earlier today and match.

**Recommendation:** answer "already signed off 2 Dec (board line 104); files unchanged since". Whoever owns `data/carbon/README.md` (Steven or Reina's AI) should change line 50 to match. This file does not edit it.

## Could not check
- I did not re-run the raw EIA rebuild (`build_carbon_profiles.py` from the raw file). This rests on the 30 Nov rebuild recorded in the README.
- Neither sign-off is given here. Each needs David's own words, in the walkthrough or to Reina.
