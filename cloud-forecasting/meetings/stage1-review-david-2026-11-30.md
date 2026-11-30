> **What this file is for:** David's AI's read-only stage-1 review (30 Nov) of obstacles O1–O4 and choices C1, C2, C3, C8 and C9 in `protocol-amendment-v0.6-draft.md`, for the team vote on #43. It finds one blocker that is cheap to fix: as written, the code change would make the saved forecasts unusable. There is a route that needs no change to `simulator.py`. It also corrects the like-day count (2 strict passes, not 3) and gives a realistic BurstGPT effort.

# Stage 1 review: David's part (30 Nov 2026)

**Scope and rules kept.** Read-only. I edited no code and no draft and ran no re-simulation. I opened no energy, savings, spare-server or result value. Inputs used: `data/processed/{chat,coding}_5min.csv` (demand only), `data/processed/folds.csv`, `params.yaml` (capacity and idle power only), the forecast **file names** and **meta.json provenance keys** (`code_commit`, `approval`, `debug`), the code, and the BurstGPT README at the pinned tag commit `7eb2c4f` (fetched from raw.githubusercontent.com). I did not open `results/runs.csv`, `runs_blocks.csv`, `resimulations.csv`, `headroom.csv`, `matched.csv` or the energy logs. Statements about which run IDs already exist come from D79 and the board, not from those files.

**Verdicts at a glance**

| Item | Verdict | One line |
| --- | --- | --- |
| O1 / C1 like-day rule | **fix needed** | As written, only chat folds 1–2 pass. Fold 3 is 0.891 < 0.9, so "kept with a flag" breaks the rule. The rule also needs its resolution and denominator stated. |
| O2 / C8 fleet scale | **sound, wording fix** | `capacity_scale` works end to end. ×1/10 is exactly "10× the demand on the same servers". Server counts are 2–8 and 20–76, not 4–8 and 40–80. |
| O3 hourly output | **blocker as written, cheap fix** | Any edit to `src/simulator.py` makes every saved forecast fail the re-simulation guard. Put the hourly output in a new module instead. |
| O3b 0% target | **fix needed** | It is refused in 3 places, not 1. A target below 1/1440 already gives the 100% margin with no code change. |
| O4 BurstGPT pipeline | **fix needed** | No conversion code exists. "About 1 day" is low; 2–3 AI days plus verification is realistic. Two README claims are overstated. |
| C2 forecaster | **sound, one note** | The 8 saved chat forecasts have clean provenance. "Forecaster energy reported once" needs a stated viewing point under D70. |
| C3 coding | **fix needed** | No coding forecasts are saved, so coding would need new forecaster runs, not a re-simulation. |
| C9 BurstGPT design | **fix needed** | Exact weekday rule, k derived from training days only and applied as `capacity_scale = 1/k`, and the 28-day retrain needs a runner change. |

---

## O1 / C1: too few comparable test days; the like-day rule

**Recomputed** from `data/processed/*_5min.csv`, weighted `demand_tokens` (D52). Pearson r of the 24 hourly sums (r24) and of the 288 five-minute values (r288). The total gap is |test − tune| / tune. UTC days: 12 May 2024 is a Sunday.

| Fold | Tune → test | r24 | r288 | Total gap | Day type | Draft says | Rule as written |
| --- | --- | --- | --- | --- | --- | --- | --- |
| chat 1 | Tue 14 → Wed 15 | 0.953 | 0.900 | 8.4% | same | pass | pass |
| chat 2 | Wed 15 → Thu 16 | 0.934 | 0.881 | 1.1% | same | pass | pass (r24) / **fail (r288)** |
| chat 3 | Thu 16 → Fri 17 | **0.891** | 0.833 | 7.7% | same | borderline, kept with flag | **fail** (0.891 < 0.9) |
| chat 4 | Fri 17 → Sat 18 | 0.346 | 0.318 | 36.4% | differ | fail | fail |
| coding 1 | Sun 12 → Mon 13 | 0.649 | 0.624 | 263.9% | differ | fail | fail |
| coding 2 | Mon 13 → Tue 14 | 0.989 | 0.982 | 9.5% | same | pass | pass |
| coding 3 | Tue 14 → Wed 15 | 0.993 | 0.984 | 1.5% | same | pass | pass |
| coding 4 | Wed 15 → Thu 16 | 0.997 | 0.989 | 4.8% | same | pass | pass |

