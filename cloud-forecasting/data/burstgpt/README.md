> **What this file is for:** the BurstGPT demand prepared for F1 (sprint task D2, approval D92, protocol v0.6 §5.2), built by `data/prepare_burstgpt.py` from files 1+2. It newly finds that on all traffic **no test day passes the like-day rule**, which is the v0.6 §8 stop rule. A conversation-only variant gives 4 like test days in the first cycle (8 over two cycles). Which variant to use, if any, is a people's decision; BurstGPT forecasts and runs (D5, D7) wait for it.

# BurstGPT demand (D2, 30 Nov 2026)

**Status:** submitted by David's AI and not yet verified. Staged here and not in `data/processed/`, which the re-simulation guard (R103) protects. Copying these files there would lock out the Azure coding and chat steps, so it happens only after D3, D4 and D6. Input demand only; no model or result was run or viewed.

## What was checked

| Check | Result |
| --- | --- |
| Raw files match `sources.lock.json` | `BurstGPT_1.csv` and `BurstGPT_2.csv` SHA-256 match (the script stops otherwise) |
| File 2 continues file 1 | yes: file 1 ends at 5,269,973 s and file 2 starts at 5,270,414 s (441 s later), so the clock does not restart; the last request is at 10,454,395 s, giving 121 days |
| Conservation | minute sums equal the trace totals: 5,288,173 requests; 1,863,826,415 request tokens; 311,708,584 response tokens |
| Weighted demand | 0.47 × request + response tokens per minute, rounded half-even, as for Azure; 5-minute values are sums of minutes |
| Empty 5-minute intervals | 19.3% (all traffic); 26.2% (conversation only). v0.6 §4 says 15% (from D88's 6 Nov data check); the measured value should be reported instead |
| Weekday rule (v0.6 §5.2.2, training days 0–27) | Positions 3 and 4 of the cycle are the weekend: mean 1,654 conversations per day against 3,237 on the other five days, a 48.9% dip (≥ 10% needed), so day types are used |
| Stand-in dates | Day 0 is 2001-01-03, so the inferred weekends fall on Saturday and Sunday. The forecaster uses time of day only, not the weekday (`src/models/ml.py`:99-101). The "Z" in timestamps is a format requirement, not a time zone |

## Scale k (v0.6 §5.2.3, training days only)

k is set so that the mean demand-only server need on training days equals Azure chat's at scale 0.1 (44.27, all 7 days):

| Variant | k | `capacity_scale` = 1/k |
| --- | --- | --- |
| All traffic (`burstgpt`) | 2,587 | 0.0003866 |
| Conversation only (`burstgpt_conv`) | 21,925 | 4.561e-05 |

k is measured against the main scale, which is already 10× Azure chat's demand. Against Azure chat at its real size, BurstGPT is scaled up about 259× (all traffic) or about 2,190× (conversation only). D88's "about 170× smaller" compared request rates, not weighted tokens. Scaling by k keeps the trace's burstiness, so the protocol's upper-bound wording (v0.6 §2) matters even more for the conversation-only variant.

## Like-day rule: the stop

Same rule as Azure (v0.6 §5.1.2: same day type, r of the 24 hourly sums ≥ 0.9, test-day total within 15% of the tune day's), on test days 29–55 (cycle 1, model trained on days 0–27):

| Variant | Like test days, cycle 1 | All cycles (29–120) |
| --- | --- | --- |
| All traffic | **none** (best r = 0.85, and that day's total differs by 583%) | none |
| Conversation only | 32, 36, 41, 44 | 32, 36, 41, 44, 63, 64, 70, 71 |

API traffic is 88% of the weighted tokens and has no stable daily shape. The per-day numbers are in `<variant>/like_days.csv`.

**Options for the people (not decided here).** First question: does the §5.1.2 like-day rule apply to BurstGPT at all? v0.6 §5.2 does not say so explicitly. D92 asks for "8–10 like test days", and D93 #46 made "every BurstGPT test day counts as a like day unless `--like-days` is given" the default in `f1_analysis.py`. Options:
- **(a) Conversation only, cycle 1.** Changes v0.6 §5.2.1 (both log types), so it needs a v0.6 amendment with a decision ID. 4 like days, below D92's 8–10 but above the stop rule's 2. It also matches the question better ("an AI chatbot service").
- **(b) Conversation only, cycles 1 and 2.** Also a v0.6 amendment. 8 like days; needs a second training at day 56 and doubles the BurstGPT runtime.
- **(c) BurstGPT becomes "next step"** in the talk (D92's fallback).
- **(d) All traffic, every test day counted** (D93 #46's default in `f1_analysis.py`; no amendment). **AI advises against:** every test day would be unlike its tuning day, which v0.6 §2 bars from claims, and if the like-day rule applies, §8's stop rule is met.

**AI recommendation: (a)**, with (b) only if time allows after Azure.

## Files

`all/` and `conversation/` each hold `<series>_1min.csv` and `<series>_5min.csv` (the data/processed format), `day_types.csv` (for `f1_analysis.py --day-types`), `folds_burstgpt.csv` (folds for test days 29–55; `train_start` stays day 0 because the model is frozen, which is task D5), `like_days.csv`, `manifest.json` and `SHA256SUMS`. Raw files are in `data/raw/burstgpt-v2.0/`, which git ignores.

Rebuild: `python data/prepare_burstgpt.py --log-type all` and `--log-type conversation`, then `cd data/burstgpt/<variant> && sha256sum -c SHA256SUMS`.
