> **What this file is for:** David's AI's check of David's half of the first-look explanations draft (`first-look-explanations-draft-2026-12-02.md`, items #1, #4 with the D100 check, #5, #6), with a verdict per item for the talk. Numbers all reproduce; #1 and #4 need wording changes, #5 passes, and #6 keeps the observation but drops the untested mechanism. Only the D100 script was rerun; everything else is read from committed runs and outputs. The draft itself is not edited.

# Explanations check, David's half (David's AI, Thu 3 Dec 2026)

Branch `david/replies-2026-12-02`, after merging `claude/epic-curie-tkkfp5` (`6a09dfc`). Azure chat, scale 0.1, margin that follows the day, unless stated.

## #1 Each point costs more than the one before: **passes; change wording**

**Buffer sizes** (`margin` column `c` of `results/runs_shaped.csv`, LightGBM, chat, scale 0.1, folds 1–2; % of the forecast; tuned on 14 and 15 May, runs labelled by test day):

| Run (test day) | 90% | 95% | 99% | 99.9% | 100% |
| --- | --- | --- | --- | --- | --- |
| 15 May | 7.2 | 10.3 | 16.2 | 21.4 | 21.5 |
| 16 May | 5.7 | 8.1 | 13.8 | 18.7 | 19.5 |

The draft's ranges (6–7, 8–10, 14–16, 20–22%) are right to rounding; 100% is 19.5–21.5%. Buffer added: 90→95% +2.4 and +3.1 points; 95→99% +5.7 and +5.9 points, as the draft says.

**"Rare spikes": fair with two changes.**
- The "all day" part is **arithmetic, not hypothesis**: one `c` is applied to every 5-minute interval, so any increase adds servers in every interval, used or not.
- The rest is supported by the D100 table without new analysis: within each group the 99th-percentile miss is about 1.3–1.6× the 90th (e.g. 15 May high group 13.6% vs 8.7% of the forecast), so the last short minutes come from a few large misses. But nothing shows they are demand **spikes** rather than forecast errors in general.

**Change wording to:** "The last few short minutes come from a few large forecast misses. One buffer covers the whole day, so covering them keeps extra servers on in every interval, and each point of reliability costs more than the one before." Keep the limit line (robust for LightGBM only).

## #4 with D100: **numbers pass; change wording**

**Rerun** (`python checks/miss_vs_demand.py`, Python 3.13.18, pinned pandas): identical to `miss-vs-demand-check-2026-12-02.md` in every cell. Ratios: 14 May high/low forecast 1.44×, 90th-percentile miss 1.08×; 15 May 1.45× and 1.04×.

**Is the miss the right one?** Yes, before whole-server rounding. In `src/simulator.py` `interval_metrics`, servers = ceil((forecast + margin) ÷ (capacity × 300)), and a minute is short when its demand exceeds capacity × 60 × servers. So an interval has no short minute exactly when busiest minute × 5 ≤ the servers' 5-minute capacity. "Busiest minute × 5 − forecast" is therefore the extra the buffer must cover in that interval. Under the share-of-forecast rule it must cover the miss **as a share** of the forecast (the share column); under one margin, the miss **in tokens** (the token column). The script measures exactly the two quantities the two rules need. It ignores rounding up to whole servers (one server = 0.27 M tokens per interval at scale 0.1, about 15–20% of a 90th-percentile miss), which can move the needed buffer by up to one server but is the same for both rules.

**Tune days only?** Right for the question asked: `c` and the one margin are both tuned on the tune day, so tune-day misses decide how large each buffer is. The 4% cost difference was measured on the test days (15 and 16 May); 15 May is covered (fold 2's tune day), 16 May is not. Say "on the days the buffers were tuned on".

**"Close to constant" with 96 intervals per group:** "not proportional" is clearly fair (1.04–1.08× against 1.44×). "Close to constant" is a little strong. Each 90th percentile rests on about 10 intervals, and the middle group's miss is *smaller* than the low group's on both days (1.56 vs 1.79 M; 1.24 vs 1.40 M), so the noise is of the order of 10–15%. The 99th percentile rests on about one interval and should not be quoted.

**Change wording to:**
- In the record and the talk, "demand rises 1.44×" → "the forecast level (about demand) is 1.44× higher".
- "Close to constant" → "grow much less than demand (about 1.04–1.08× against 1.44×)".
- "which explains why one margin was cheaper" → "consistent with one margin being about 4% cheaper". The check does not compute the cost.
- Talk sentence: "LightGBM's misses barely grow with demand, so a buffer that scales with demand is larger than needed at the peak. One check on two days; we report it, the method stays as decided in advance."
- Update the draft's "not yet checked by David or Steven" for D100: checked by David's AI, this file.

## #5 Copy-yesterday cannot hold a level: **passes**

Short minutes per target (`results/runs_shaped.csv`, copy-yesterday, chat, scale 0.1, folds 1–2): 15 May 2, 0, 0, 0, 0; 16 May 508, 377, 159, 30, 16. Matches the draft.

One suggestion, not a correction. "95%: 370 vs 281 kWh" compares copy-yesterday's single day (16 May) with LightGBM's 2-day mean. The same-day figure is **370 vs 283 kWh on 16 May** (`levels_azure_chat_c0.1.csv`), the same message and a like-for-like comparison. The talk sentence's "swings too much from day to day" rests on 2 like days. "On our two days, a buffer tuned yesterday didn't hold today" is safer.

## #6 Chronos-2 costs about the same as LightGBM: **keep the observation; drop the mechanism from the talk**

- **Keep:** at 99%, 401 vs 407 kWh (2 days each). At 90% and 95% Chronos-2 is a little cheaper (16 May: 194 vs 208 and 251 vs 283 kWh). Its 90→95% robustness rests on 1 usable day.
- **Drop the "why":** "both are mostly last 5 minutes + daily shape" is true of LightGBM by construction (its inputs are the last hour, yesterday and time of day). It is untested for Chronos-2, whose internals we cannot inspect, and testing it would be new exploration (needs Reina's approval). If asked, say: "We have not tested why; at 10 minutes ahead recent demand carries most of the information, which is a likely reason."
- **Change the talk sentence:** "The cost of reliability is not about the model" overstates it, because copy-yesterday is also a model and behaves very differently. Use: "Two very different learned forecasters, one trained on our data and one pre-trained elsewhere, need about the same buffer."

Checker: David's AI (not the author of the draft or of D100). About 25 minutes; tokens not measured.