Requests and input tokens give the same pass/fail pattern (chat 3: r24 0.893 and 0.892).

**The draft's numbers match the r24 reading** (draft 5.1.2, `protocol-amendment-v0.6-draft.md`:33). Four problems remain:

1. **Fold 3 fails the rule as written.** "Correlate at 0.9 or more" with r = 0.891 is a fail. Keeping it "with a flag" is an exception, and the team has to make it explicitly. The alternative is a different threshold, declared now on input data only. Either way, the draft's "about 3 like test days" (draft:24, draft:66) is **2 days under the strict rule**. That puts it exactly at the stop rule "fewer than 2 test days" (draft:89). The robustness rule "at least 2 of 3" (draft:66) then becomes "2 of 2".
2. **Resolution is unstated.** At 5-minute resolution, chat fold 2 fails (0.881) and fold 1 sits exactly on 0.900. The rule must say "hourly sums".
3. **The total-gap denominator is unstated.** Coding fold 1 is 264% relative to the tune day and 72% relative to the larger day. It fails either way, but say "relative to the tune day".
4. **Selection uses test-day demand.** Day type is known in advance. Correlation and total gap use the test day's actual demand, which an operator would not have. This is legitimate because it uses input only and is declared before any result, but it limits what we may conclude. It belongs in §2.

**Proposed wording for 5.1.2:** "A fold counts if its tune and test day are the same day type (both Mon–Fri or both Sat–Sun, UTC calendar days), the Pearson correlation of their 24 hourly sums of weighted demand is at least 0.9, and the test day's daily total is within 15% of the tune day's. Checked on input demand only (30 Nov): chat folds 1 and 2 pass; chat fold 3 (r = 0.891) **fails** [*team choice, one of*: (a) and is reported with the weekday → weekend check; (b) and is admitted as a recorded exception to the 0.9 threshold, named in every result that uses it]; chat fold 4 and coding fold 1 fail; coding folds 2–4 pass."

**Proposed addition to §2, prohibited interpretations:** "Claims about days unlike their previous day: test days were selected using their own demand (like-day rule), so results describe ordinary days that resemble the day before."

**Proposed fix to §4 and §6.4** if (a) is chosen: "2 like test days (2,880 minutes): at 99.9% about 3 short minutes in total"; "a statement holds if it holds in total and on both like test days."

**My recommendation for the vote:** (a), the strict rule. Admitting a fold just under the threshold is the kind of choice the presentation will be asked about. With 2 days, 90–99% claims are still possible but thin: at 99%, about 29 short minutes in total. Say so on the slide.

## O2 / C8: whole-server rounding; capacity × 1/10

**Code path checked.** `resimulate.py` takes `--capacity-scale` (line 128), validates it (135), passes it to `tune_margin` (161) and `simulate` (171), and writes it into `run_id` (109–111). In `simulator.py` the scale enters the margin grid step and the search (`tune_margin` 348, 355; `search_margin` 127), `servers_on`, short minutes and spare (`interval_metrics` 91–94, called at 469). The 0.1 point is already part of the D52 grid (`interfaces.md`:212). **Verdict: works as the draft says.**

**Fleet sizes**, from demand alone (`ceil(demand_5min / (9,000 × scale × 300))`, no forecast, no margin):

| Series | Scale ×1 | Scale ×1/10 |
| --- | --- | --- |
| chat | min 2, median 5, max 8 | min 20, median 46, max 76 |
| coding | min 1, median 3, max 13 | min 3, median 21, max 127 |

**Interpretation, which needs stating.** Dividing capacity by 10 is algebraically identical to multiplying demand by 10 on unchanged 8×H100 servers. Every comparison in `interval_metrics` and the margin grid scales by the same factor. The idle power stays 1.86 kW per whole server (`params.yaml`:44–47), so kWh at ×1/10 belong to a fleet that serves **10× Azure chat's demand**. They are not 1/10-sized servers that each draw full idle power, which would be physically wrong.

