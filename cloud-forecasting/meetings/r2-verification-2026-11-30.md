> **What this file is for:** the record of the independent verification of task R2 (`src/f1_analysis.py`) on 30 Nov 2026: what the verifier found, what was fixed, and what is left for the team. First verification: reopened. Fixes applied the same day; a fresh re-verification is required before R4.

# R2 verification record (30 Nov 2026)

**First verification** (a fresh verifier agent that did not write the code; commit 6673d46): **reopened.** Interpolation matched `src/matched.py` on 3,000 random curves; step costs, carbon formula, UTC offsets, day type by local date and the 2.7 kW range were verified. Defects:

1. Azure 99.9%/100% and unlike folds unlabelled in outputs and figures (material). **Fixed:** Azure levels outside 90–99% are "too few minutes to estimate" with blank values; `like_day` and `in_main_result` columns; figures show only like days at allowed levels.
2. Blank carbon values, blank daily kWh and runs with fewer than 24 hours passed silently (material). **Fixed:** all stop with an error; duplicate profile rows and duplicate hourly rows also stop.
3. Dirtiest-25% cut-off took more than 25% of hours on ties, and its test was vacuous (material). **Fixed:** exactly ceil(25% × hours) dirtiest hours, ties broken by hour order; hours must match between the two runs; computed only for "ok" steps; new tests with distinct intensities and the extra carbon inside vs outside the dirty hours.
4. Missing or duplicate run at a level target made "not separable" silently "ok" (material). **Fixed:** duplicates stop; missing runs give "run missing at target".
5. **Left for the team (level 3, decisions-waiting #44):** which statement the robustness rule tests. The code tests "each step costs more per percentage point than the step before", now on kWh and on each grid's carbon, and for BurstGPT counts all like days in the denominator (a day without a usable step counts as not holding).
6. Minor. **Fixed:** non-monotone flag; stop when fewer than 2 like days; second figure (dirtiest share); BurstGPT single-day-type path (V18 fallback); Memorial Day as non-weekday; the low side is now "not observed (all runs more reliable)" instead of "not reached"; sprint checkbox unticked until re-verified.

**Tests after the fixes:** 27 tests, all pass (made-up data only); an end-to-end run on made-up files writes 8 outputs.

**Next:** a fresh verifier (not the author, not the first verifier) checks the fixed version against protocol v0.6 §5.3–§6.


## Round 2 and round 3 (30 Nov 2026, Reina's AI in the new account)

**Second verification (of `5a13ff3`): reopened, narrowly.** Three material gaps remained:
- `main` let runs at non-v0.6 targets, leads and demand measures into the curves;
- the BurstGPT path used chat's like folds;
- dirtiest-share rows had no like-day label.

It also found five minor gaps and seven claimed fixes that no test protected (mutation check: 5 of 12 caught).

**Repair round 2 (fixer, commit `3286c07`):**
- all eight fixed;
- 45 tests (200 in the suite), and each new test fails when its fix is undone (17 mutations).

**Third verification (fresh agent, of `3286c07`): verified.**
- All eight findings fixed, and the core arithmetic still matches v0.6 §5.5 and §6.
- Nothing claims more than the protocol allows.
- Own mutation check: 20 of 22 caught. The two survivors are an equivalent cut-off rule and the untested half-gap boundary.

**Left (none blocks R2):**
1. separability boundary test (level 1, Reina);
2. three level-2 choices to post for people: proportional tie split at the 25% cut-off; Azure coding has no default like days; BurstGPT counts all test days (board AI row and decisions-waiting notice);
3. `--like-days` is not checked against the runs (level 2, Reina);
4. BurstGPT `test_day` and `hour_start` format, joined to D1's N1 (David with Reina).

Tokens:
- second verifier about 60,000 (estimated, old session);
- repair fixer 101,728 (measured);
- third verifier 75,313 (measured).
