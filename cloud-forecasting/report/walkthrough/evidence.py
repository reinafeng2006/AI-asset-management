"""What this file is for: the evidence behind each paragraph of the report (claim, source file, check status),
taken from the three independent checker reports of 11 Dec 2026, so that Reina can walk through the report with
the evidence beside the text. Keys are block ids from extract.py at commit 754c745 (Reina's AI, 11 Dec 2026).

Status codes: v = verified by the independent checker; vf = found wrong or overstated, fixed, and the fix verified;
nr = changed after the last check, using the checker's own wording, not rechecked yet; wait = needs a teammate;
inf = interpretation or proposal, with no data source by design; me = Reina's own statement."""

LV = "results/f1_shaped/levels_azure_chat_c0.1.csv"
LVB = "results/f1_shaped/levels_burstgpt_burstgpt_conv_c4.561e-05.csv"
ST = "results/f1_shaped/steps_azure_chat_c0.1.csv"
STB = "results/f1_shaped/steps_burstgpt_burstgpt_conv_c4.561e-05.csv"
RB = "results/f1_shaped/robustness_*.csv"
DS = "results/f1_shaped/dirtiest_share_*.csv"
SHEET = "submission/f1-final-metrics.tex"
SUM = "results/exploration/shift_v2/analysis_summary.csv"
PAR = "results/exploration/shift_v2/analysis_params.csv"
V6 = "protocol-amendment-v0.6.md"
DEC = "project/decisions.md"