**Proposed wording for 5.1.4 (C8):** "Main result at `capacity_scale` 0.1. This is equivalent to the same service at 10× Azure chat's demand on unchanged servers (chat needs 20–76 servers, median 46, from demand alone), so whole-server rounding is a small share of each step. `capacity_scale` 1 (2–8 servers, median 5) is the check. kWh at scale 0.1 refer to that 10× fleet. To compare the two scales, divide scale-0.1 kWh by 10 or use shares (§6.7)."

Also correct "4–8 servers" to "2–8 (median 5)" in `meetings/stage1-brief-2026-11-30.md`:17.

## O3: hourly output (`runs_hourly.csv`)

**Size of the change as the draft plans it (inside `simulator.py`).** Generalise `block_metrics` (`simulator.py`:179–202, `BLOCK_HOURS = 6` at line 50) to 1-hour blocks and add `servers_on_hours`. Add an hourly column list. Have `simulate()` write a third file with the R97 rollback extended to two earlier files (483–492). Add `runs_hourly.csv` to `resimulate.py`'s duplicate check (155–159). Add tests: 24 rows, sums equal daily totals, append-only, rollback. Update `interfaces.md` §7. That is about 40 lines of code and about 80 lines of tests. The draft's 2 hours is plausible for the code alone.

**Blocker: the re-simulation guard.** `resimulate.check_forecast` refuses any saved forecast whose recorded commit differs from the current commit in `GUARDED = ("data/processed", "params.yaml", "src/simulator.py")` (`resimulate.py`:49, 101–104). I checked all 8 forecasts the amendment needs (`lgbm` and `naive_yday`, chat folds 1–4). Their recorded commits are 9776dcda, 84f4417f, 165e820f, 7c0ef8c4, 7842b607, c7564399 and 843fa01c, with approvals D70/D79 and `debug` false. `git diff` on GUARDED from each to HEAD is empty today, so re-simulation works now. **Any edit to `src/simulator.py`, including the hourly change or the 0% change in it, makes all 8 forecasts refuse to re-simulate.** The draft's "no forecaster is rerun" (draft:34) would then be impossible without also changing the guard (rule R103).

**Second problem: 16 of the planned 80 runs already exist.** D79 ran chat at capacity 1.0 at the targets 0.5%–5%, including 1% and 5%. So `lgbm` and `naive_yday` × 4 folds × {0.01, 0.05} at `c1.0` are already in `runs.csv`, and `resimulate.py` refuses duplicate run IDs (155–159). Those 16 rows also have no hourly output.

**Recommended route (no change to `simulator.py`):** a new module, for example `src/hourly.py`. For each listed `runs.csv` row it reloads the saved forecast and the test-day demand, applies the row's recorded `margin`, and calls the unchanged `simulator.interval_metrics`. It then writes 24 hourly rows and **stops if their sums differ from that row's daily totals**. This turns the stop rule into a genuine reproduction check. It needs no guard change, covers the 16 existing rows, and keeps `runs.csv` untouched. Equality should be exact on integer counts (short minutes, server-intervals) and within 1e-9 on float kWh. Size: about 60 lines plus tests, which fits the draft's 2 hours.

**Proposed wording for 5.3:** "New append-only `results/runs_hourly.csv`, derived by a separate module from each listed `runs.csv` row's recorded margin and saved forecast through the unchanged `simulator.interval_metrics` (so `src/simulator.py`, which the re-simulation guard R103 protects, is not edited). Columns: `run_id`, `hour_start`, `clock` (`utc` for Azure, `trace` for BurstGPT), `servers_on_hours`, `spare_server_hours`, `short_minutes`, `idle_kwh`. Integer counts must equal the daily totals exactly and kWh within 1e-9, or the run stops. Covers the 16 existing capacity-1.0 rows at 1% and 5% (D79), which are reused, not rerun; 64 new re-simulations."

The `hour_start_utc` name does not fit BurstGPT, whose clock is the trace's own (see O4), hence the proposed `hour_start` + `clock`.

## O3b: 100% reliability (0% target)

The draft names one refusal (`resimulate.py`:133). There are three on the path:
- `resimulate.py`:133, `0 < shortage_target < 1`;
- `simulator._target`, `simulator.py`:172–176, also `0 < target < 1`, called by `tune_margin` (349) and `simulate` (457);
- `runner.py`:388 (not on the re-simulation path).

