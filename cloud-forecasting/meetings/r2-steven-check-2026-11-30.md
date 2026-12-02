> **What this file is for:** Steven's second check of task R2 (`src/f1_analysis.py` at `3286c07`, already verified by a fresh agent in round 3), focused on his area: the carbon join with the S2 profiles, the 1.86/2.7 kW range, UTC offsets and day types. Verdict: **passes**, no defects. Made-up run data plus the real grid profiles (input data) only; no result file opened.

# R2: Steven's check (30 Nov 2026)

| Check | How | Result |
| --- | --- | --- |
| Test suite | `pytest src/tests/test_f1_analysis.py` | 45 passed |
| Carbon of a run = Σ hourly idle kWh ÷ 1000 × that hour's intensity, on the real `data/carbon/profiles.csv` | Two made-up 24-hour runs (UTC Wed 15 May and Sat 18 May), random hourly kWh; `run_carbon` compared with an independent hand calculation (local hour and day type per hour from the UTC offset) | **Match to 1e-9** on both grids and both days |
| UTC offsets and day type | Same test: a Saturday UTC test day starts with Friday-evening local hours, priced as weekday; a Wednesday starts with Tuesday evening | Correct per v0.6 §5.4 (day type by local date of each hour) |
| 2.7 kW range (v0.6 §5.5) | `with_range` on a made-up row | kWh and kg × 2.7/1.86 = 1.4516; reliability columns unchanged; `idle_kw` set to 2.7 |
| Constants | `IDLE_KW, IDLE_KW_HIGH = 1.86, 2.7` (:78); `UTC_OFFSET` ERCOT −5, PJM −4 (:72); Memorial Day in `HOLIDAYS` (:89) | Match protocol v0.6 §5.4–§5.5 and `data/carbon/` |

**Note for the talk (not a defect):** a UTC test day mixes two local dates on each grid (e.g. UTC Sat 18 May begins with Friday evening in Texas). Say "hours are priced in the grid's local time" if asked why weekend carbon includes some weekday hours.

Checker: Steven's AI; time about 10 minutes; tokens about 15,000 (estimated).