E = {
 "b00": [
  ("'in electricity and in carbon': carbon per point also 2–3× above 95% (Azure ERCOT 4.1→9.9, PJM 4.5→10.9 kg)", 'results/f1_shaped/steps_azure_chat_c0.1.csv, LightGBM like days, cols d_kg_co2_ERCOT_per_point / d_kg_co2_PJM_per_point', 'nr'),
  ("Abstract edits applied 11 Dec from Reina's page edit: 'requests arrived', 'Reliability going from…', 'Building on these results…'; the method sentence split in two; 'the target share of minutes' (page edit); 'measure its environmental impact as the carbon emitted by each hour's idle electricity'; the extension called 'a tentative solution' (Reina, 11 Dec)", "Wording only. Reina dropped 'exploratory' in the abstract; §7 still says it was approved after the main results were viewed (D111). 'If demand moves' keeps the assumed response visible", "nr"),
  ("Opening sentence (rewritten 11 Dec at Reina's request): servers switched on in advance; the spare ones sit idle, drawing power", "Spare servers are idle by definition (§5); idle power 1.86 kW (params.yaml:44–52). 'many of them' was avoided: at 99% the steady chatbot has about 9 spare of about 59 (407 kWh ÷ 1.86 kW ÷ 24 h)", "nr"),
  ("215 → 407 kWh a day, 90% → 99%", f"{LV} (LightGBM, 15 May 222.1 / 16 May 208.0 at 90%; 406.1 / 407.0 at 99%); {SHEET}:79", "v"),
  ("adds 60–66 kg CO₂ a day", f"{LV}: ERCOT 127.06 − 66.97; PJM 140.22 − 74.14", "v"),
  ("group of about 60 servers", f"{LV} mean_servers_on 54.4–58.8", "v"),
  ("each point above 95% costs 2–3× one below", f"{ST}: 11.3 / 15.0 vs 31.8 / 31.1 kWh per point", "v"),
  ("larger forecaster does not change this; grid matters more than hour", f"{LV} Chronos-2 vs LightGBM; {DS}; {SHEET}:92–93", "v"),
  ("roughly 1% idle carbon per 1% demand moved (exploration)", f"{SUM} + {PAR}: medians 0.75, 0.87, 1.02, 1.47", "v"),
 ],
 "b01": [("Reworded 11 Dec from Reina's page edit; 'LLM' spelled out on first use", "Wording only; the facts and sources below are unchanged", "nr"), ("Servers take minutes to start; providers forecast and keep a margin", "Context, written as background; mirrors " + V6 + " §1", "inf")],
 "b02": [
  ('Google: planned capacity about 18% and 33% above average demand in two clusters, because the load forecast is uncertain', 'Radovanović et al. §IV, read in full by Steven (report/source-notes-steven.md §2)', 'nr'),
  ("'may use only 10–20% of their computing capacity, like ordinary enterprise servers' (was 'busy only 10–20% of the time')", "LBNL 2025 Update §3.4.3, full text: inference utilisation 'may be similar to … enterprise data centers', assumed 10% (2014) → 20% (2030); Steven's finding, meetings/report-check-steven-2026-12-11.md", 'nr'),("US data centers 4.7% of US electricity in 2024; may use 11.8% by 2030 (reference case) [Smith et al., LBNL 2026]", "LBNL-2001758 (doi 10.71468/P1RP4F), full text read 11 Dec: p.4 executive summary; p.5 Section 2. Added at Reina's request (motivation)", "nr"), ("AI servers sized for peak demand; outside the peak often waiting, perhaps busy only 10–20% of the time", "LBNL-2001758 §3.4.3 p.20–21: inference 'provisioned for peak usage… outside of those peak periods, servers may operate at relatively low utilization rates'; utilization similar to enterprise conventional servers, 10% (2014) to 20% (2030); report notes a lack of verifiable data. Added 11 Dec", "nr"), ("at Google, idle machines held ready ≈10% of the energy of a typical Gemini text prompt [Elsworth]", "project/decisions.md:99 (D27 full-text check: provisioned idle machines are 10% of the 0.24 Wh median Gemini Apps text prompt); number added 11 Dec in place of 'a recognized part'", "nr"), ("Reworded 11 Dec from Reina's page edit; citations [11, 10, 8] kept", "Wording only; the facts and sources below are unchanged", "nr"), 
  ("idle 8×H100 server ≈ 1.86 kW, measured on an idle node [Latif]", "params.yaml:44–52; checker asked for the 'idle node' wording, added", "vf"),
  ("reserved idle capacity is part of per-request energy [Elsworth]", "data-review-checklist.md:26 (§4.1, about 10%)", "v"),
  ("Rewritten 11 Dec (Reina): providers do not state reliability in our terms; tiers read as an inferred example. Flex: 'slower response times and occasional resource unavailability' (429 error); batch: results within 24 hours; Azure priority / provisioned: 'defined latency target per model'; provisioned: 'reserves that amount of compute and holds it for your deployment'", "provider pages re-fetched 11 Dec (OpenAI flex, OpenAI batch, Azure deployment types); quotes checked by Reina's AI against the saved pages", "nr"),
  ("no tier states electricity or carbon", "0 hits for carbon / emission / renewable on all four pages", "v"),
 ],
 "b03": [("Vision added 11 Dec (Reina): shifting some AI work toward cleaner hours, explored in §7", "Statement of aim; the evidence for the extension is in §7 (D111–D114)", "inf"), ("Grid mix differs by place and hour", "Background statement; the data for it are in §4 (profiles.csv)", "inf")],
 "b04": [
  ("'the last two only for the bursty chatbot'", "Steven's finding; Azure stops at 99% (§5 Test design)", 'nr'),
  ("'defined as the target share'; 'on two US grids' (Reina's page edit, 11 Dec)", "wording only; same definition as abstract and §5 (target vs achieved reliability)", "nr"),("five levels; three questions", f"{V6} §3–5; {SHEET}:27–46", "v")],
 "b05": [
  ("tune day then test day; two traces; two grids", f"{V6} §3–5; {SHEET}:27–46; EIA-930", "v"),
  ("'Providers do not publish what each level of reliability costs' (rewritten 11 Dec)", "§1 provider pages: tiers state no reliability share or electricity; inference", "nr"),
  ("'Only the margin changes between reliability levels'", "§5 Figure 2 caption; params.yaml (margin is the only per-level setting)", "nr"),
  ("two forecasters compared, LightGBM and Chronos-2", "§5 Forecasters; results/f1_shaped/levels_*.csv", "nr"),
  ("tentative extension, §7", f"{DEC} D111–D114", "nr"),
 ],
 "b06": [
  ("steady chatbot likely understates; bursty one is an upper bound; 'servers switched on'", "David's finding, meetings/report-check-david-2026-12-11.md", 'nr'),
  ("scope cut to one sentence plus pointer to §9 (11 Dec); 'likely understate' kept", "same source as before; limits now listed in §9", "nr"),
  ("average intensity, no cooling / start-up / embodied → 'likely understate'", f"{V6}:15 ('likely understates'); first draft said 'lower bound', fixed", "vf"),
  ("about 55–60 servers on average", f"{LV} 54.4–58.8; {V6}:39", "v"),
 ],
 "b07": [("'service tiers that trade speed and capacity for price' (was 'reliability in tiers'), rewritten 11 Dec", "Same provider pages as §1", "nr"), 
  ("proposal options: bigger model, smarter goal, shared servers", "proposal.md title; meetings/talk-outline-2026-12-03.md:26", "v"),
  ("check-in feedback: grid, sustainability, fewer parameters", "meetings/checkin-feedback-2026-11-19.md:7–11", "v"),
  ("focus changed 25 Nov; simulator and forecasts reused; hourly carbon added", f"{DEC} D90; {V6} §3, §5.4; talk-script:134", "v"),
  ("(optional) the 20 Nov meeting with Rajini is not mentioned", "checker note; not a fault", "inf"),
 ],
 "b08": [
  ('contribution (4) now says the shift is assumed', "Steven's finding, meetings/report-check-steven-2026-12-11.md", 'nr'),("Four contributions", "Summary of §6–§8; each number is checked where it first appears", "inf")],
 "b09": [("Roadmap", "Section numbers from main.aux", "v")],
 "b10": [
  ("Latif (idle power), Elsworth (per-request energy)", "data-review-checklist.md:26", "v"),
  ("DynamoLLM, EcoServe; 'hold the service target fixed'", "meetings/new-focus-options-2026-11-24.md:9–19 (abstract level only)", "v"),
 ],
 "b11": [
  ("SageServe: hourly forecasts, saves GPU-hours vs reactive", "background/industry-practice.md (full text: ARIMA hourly, 20–24% fewer instance-hours)", "v"),
  ("Chronos-2 forecasts without training", "models.md:82", "v"),
 ],
 "b12": [
  ("Topcu: fixed number of servers, fixed latency targets, no forecasting", "meetings/topcu-novelty-check-2026-11-30.md:7–15", "v"),
  ("CASA: serverless trade-off", "meetings/stage1-review-reina-2026-11-30.md:12 (abstract only)", "v"),
  ("FREESH: forecasts, one fixed target, 'in the parts we read'", "topcu-novelty-check:19–23 (about 70% read; marginal emissions)", "vf"),
  ("none sweeps the reliability level", "Same notes; a claim about the papers read, not a full survey", "inf"),
 ],
 "b13": [
  ("plain-wording pass, 11 Dec (no number or claim changed)", "wording only", "nr"),
  ("Zheng 2020 (curtailed power across datacenters)", "Steven read the full text (S1, report/source-notes-steven.md): citation accurate", "vf"),
  ("Radovanovic 2023 (capacity limits in dirty hours)", "Steven read the full text (S1, report/source-notes-steven.md): citation accurate; description from memory confirmed", "vf"),
  ("Wiesner 2021 (delaying jobs that can wait)", "Steven read the full text (S1, report/source-notes-steven.md): citation accurate (slightly narrow: also moves scheduled jobs earlier)", "vf"),
  ("providers already price waiting", "OpenAI Batch, OpenAI flex, Anthropic batch pages re-fetched 11 Dec; D114", "v"),
 ],
 "b14": [
  ("two services, one week, 27.3 M chat requests, 12–18 May 2024", "data/README.md:21, 28", "v"),
  ("weight 0.47; input token costs about half", "params.yaml:36–42, 60–73 (3.39e-5 / 7.24e-5)", "v"),
 ],
 "b15": [
  ("ChatGPT and GPT-4 traffic on Azure; first two files, 121 days, 5.29 M requests; conversation log only", "sources.md:10; " + V6 + ":45. First draft said 'over four months' and 'conversation traffic', fixed", "vf"),
  ("trace clock; weekends inferred; scaled to Azure chat's server need; upper bound", f"{V6}:15, 45–47", "v"),
 ],
 "b16": [
  ('Electricity Maps cross-check: ours about 6% higher; ERCOT shape identical; 5 of 6 PJM dirtiest hours; PJM best at +1 h, unexplained', "data/carbon/em_crosscheck/README.md, summary.csv (Steven S3, 1 Dec; checker Reina's AI)", 'nr'),
  ('average intensity, as Wiesner et al., who judge marginal too uncertain', 'Wiesner et al. §3.4, read in full by Steven (source notes §3)', 'nr'),
  ('PJM cleanest at night and in the morning; ERCOT also dirty early morning', 'David recomputed from data/carbon/profiles.csv, meetings/report-check-david-2026-12-11.md', 'nr'),
  ("plain-wording pass, 11 Dec (no number or claim changed)", "wording only", "nr"),
  ("EIA-930 + 2023 EIA factors: coal 1,048, gas 435, petroleum 1,116, others 0", "data/carbon/README.md:18–20", "v"),
  ("weekday and non-weekday (weekends + Memorial Day) profiles", "data/carbon/README.md:22. First draft said 'weekend', fixed", "vf"),
  ("ERCOT 270–364, cleanest late morning; PJM 331–368, cleanest at night; both dirtiest in the evening", "data/carbon/profiles.csv weekday (min 10:00 and 03:00; max 20–21)", "v"),
  ("eGRID2022 check passed; average intensity", "data/carbon/README.md:31–36; data/carbon/egrid_sanity_check.csv", "v"),
  ("David's sign-off on the carbon inputs", "Signed off 2 Dec (project/board.md:104); files unchanged (sha256 all OK, meetings/signoff-prep-david-2026-12-11.md); README line 50 is stale", "v"),
 ],
 "b17": [("Pointer to Table 1", "—", "v")],
 "b18": [
  ("1.86 kW measured; 2.7 kW assumed upper range [Oviedo]", "params.yaml:44–52", "v"),
  ("9,000 tok/s (TensorRT-LLM + ML.ENERGY, Llama 3.1 70B, latency target); 0.47 from the TensorRT-LLM fit", "params.yaml:27–42. First draft said 'same benchmarks' for 0.47, fixed", "vf"),
  ("10-minute start-up / lead time [SageServe]", "sources.md:20; background/industry-practice.md", "v"),
 ],
 "b19": [("weekday profiles; six dirtiest marked", "figures/fig3_grid.py:10–21 reads data/carbon/profiles.csv; checker re-ran it, PNG identical", "v")],
 "b20": [
  ('formulas trimmed 11 Dec: only servers-on displayed; achieved reliability defined once (Metrics)', 'wording/layout; same definitions as meetings/metrics-formulas-2026-12-03.md', 'nr'),
  ('servers-on and spare-server formulas now displayed', 'layout only', 'nr'),("S_t formula, short minute, 1,440 minutes, N_t, spare", f"{SHEET}:42–53; src/simulator.py", "v")],
 "b21": [("workflow boxes; shift 'changes the trace, adjusts the forecast, re-tunes the margin'", f"{SHEET}:40–59; models.md; src/shift.py:17–20 ('adjusts the forecast' was added after check 2)", "vf")],
 "b22": [
  ("LightGBM inputs: 11 lags, day-ago value, time of day; predicts the change", "models.md:69–70", "v"),
  ("Chronos-2 zero-shot; copy-yesterday", f"models.md:82; {SHEET}", "v"),
  ("forecaster energy 0.08 Wh/test day, about a million times smaller", f"{SHEET}:106 (0.08 Wh vs 126 kWh ≈ 1.6 × 10⁶)", "v"),
 ],
 "b23": [
  ("0.001 grid for Azure only; BurstGPT in steps of 1/100 of one server's 5-min capacity", "src/shaped.py:49; src/simulator.py:127; David's finding (was wrong)", 'nr'),
  ("plain-wording pass, 11 Dec (no number or claim changed)", "wording only", "nr"),
  ("Azure M = cF; BurstGPT M = e_h + c (99th percentile of copy-yesterday errors); fixed before results", f"{SHEET}:40; {DEC} D96", "v"),
  ("smallest c on 0.001 grid; ≤10/5/1/0.1% short; none for 100%", f"{SHEET}:41; {V6}:40", "v"),
 ],
 "b24": [
  ('tuned margin lands within about 4 points at 90 and 95%, within 2 at 99%; misses both ways', 'results/runs_shaped.csv (lgbm; chat scale 0.1 folds 1–2; burstgpt_conv folds 4, 8, 13, 16); achieved = 1 − short_minute_pct (a fraction)', 'nr'),
  ("'servers switched on on average'", "Table 2 mean servers on 54–59; David's finding", 'nr'),
  ("'learned' forecasters are trained (Chronos-2 is not)", "models.md:82. First draft said 'each forecaster', fixed", "vf"),
  ("like-day rule (r ≥ 0.9, total within 15%); 15 and 16 May; ≈3 short minutes at 99.9%", f"{V6}:28, 37", "v"),
  ("BurstGPT: 4 like days, 28-day training, run to 100% and left open", "data/processed/folds.csv; " + V6 + ":48. Fixed for consistency with §6", "vf"),
  ("servers for Azure chat at ten times demand, 55–60 servers", f"{V6}:39", "v"),
 ],
 "b25": [
  ('Table: achieved reliability per target, ranges over like test days (85.8–90.0, 91.9–96.0, 98.3–99.4; 88.1–92.5, 93.0–96.7, 97.5–99.5, 98.8–100, 99.5–100)', 'results/runs_shaped.csv (lgbm; chat scale 0.1 folds 1–2; burstgpt_conv folds 4, 8, 13, 16); achieved = 1 − short_minute_pct (a fraction)', 'nr'),],
 "b26": [
  ('idle electricity displayed in words: 1.86 kW × spare server-hours', 'wording/layout; same definitions as meetings/metrics-formulas-2026-12-03.md', 'nr'),
  ('idle-electricity formula now displayed', 'layout only', 'nr'),
  ("plain-wording pass, 11 Dec (no number or claim changed)", "wording only", "nr"),("E formula; ERCOT UTC−5, PJM UTC−4; trace hour for BurstGPT", f"{SHEET}:56–59", "v")],
 "b27": [
  ('displays cut to reliability, cost per point, dirtiest share, written in words; interpolation, carbon and robustness in prose', 'wording/layout; same definitions as meetings/metrics-formulas-2026-12-03.md', 'nr'),
  ('formulas for R, CO2, interpolation, cost per point, not separable, robustness, dirtiest share', 'meetings/metrics-formulas-2026-12-03.md; src/f1_analysis.py:30–52 (carbon interpolated like kWh; dirtiest share from tuned runs)', 'nr'),
  ("plain-wording pass, 11 Dec (no number or claim changed)", "wording only", "nr"),
  ("robustness verdict 'tested on idle electricity'", "src/f1_analysis.py robustness(..., value='d_idle_kwh_per_point')", 'nr'),
  ("interpolation, never extrapolated, mean over like days", f"{SHEET}:61–63", "v"),
  ("robustness rule 'in total and on every Azure like day / ≥75% BurstGPT days'", f"{SHEET}:68. 'in total and' was missing, fixed", "vf"),
  ("flat benchmark 27.8% / 26.3%, added after the first look", f"data/carbon/profiles.csv weekday 0.2780 / 0.2626; {DEC} D103 (approved 3 Dec, after the 2 Dec first look)", "vf"),
 ],
 "b28": [],
 "b29": [
  ('Figure 3 now described as the minute-by-minute view', 'fig1_steady.py: two-hour close-up, not a cost curve', 'nr'),
  ("plain-wording pass, 11 Dec (no number or claim changed)", "wording only", "nr"),
  ('carbon per point 4–5 kg (90→95), 10–11 kg (95→99), either grid', 'results/f1_shaped/steps_azure_chat_c0.1.csv, LightGBM like days, cols d_kg_co2_ERCOT_per_point / d_kg_co2_PJM_per_point: ERCOT 3.6–4.7, 9.7–10.0; PJM 3.9–5.2, 10.7–11.0', 'nr'),
  ("215 → 407 kWh", f"{LV}; {SHEET}:79", "v"),
  ("11–15 kWh/pt (90→95), about 31 (95→99), 2–3×", f"{ST}: 11.3 / 15.0; 31.8 / 31.1", "v"),
  ("rise holds on both like days", "results/f1_shaped/robustness_azure_chat_c0.1.csv, LightGBM 95→99: holds, share 1.0", "v"),
  ("+60 kg ERCOT, +66 kg PJM", f"{LV}", "v"),
  ("22–24 tonnes a year 'if every day were like the two test days'", "derived: 60 × 365, 66 × 365; qualifier added after check 1", "vf"),
 ],
 "b30": [
  ('copy-yesterday about a third more on 16 May at 90 and 95% (284 vs 208; 370 vs 283 kWh)', 'results/f1_shaped/levels_azure_chat_c0.1.csv naive_yday and lgbm rows, 2024-05-16', 'nr'),
  ("'the two learned forecasters' (copy-yesterday costs more)", "Steven's finding (was wrong in §8): levels_*.csv copy-yesterday rows", 'nr'),
  ("plain-wording pass, 11 Dec (no number or claim changed)", "wording only", "nr"),
  ("Chronos-2 401 vs LightGBM 407 kWh at 99%", f"{LV} Chronos-2 99%: 401.24 / 401.29", "v"),
  ("copy-yesterday 99% unreadable: 15 May all runs >99% (606–1,125 kWh); 16 May none reached 99%", f"results/runs_shaped.csv naive_yday folds 1–2; {SHEET}:93 corrected the same way. First draft was wrong", "vf"),
  ("'misses grow more slowly than demand' labelled exploratory", f"{SHEET}:99; {DEC} D100", "vf"),
 ],
 "b31": [
  ('Chronos-2 194* / 262 / 401; copy-yesterday 284* / 370* / –', 'levels_azure_chat_c0.1.csv: chronos2 90% 16 May only 193.6; 95% mean 272.2, 251.3; 99% 401.2, 401.3; naive_yday 15 May not observed, 16 May 99% not reached', 'nr'),("Table values 215/281/407 kWh; 67/88/127 and 74/97/140 kg; servers 54/56/59", f"{LV}; {SHEET}:79–81", "v")],
 "b32": [
  ('whole day: 90% run short 144 minutes, 99% run 8', "fig1_steady.py rerun 11 Dec by Reina's AI: prints 27 3 144 8", 'nr'),
  ("Figure 3 merged from David's branch: demand vs servers on at 90% and 99%, 15 May, 22:00–24:00; 'far fewer such minutes'", 'figures/fig1_steady.py (prints 27 vs 3 short minutes in the window, per its docstring; not rerun here)', 'nr'),],
 "b33": [
  ('bars average 2 and 2 (steady), 3, 4 and 3 (bursty)', "Steven's finding: five bars in fig_steps.pdf; steps_*.csv ok + like_day", 'nr'),
  ("plain-wording pass, 11 Dec (no number or claim changed)", "wording only", "nr"),
  ("reads only LightGBM like-day 'ok' rows", "figures/fig_steps.py:19; checker re-ran it, PNG identical", "v"),
  ("means 13.1, 31.5 (Azure); 216.7, 521.0, 3,212.8 (BurstGPT)", f"{ST}; {STB}", "v"),
  ("'bars average 2, 3, 4 and 3 days'", "added at 754c745 from the checker's suggestion", "nr"),
 ],
 "b34": [],
 "b35": [
  ('100% value flagged as not separable', "Steven's finding; tables/burstgpt.tex †", 'nr'),
  ("open: completeness of Chronos-2 BurstGPT runs (moved here when §5 Verification was dropped)", "project/board.md AI-88", "wait"),
  ("plain-wording pass, 11 Dec (no number or claim changed)", "wording only", "nr"),
  ('carbon per point about 60–90, 150–210, 510–1,560 kg', 'results/f1_shaped/steps_burstgpt_burstgpt_conv_c4.561e-05.csv, LightGBM like days, same cols: ERCOT 57.1–88.1, 151.1–189.6, 506.3–1,422.3; PJM 63.1–91.0, 162.9–208.6, 556.8–1,564.3', 'nr'),
  ("2,564 / 3,582 / 5,666 / 8,589 / 10,063 kWh", f"{LVB} LightGBM means", "v"),
  ("180–280, 480–600, 1,600–4,500 kWh/pt; rises 'up to 99.9%'", f"{STB}: 182–277, 480–603, 1,609–4,519; 99.9→100 not separable. 'every step' was fixed", "vf"),
  ("holds on ≥3 of 4 days (95→99, 99→99.9)", "results/f1_shaped/robustness_burstgpt_*.csv LightGBM, share 0.75", "v"),
  ("99.9 vs 100 not separable", f"{STB} status; {V6}:69", "v"),
  ("Chronos-2 5,670 vs 5,666", f"{LVB}", "v"),
 ],
 "b36": [
  ("plain-wording pass, 11 Dec (no number or claim changed)", "wording only", "nr"),("bursts and scaling explain the size; the shape is the finding", "Interpretation; scaling rule in " + V6 + ":45–47", "inf")],
 "b45": [
  ("plain-wording pass, 11 Dec (no number or claim changed)", "wording only", "nr"),("5.1× LightGBM (28,704 vs 5,666); 8.5× Chronos-2 (48,072 vs 5,670); exploration", f"results/exploration/f1_pct_burstgpt/; {DEC} D106; board AI-88. First draft mixed the two, fixed", "vf")],
 "b37": [
  ("plain-wording pass, 11 Dec (no number or claim changed)", "wording only", "nr"),("Table 3 values and days read (3/4/4/3/3)", f"tables/make_tables.py from {LVB}; checker re-ran it: byte-identical", "v")],
 "b38": [
  ("Figure 5 merged from David's branch: LightGBM and Chronos-2 by level, lines = means, dots = days", 'figures/fig2_bursty.py; results/f1_shaped/levels_burstgpt_*.csv', 'nr'),],
 "b39": [],
 "b40": [
  ('sentence pointing to the new timing figure', 'wording', 'nr'),
  ("'does not concentrate in' (was 'line up with')", "Steven's finding", 'nr'),
  ("PJM ≈10% above ERCOT", f"{LV} ratio 1.10; {SHEET}:81", "v"),
  ("flat benchmark 27.8 / 26.3%", "data/carbon/profiles.csv; D103", "v"),
  ("LightGBM: Azure 27–28 / 22–23%; BurstGPT 24–28 / 26–34%", f"{DS} LightGBM rows: Azure 27.0–27.7 / 21.5–23.2; BurstGPT 23.8–27.9 / 26.2–33.5. First draft used all-forecaster ranges, fixed", "vf"),
 ],
 "b41": [
  ('Figure: extra kg per hour, 95→99% step, Azure LightGBM, mean of 15–16 May; 27% ERCOT, 22% PJM in dirtiest hours', 'figures/fig_q3_timing.py; per-day shares 0.2761/0.2696 and 0.2169/0.2155 equal results/f1_shaped/dirtiest_share_azure_chat_c0.1.csv', 'nr'),],
 "b42": [("new subsection 'Further checks': sensitivity and side tests moved out of 6.2 and 6.3 (11 Dec)", "structure only", "nr")],
 "b44": [
  ("plain-wording pass, 11 Dec (no number or claim changed)", "wording only", "nr"),
  ("single all-day margin 391 kWh at 99% (against 407), Azure chat, exploratory", f"{SHEET}:99; {LV}", "v"),
  ("moved from 6.1 into Further checks (11 Dec)", "structure only", "nr"),
 ],
 "b43": [
  ("plain-wording pass, 11 Dec (no number or claim changed)", "wording only", "nr"),
  ("'unscaled Azure chat demand (one-tenth as many servers)', reworded from 'unscaled Azure fleet' on 11 Dec", "protocol-amendment-v0.6.md:39 (the main run scales demand ×10); results/f1_shaped/levels_azure_chat_c1.0.csv", "nr"),
  ("2.7 kW scales by 1.45", f"2.7 / 1.86 = 1.452; {SHEET}:101", "v"),
  ("unscaled Azure chat and coding: same pattern, verdict inconclusive", f"robustness_azure_chat_c1.0.csv, robustness_azure_coding_c0.1.csv; {SHEET}:100", "v"),
 ],
 "b46": [],
 "b47": [
  ('dirtiest-hour range is LightGBM only; PJM: less for steady, about even or more for bursty (26–34%)', 'Steven: dirtiest_share_*.csv lgbm; copy-yesterday Azure PJM 18.8%', 'nr'),
  ("plain-wording pass, 11 Dec (no number or claim changed)", "wording only", "nr"),
  ("'in electricity and in carbon … (tested on electricity)'", 'carbon per point rises step to step in both step files; robustness verdict computed on kWh only; no carbon robustness test run', 'nr'),
  ("roughly doubles; 60–66 kg; about 60 servers", f"{LV}; {SHEET}:79–81", "v"),
  ("robust: LightGBM 95→99 both, 99→99.9 bursty; Chronos-2 95→99 bursty", "robustness_burstgpt_*.csv rows 0, 9, 18 (Chronos-2 share 0.75). Rewritten at 754c745 with the checker's wording; " + SHEET + ":91 fixed too", "nr"),
  ("22–34%, never concentrated; ≈ even on ERCOT, less for steady chatbot on PJM", f"{DS} LightGBM; flat 27.8 / 26.3. Rewritten at 754c745 with the checker's wording", "nr"),
 ],
 "b48": [
  ("plain-wording pass, 11 Dec (no number or claim changed)", "wording only", "nr"),
  ("'exploratory and its results are tentative' (11 Dec)", "label only; matches abstract and captions", "nr"),("approved after the results, so exploratory", f"{DEC} D111", "v")],
 "b49": [
  ("plain-wording pass, 11 Dec (no number or claim changed)", "wording only", "nr"),
  ("assumed response; break-even framing", f"{DEC} D114 (Reina chose option 1)", "v"),
  ("elasticity 'not measured or sourced'", "D114. First draft said 'did not find' with no search recorded, fixed", "vf"),
 ],
 "b50": [
  ('day treated as repeating; destination = clean hours not charged; forecast lowered in charged hours, raised by the moved amount in clean hours', 'David: src/shift.py:13–18, 78, 85, 126–133; D111, D113', 'nr'),
  ("open: David's review of the D112 exception in the shift-run file check (moved here when §5 Verification was dropped)", f"{DEC} D112", "wait"),
  ("plain-wording pass, 11 Dec (no number or claim changed)", "wording only", "nr"),
  ("P3 chosen as main before any result was viewed", f"{DEC} D113 (Reina: 'both busyness and dirtiness should be taken into consideration')", "nr"),
  ("why P3: a fixed share moves, so busy and dirty hours move more demand away from more carbon; P2 can charge quiet hours", "reasoning from the design (src/shift.py share of charged-hour demand); Reina and AI, 11 Dec", "nr"),
  ("Azure chat busy hours hold the largest margins (margin = c × forecast)", "§5 Margin rules (M = cF); not claimed for BurstGPT", "nr"),
  ("Design paragraph shortened 11 Dec ('spread evenly', '25 scenarios' dropped)", "wording only", "nr"),
  ("P1 / P2 / P3 definitions; 10/20%; 12/24 h; even spread; unmovable demand stays", f"{DEC} D113; src/shift.py:6–16 (busy hours from training days; clean / dirty from the grid profile)", "v"),
  ("forecast adjusted; margin re-tuned; simulator unchanged", "src/shift.py:17–20", "v"),
  ("25 scenarios, 750 runs; baseline reproduces main results", "results/exploration/shift_v2/runs_*.csv (250 + 500); D112; board", "v"),
  ("serving carbon per kW of busy power", "D114; no sourced busy-power figure", "v"),
 ],
 "b51": [
  ("plain-wording pass, 11 Dec (no number or claim changed)", "wording only", "nr"),
  ("at most ~9% of day's demand on average (11% on one day)", f"{PAR}: highest scenario mean 9.3%; one BurstGPT day 10.7%", "vf"),
  ("idle carbon cut up to ~9%", f"{SUM}: largest cut 8.8%", "v"),
  ("P3 20% 24 h: 5–8%; ~8 kg and 120–130 kg at 99%", f"{SUM}: 5.1–8.2%; 7.78 / 7.57 kg; 120.9 / 130.2 kg", "v"),
  ("same sign in 81 of 96 scenario-levels; 90% often unreadable; BurstGPT PJM above 99% mixed", f"{SUM} (4 moved nothing; 11 mixed, mostly PJM; 44 of 48 rows at 90% not observed)", "vf"),
  ("≈1% idle carbon per 1% moved; median 0.75–1.5", f"recomputed from {SUM} + {PAR}: 0.75, 0.87, 1.02, 1.47", "v"),
  ("mechanism not isolated; chat peak servers rose", "results/exploration/shift_v2/runs_chat_c0.1.csv: c 0.162→0.153, peak 83→94 (ERCOT P3 20% 24 h 99%). First draft said 'flattening the peak', contradicted, fixed", "vf"),
 ],
 "b52": [
  ("plain-wording pass, 11 Dec (no number or claim changed)", "wording only", "nr"),
  ("ERCOT P2/P3: 3.6–4.1 kg/kW", f"{PAR}: chat 4.05 / 3.65; BurstGPT 3.72 / 4.00", "vf"),
  ("PJM P3: 0.7–1.2 kg/kW", f"{PAR}: 0.67 (chat), 1.17 (BurstGPT)", "vf"),
  ("average-intensity caveat", f"{V6}:15", "vf"),
  ("P1 saves least, can add carbon", f"{PAR}: BurstGPT P1 12 h ERCOT +0.15 / +0.31; P1 charges clean hours 10, 11, 14", "v"),
  ("break-even ≈2.1 kW vs 1.86 idle", "7.78 / 3.65 = 2.13", "v"),
 ],
 "b53": [
  ("12 h: ERCOT evening and PJM daytime cannot reach clean hours; 24 h moves all", f"{PAR} unmoved hours (ERCOT 19–20 local; PJM 4, 8–12 local); none with 24 h", "v"),
  ("24-hour batch turnaround", "OpenAI Batch, Anthropic Message Batches pages re-fetched 11 Dec", "v"),
 ],
 "b54": [("Caption label '(exploration)' changed to '(tentative)' (Reina, 11 Dec)", "Wording only; §7 text still says the extension was approved after the main results were viewed (D111)", "nr"), ("Table 4 values; 'negative = less carbon'", f"tables/make_tables.py from {SUM} + {PAR}; checker re-ran it: byte-identical; sign convention checked", "v")],
 "b55": [("Caption label '(exploration)' changed to '(tentative)' (Reina, 11 Dec)", "Wording only; §7 text still says the extension was approved after the main results were viewed (D111)", "nr"), ("script reads SUM + PAR at 99%; 'roughly follows'", "figures/fig4_shift.py; PNG re-made identical. 'follows' softened to 'roughly follows'", "vf")],
 "b56": [
  ('(2) Chronos-2 did not lower the bill vs LightGBM; copy-yesterday cost more where measured', "Steven's finding (was wrong): BurstGPT 6,120 vs 5,666 kWh at 99%; Azure 16 May 90/95%", 'nr'),
  ("trimmed 11 Dec: numbers dropped, points refer back to §6 (5–8.5× now only in 6.4)", "wording only", "nr"),
  ("(1)–(3) from the main results", "§6 values above", "v"),
  ("'should be a deliberate choice, with its carbon shown'", "Recommendation", "inf"),
 ],
 "b57": [
  ("extension assumes how much demand moves; 'what such a link could save'", "Steven's finding", 'nr'),
  ("OpenAI Batch 50% / 24 h; async windows 30% (2 h), 40% (8 h); Anthropic 50% / 24 h", "provider pages re-fetched 11 Dec; D114", "v"),
  ("no page links windows to carbon", "four pages re-fetched; 0 hits", "v"),
 ],
 "b58": [("Mechanisms for developers and consumers", "Proposals, not tested (caption says so); D114 scope: developers and consumers", "inf")],
 "b59": [("carbon-aware windows; surcharge on P3 hours", "Proposal, D114", "inf")],
 "b60": [("defaults, clean-hour allowances", "Proposal, D114; phone-plan analogy is illustrative", "inf")],
 "b61": [
  ("trimmed 11 Dec: clean-hour times now by reference to Figure 1 and §7", "wording only", "nr"),
  ("ERCOT clean late morning, charge evening / early morning; PJM clean at night, charge daytime", f"{PAR} P3 charged hours: ERCOT local 20, 21, 3, 6, 7, 8; PJM 9–14 (+21)", "v"),
  ("PJM saves little because its profile is flat", "§7 and profiles.csv. First draft gave a different reason, fixed", "vf"),
  ("most realistic on solar-heavy grids", "Stated as an expectation; not tested", "inf"),
 ],
 "b62": [
  ("'we expect a global user base to …' now labelled an expectation", "Steven's finding", 'nr'),
  ("rebound, new peaks, fairness; clean hours move to midday with solar", "Expectations, labelled as such", "inf"),
  ("'less idle margin was needed in our runs'", "First draft said 'a flatter load needs fewer servers', contradicted; fixed", "vf"),
 ],
 "b64": [
  ("two like test days for the steady chatbot, four for the bursty one; stop at 99%", "results/f1_shaped levels files; §5 Test design", "nr"),
  ("tuned margin missed by up to four points; unusual days would likely miss by more", "Table 2 (results/runs_shaped.csv); 'likely' is an expectation", "nr"),
 ],
 "b65": [("idle electricity only; cooling, power delivery, start-up, embodied carbon and the forecaster's computing left out; steady chatbot likely understates", "§9 rewritten 11 Dec (Reina: 'the written ones are far from enough'); earlier §9 text; David's finding", "nr")],
 "b66": [
  ("one month, typical weekday and non-weekday profiles; EIA combustion factors", "§4 Grid carbon; data/carbon/README.md", "nr"),
  ("about 6% above Electricity Maps; unexplained one-hour PJM offset; average vs marginal could err either way", "§4 (Steven's cross-check); earlier §9 text", "nr"),
 ],
 "b67": [("simulated servers; benchmark capacity; instant start; fixed 10-minute lead; short minutes, not waiting time; BurstGPT an upper bound", "§5 Simulated provider; §4 Traffic", "nr")],
 "b68": [("extension assumes how much demand moves; each day repeats; no measured price response found", "§7 Design", "nr")],
 "b70": [("first test day: 1 of 8 versions reached its target, most more reliable; compare at equal achieved reliability; this led to the question", "project/decisions.md D72; D90", "nr")],
 "b71": [("margin, not forecaster, set the cost; Chronos-2 no lower than LightGBM; copy-yesterday about a third more", "§6.1 and Table 3; proposal.md (bigger-model hope)", "nr")],
 "b72": [("share-of-forecast margin on BurstGPT cost 5.1–8.5× at 99%; 'bursts do not grow with the forecast' is our explanation, not tested", "project/decisions.md D106, D107 addendum; §6 Further checks", "nr")],
 "b73": [("99.9% ≈ one short minute a day; 100% not separable from 99.9% (bursty); steady stops at 99%", "0.001 × 1,440 = 1.44; §6", "nr")],
 "b74": [("interpolation, like days and main shift policy written before viewing results; two later analyses labelled", "D72, D96, D113; §6.4 and §7 openings", "nr")],
 "b75": [
  ("code charged busiest non-clean hours for P1", "project/decisions.md D113", "nr"),
  ("slide said about 46 servers; results file 54–59", "meetings/talk-script-2026-12-03.md:178", "nr"),
  ("drafts misstated the margin-grid step and copy-yesterday", "today's team checks (meetings/report-check-*-2026-12-11.md); D114 note", "nr"),
 ],
 "b77": [("each member's lesson", "meetings/talk-script-2026-12-03.md:134–138; board AI-95 — each member to confirm the wording", "v")],
 "b78": [("changed question 25 Nov after the check-in feedback and the 20 Nov meeting; pipeline, simulator, forecasters carried over", "project/decisions.md D90 — team to confirm", "nr")],
 "b79": [
  ("relay from 12 Nov; people decide method and scope questions", "project/decisions.md D51", "nr"),
  ("more than 80 decisions recorded (D25–D114)", "project/decisions.md", "nr"),
  ("repo reorganized; scheduled review switched off", "D57; D102", "nr"),
  ("one independent draft check found 13 wrong and 13 overstated statements", "project/decisions.md D114 note", "nr"),
  ("team lessons about AI and process", "AI-drafted; each member to confirm", "inf"),
 ],
 "b80": [("split by person, distinct files, non-author checks; cost was waiting", "AGENTS.md; schedule.md — team to confirm", "inf")],
 "b82": [("market and data length in week one; fewer parameters; lighter process; price-response evidence first", "§9 rewritten 11 Dec (Reina: 'the written ones are far from enough'); earlier §9 text", "nr")],
 "b83": [("five next steps, incl. grid-dependent margin (F2) and actual hourly intensity", "§9 rewritten 11 Dec (Reina: 'the written ones are far from enough'); proposals, not results", "inf")],
 "b84": [
  ("coordinated; set the question and rules with the team", "checkin-feedback; D90, D91, D96", "v"),
  ("ran the Chronos-2 forecasts for Azure chat on Colab", "D79 (fold 1, Phase A, Reina's Colab); folds 2–4 Reina's commits f7caee4, cedf257, 88a0a02. 'for Azure chat' added at 754c745", "nr"),
  ("designed the demand-shift extension", "Your own statement ('proposed no, designed yes'); D114 note", "me"),
 ],
 "b85": [("David's sentence", "Drafted in report/contrib-david.md; waiting for David's approval", "wait")],
 "b86": [("Steven's sentence", "Drafted in report/contrib-steven.md; waiting for Steven's approval", "wait")],
}