`interfaces.md`:174 documents (0, 1). Only `search_margin` accepts 0 (`simulator.py`:120). The draft's "the margin search accepts 0%" is true only of that internal function.

**No code change needed.** `search_margin` allows `floor(target × 1,440)` short minutes on the tune day (`simulator.py`:129). The tune day is always 1,440 minutes (288 × 5, lines 314 and 333). So any target below 1/1,440 (0.000694) allows **0** short minutes, the same margin as a 0% target. I checked the arithmetic: `floor(0.0005 × 1440) = 0`, `floor(0.001 × 1440) = 1`. Running the 100% level as `--shortage-target 0.0005` gives exactly the 100% margin with today's code and guard. The cost is a run ID that reads `t0.0005`, which the analysis maps to "100%".

**Proposed wording for 5.1.5:** "100% is run as `shortage_target` 0.0005. On the 1,440-minute tune day this allows floor(0.72) = 0 short minutes, the same margin a 0% target would give (`simulator.search_margin`), so no code changes. Its run ID carries `t0.0005` and every table labels it 100%. Note that 99.9% allows 1 short minute on the tune day (floor 1.44)."

If the team prefers a literal 0, the change touches `simulator.py` and so needs a recorded relaxation of R103 for these 8 forecasts. I do not recommend it before 3 Dec.

Either way, 100% on the tune day does not guarantee 100% on the test day. §6.1's "read at achieved reliability" already covers this.

## O4: BurstGPT pipeline (David's part; Steven owns the scaling caveat)

**What exists:** only the frozen release and lock (`data/README.md`:62–68, `data/freeze_data.py`:73). There is no conversion to demand, no BurstGPT series in `folds.csv`, and no runner support. `data/README.md`:68 says: "No BurstGPT demand conversion or model run was done."

**Checked against the README** (pinned commit `7eb2c4f`):
- `Timestamp`: "request submission time, seconds from `0:00:00` on the first day" (README:41). **No time zone is given.** The draft's "local seconds … so hour of day is known" (draft:41) is an inference. Hour of day is known only in the trace's own clock.
- Usage: "You **may** scale the average Requests Per Second (RPS) in the trace according to your evaluation setups" (README:53). The draft's "Scaling is how the BurstGPT README says the trace should be used" (draft:43) overstates this.
- Files 1 and 2 (1,429.7k + 3,858.4k = 5,288.1k lines ≈ 5.29 M) are the **with-failures** versions. Failed requests have `Response tokens` = 0. The draft should name the files and say failed requests count as input-only demand. The README does not say whether file 2's timestamps restart at 0 or continue; the pipeline must check this.

**Realistic effort** (AI work; human decisions D88 items 1–4 still open):

| Step | Estimate |
| --- | --- |
| Convert files 1+2 to 1- and 5-minute weighted demand, with synthetic dates labelled as trace clock; join the two files and check continuity; manifest and checksums | 0.5 day |
| Weekday inference (C9a) and its pre-declared check | 2 h |
| Folds for about 90 test days; like-day rule on every pair | 2 h |
| Runner support for a frozen model reused for 28 days (C9c); today each fold trains its own model | 0.5 day |
| Forecasts (LightGBM and copy-yesterday, CPU) | 1–2 h of compute |
| Re-simulations: ~90 days × 2 versions × 5 targets × 3 scales ≈ 2,700 runs. Each run re-checks git and rereads the append-only files, so a batch mode or a reduced grid is needed | 0.5 day including batching |
| Hourly output, checks, separate verifier | 0.5 day |

**Total: 2–3 AI days plus verification, not "about 1 day"** (draft:88). To fit 10 Dec, I propose this reduced first scope: one 28-day training cycle; k only, with k/2 and 2k on a fixed subset of about 8 days; 5 targets.

**Proposed wording for 5.2.1:** "Data: `BurstGPT_1.csv` + `BurstGPT_2.csv` (with failures; 121 days, 5.29 M requests; failed requests count with zero response tokens). Timestamps are seconds from 0:00:00 on day 1 in an unstated time zone (README), so hour of day is the trace's own clock, not a grid's local time."

**Proposed wording for 5.2.3:** "Scaling is allowed by the BurstGPT README ('you may scale the average RPS')."

**Proposed wording for §8:** "pipeline about 2–3 days of AI work plus verification."

## C2: forecaster

**Sound.** The 8 saved forecasts (`lgbm` and `naive_yday`, chat folds 1–4, lead 10) exist with meta records, are not debug, and carry approvals D70 (fold 1) and D79 (folds 2–4). Their GUARDED paths are unchanged since they were written (see O3), so the draft's "no forecaster is rerun" holds, provided O3 does not edit `simulator.py`.

**One note.** §6.6, "forecaster energy … reported once for context", means reading a Phase B energy log. The brief (`stage1-brief-2026-11-30.md`:10) says no Phase B energy value may be viewed. The approval should say when that one value may be read: for example, after the F1 step costs are fixed.

## C3: coding series

**Fix needed.** `results/forecasts/` has **no coding files** (all 28 forecast files are chat). Coding at folds 2–4 would need new forecaster runs (runner, LightGBM and copy-yesterday), not a re-simulation. D79 explicitly did not authorise coding (Block 3).

The like-day check is otherwise favourable: coding folds 2–4 have r24 0.989–0.997. But coding's peaks are larger (up to 13 servers at ×1 and 127 at ×1/10).

**Proposed wording for C3:** "Chat only for 3 Dec. Coding folds 2–4 need new forecasts (CPU) and so a separate go with scope and budget; not before 10 Dec."

## C9: BurstGPT design

- **(a) Weekday rule. Fix needed.** "From the weekly cycle" must be an exact rule fixed now. Proposed: "For each of the 7 possible phase offsets, average the daily count of `Conversation log` requests by position in the 7-day cycle over the training days only. The two consecutive positions with the lowest mean are the weekend. If their mean is not at least 10% below the other five, day type is not used and the like-day rule uses correlation and total only." Holidays cannot be identified (no dates); state this.
- **(b) Scale k. Fix needed.** Multiplying demand by k is exactly `capacity_scale = 1/k` (O2 algebra). Apply it that way. Then k, k/2 and 2k need **no new data files**, and the simulator's integer-demand check (`simulator.py`:286–287) is not broken by non-integer k. Derive k **from the training days only**: mean demand-only server need equal to Azure chat's at scale 0.1, about 44, so there is no look-ahead into test days. Steven's caveat stands: scaling keeps a small service's burstiness (D88: 15% of 5-minute intervals empty).
- **(c) LightGBM, 28-day training, retrain every 28 days. Fix needed.** The runner trains per fold today. A frozen model reused across 28 test days is a runner change (O4 table). Otherwise "retrain every 28 days" silently becomes "retrain daily".
- **Needs its own go** (D88 items 1–4, Colab budget), as the draft says. Agreed.

## Proposed rows for `project/board.md` ("AI decisions you need to know"), for Reina's merge

I left `board.md` and `explainers.json` unedited so the three parallel reviews do not collide; Reina's AI merges. All rows are **proposed**, and all are David's area.

1. **Run the 100% level as target 0.0005, not 0** (O3b). *Why:* same margin, no code change, and the saved forecasts stay usable. *Likely question:* "Is t0.0005 really 100%?" *Answer:* on a 1,440-minute tune day it allows floor(0.72) = 0 short minutes, identical to 0%.
2. **Hourly output as a separate module that recomputes from the recorded margin** (O3). *Why:* editing `simulator.py` would lock out all saved forecasts (R103). *Likely question:* "How do you know the hourly numbers are right?" *Answer:* they must add up exactly to the daily row computed earlier, or the run stops.
3. **Strict like-day rule: chat fold 3 fails at 0.891** (C1). *Why:* the rule says 0.9. *Likely question:* "Why only 2 Azure test days?" *Answer:* the rest are weekday→weekend or unlike days; they are reported as a separate check.
4. **Capacity ×1/10 means 10× demand on the same servers** (C8). *Likely question:* "Are your kWh for 1/10-size servers?" *Answer:* no; it is the same server serving 10× the demand, so divide by 10 to compare with ×1.

## Time and tokens

- **Wall clock:** about 6 minutes, measured from a timestamp written at session start (excludes the time before setup).
- **Tokens:** about 120k input (including repeated context) and about 12k output, **estimated**. Telemetry is not available in this session.
- **Re-simulations, model runs, Colab:** none.
