"""What this file is for: the evidence behind each paragraph of the report (claim, source file, check status),
taken from the three independent checker reports of 11 Dec 2026, so that Reina can walk through the report with
the evidence beside the text. Keys are block ids from extract.py after the 11 Dec restructure (remapped by text; the earlier version is in walkthrough/checked-archive-2026-12-11.md) (Reina's AI, 11 Dec 2026).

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

E = {'b00': [("Abstract rewritten for newcomers (Reina, 12 Dec): plain sentences; 'A larger forecaster does not change "
          "this, and the grid matters more than the hour' restored at Reina's request and followed by the two-grid "
          'facts that explain it; numbers unchanged',
          'Numbers as before (verified); forecaster: Chronos-2 within about 7% on average, about the same at 99% '
          '(levels_*.csv, recomputed 12 Dec); not rechecked',
          'nr'),
         ("Abstract gap sentence reworded (Reina chose option A, 11 Dec): 'How many such servers a provider keeps "
          "depends on the reliability it promises, yet the studies … we found hold that promise fixed.'",
          "Wording only; the claim is the one the independent check verified with the 'we found' hedge; matches §1 "
          'Context (margin grows with reliability) and §2',
          'nr'),
         ("Fixed after the check: abstract: 'The studies … we found hold the service target fixed'",
          'independent check, 11 Dec ~23:20 (fresh verifier; recomputed from results files and source notes); fix not '
          'rechecked yet',
          'nr'),
         ('Abstract: gap sentence added; forecaster claim narrowed (within about 7%, same at 99%); 55–60 servers; grid '
          'claim stated as a two-grid comparison; limits sentence added',
          'Changed in the 11 Dec restructure (review fixes); not rechecked yet. Earlier checked text: '
          'walkthrough/checked-archive-2026-12-11.md; verified: independent check, 11 Dec ~23:20 (fresh verifier; '
          'recomputed from results files and source notes)',
          'v'),
         ("Fixed after the check: 'past 99% rises faster still' limited to the bursty chatbot",
          'independent check, 11 Dec (fresh verifier, recomputed from results files); fix rechecked by a second fresh '
          'verifier (11 Dec)',
          'vf'),
         ("'in electricity and in carbon': carbon per point also 2–3× above 95% (Azure ERCOT 4.1→9.9, PJM 4.5→10.9 kg)",
          'results/f1_shaped/steps_azure_chat_c0.1.csv, LightGBM like days, cols d_kg_co2_ERCOT_per_point / '
          'd_kg_co2_PJM_per_point',
          'v'),
         ("Abstract edits applied 11 Dec from Reina's page edit: 'requests arrived', 'Reliability going from…', "
          "'Building on these results…'; the method sentence split in two; 'the target share of minutes' (page edit); "
          "'measure its environmental impact as the carbon emitted by each hour's idle electricity'; the extension "
          "called 'a tentative solution' (Reina, 11 Dec)",
          "Wording only. Reina dropped 'exploratory' in the abstract; §7 still says it was approved after the main "
          "results were viewed (D111). 'If demand moves' keeps the assumed response visible",
          'v'),
         ("Opening sentence (rewritten 11 Dec at Reina's request): servers switched on in advance; the spare ones sit "
          'idle, drawing power',
          "Spare servers are idle by definition (§5); idle power 1.86 kW (params.yaml:44–52). 'many of them' was "
          'avoided: at 99% the steady chatbot has about 9 spare of about 59 (407 kWh ÷ 1.86 kW ÷ 24 h)',
          'v'),
         ('215 → 407 kWh a day, 90% → 99%',
          'results/f1_shaped/levels_azure_chat_c0.1.csv (LightGBM, 15 May 222.1 / 16 May 208.0 at 90%; 406.1 / 407.0 '
          'at 99%); submission/f1-final-metrics.tex:79',
          'v'),
         ('adds 60–66 kg CO₂ a day',
          'results/f1_shaped/levels_azure_chat_c0.1.csv: ERCOT 127.06 − 66.97; PJM 140.22 − 74.14',
          'v'),
         ('group of about 60 servers', 'results/f1_shaped/levels_azure_chat_c0.1.csv mean_servers_on 54.4–58.8', 'v'),
         ('each point above 95% costs 2–3× one below',
          'results/f1_shaped/steps_azure_chat_c0.1.csv: 11.3 / 15.0 vs 31.8 / 31.1 kWh per point',
          'v'),
         ('larger forecaster does not change this; grid matters more than hour',
          'results/f1_shaped/levels_azure_chat_c0.1.csv Chronos-2 vs LightGBM; results/f1_shaped/dirtiest_share_*.csv; '
          'submission/f1-final-metrics.tex:92–93',
          'v'),
         ('roughly 1% idle carbon per 1% demand moved (exploration)',
          'results/exploration/shift_v2/analysis_summary.csv + results/exploration/shift_v2/analysis_params.csv: '
          'medians 0.75, 0.87, 1.02, 1.47',
          'v')],
 'b01': [("Reworded 11 Dec from Reina's page edit; 'LLM' spelled out on first use",
          'Wording only; the facts and sources below are unchanged',
          'v'),
         ('Servers take minutes to start; providers forecast and keep a margin',
          'Context, written as background; mirrors protocol-amendment-v0.6.md §1',
          'inf')],
 'b02': [("Fixed after the check: LBNL 10–20% now stated as LBNL's assumption, with its note that data are lacking",
          'independent check, 11 Dec (fresh verifier, recomputed from results files); fix rechecked by a second fresh '
          'verifier (11 Dec)',
          'vf'),
         ('Google: planned capacity about 18% and 33% above average demand in two clusters, because the load forecast '
          'is uncertain',
          'Radovanović et al. §IV, read in full by Steven (report/source-notes-steven.md §2)',
          'v'),
         ("'may use only 10–20% of their computing capacity, like ordinary enterprise servers' (was 'busy only 10–20% "
          "of the time')",
          "LBNL 2025 Update §3.4.3, full text: inference utilisation 'may be similar to … enterprise data centers', "
          "assumed 10% (2014) → 20% (2030); Steven's finding, meetings/report-check-steven-2026-12-11.md",
          'v'),
         ('US data centers 4.7% of US electricity in 2024; may use 11.8% by 2030 (reference case) [Smith et al., LBNL '
          '2026]',
          'LBNL-2001758 (doi 10.71468/P1RP4F), full text read 11 Dec: p.4 executive summary; p.5 Section 2. Added at '
          "Reina's request (motivation)",
          'v'),
         ('AI servers sized for peak demand; outside the peak often waiting, perhaps busy only 10–20% of the time',
          "LBNL-2001758 §3.4.3 p.20–21: inference 'provisioned for peak usage… outside of those peak periods, servers "
          "may operate at relatively low utilization rates'; utilization similar to enterprise conventional servers, "
          '10% (2014) to 20% (2030); report notes a lack of verifiable data. Added 11 Dec',
          'v'),
         ('at Google, idle machines held ready ≈10% of the energy of a typical Gemini text prompt [Elsworth]',
          'project/decisions.md:99 (D27 full-text check: provisioned idle machines are 10% of the 0.24 Wh median '
          "Gemini Apps text prompt); number added 11 Dec in place of 'a recognized part'",
          'v'),
         ("Reworded 11 Dec from Reina's page edit; citations [11, 10, 8] kept",
          'Wording only; the facts and sources below are unchanged',
          'v'),
         ('idle 8×H100 server ≈ 1.86 kW, measured on an idle node [Latif]',
          "params.yaml:44–52; checker asked for the 'idle node' wording, added",
          'vf'),
         ('reserved idle capacity is part of per-request energy [Elsworth]',
          'data-review-checklist.md:26 (§4.1, about 10%)',
          'v'),
         ('Rewritten 11 Dec (Reina): providers do not state reliability in our terms; tiers read as an inferred '
          "example. Flex: 'slower response times and occasional resource unavailability' (429 error); batch: results "
          "within 24 hours; Azure priority / provisioned: 'defined latency target per model'; provisioned: 'reserves "
          "that amount of compute and holds it for your deployment'",
          'provider pages re-fetched 11 Dec (OpenAI flex, OpenAI batch, Azure deployment types); quotes checked by '
          "Reina's AI against the saved pages",
          'v'),
         ('no tier states electricity or carbon', '0 hits for carbon / emission / renewable on all four pages', 'v')],
 'b03': [("Average-intensity sentence removed (Reina's page edit, 12 Dec); average vs marginal stays in §1 Focus and "
          'scope, §2, §3 and §7.3',
          'Wording only; Reina wrote it',
          'me'),
         ('Extension teaser dropped; average vs marginal intensity stated up front',
          'Changed in the 11 Dec restructure (review fixes); not rechecked yet. Earlier checked text: '
          'walkthrough/checked-archive-2026-12-11.md; verified: independent check, 11 Dec ~23:20 (fresh verifier; '
          'recomputed from results files and source notes)',
          'v'),
         ('Vision added 11 Dec (Reina): shifting some AI work toward cleaner hours, explored in §7',
          'Statement of aim; the evidence for the extension is in §7 (D111–D114)',
          'inf'),
         ('Grid mix differs by place and hour',
          'Background statement; the data for it are in §4 (profiles.csv)',
          'inf')],
 'b04': [('Gap: studies fix one service target; none prices each reliability level; grid planners face the same choice',
          '§2 Related work; lin2024exploding §3 (source-notes-grid.md); verified: independent check, 11 Dec ~23:20 '
          '(fresh verifier; recomputed from results files and source notes)',
          'v')],
 'b05': [("Reina's page edit, 12 Dec: 'rather than'; level list in parentheses", 'Wording only; Reina wrote it', 'me'),
         ('Reliability defined as a capacity measure, not delay or SLA availability',
          'Changed in the 11 Dec restructure (review fixes); not rechecked yet. Earlier checked text: '
          'walkthrough/checked-archive-2026-12-11.md; verified: independent check, 11 Dec ~23:20 (fresh verifier; '
          'recomputed from results files and source notes)',
          'v'),
         ("'the last two only for the bursty chatbot'", "Steven's finding; Azure stops at 99% (§5 Test design)", 'v'),
         ("'defined as the target share'; 'on two US grids' (Reina's page edit, 11 Dec)",
          'wording only; same definition as abstract and §5 (target vs achieved reliability)',
          'v'),
         ('five levels; three questions',
          'protocol-amendment-v0.6.md §3–5; submission/f1-final-metrics.tex:27–46',
          'v')],
 'b06': [("Reina's page edit, 12 Dec: 'the steady chatbot' (no 'below')", 'Wording only; Reina wrote it', 'me'),
         ("'steady chatbot' and 'bursty chatbot' tied to Azure chat and BurstGPT",
          'Changed in the 11 Dec restructure (review fixes); not rechecked yet. Earlier checked text: '
          'walkthrough/checked-archive-2026-12-11.md; verified: independent check, 11 Dec ~23:20 (fresh verifier; '
          'recomputed from results files and source notes)',
          'v'),
         ('Fixed after the check: copy-yesterday named as a simple reference',
          'independent check, 11 Dec (fresh verifier, recomputed from results files); fix rechecked by a second fresh '
          'verifier (11 Dec)',
          'vf'),
         ('tune day then test day; two traces; two grids',
          'protocol-amendment-v0.6.md §3–5; submission/f1-final-metrics.tex:27–46; EIA-930',
          'v'),
         ("'Providers do not publish what each level of reliability costs' (rewritten 11 Dec)",
          '§1 provider pages: tiers state no reliability share or electricity; inference',
          'v'),
         ("'Only the margin changes between reliability levels'",
          '§5 Figure 2 caption; params.yaml (margin is the only per-level setting)',
          'v'),
         ('two forecasters compared, LightGBM and Chronos-2', '§5 Forecasters; results/f1_shaped/levels_*.csv', 'v'),
         ('tentative extension, §7', 'project/decisions.md D111–D114', 'v')],
 'b07': [("Reina's page edit, 12 Dec: 'We focus on the margin'", 'Wording only; Reina wrote it', 'me'),
         ("Reworded (Reina chose option A, 12 Dec): 'These totals include the servers … but they treat that margin as "
          "fixed. We focus on it, and on how it grows with the reliability the provider promises.'",
          'Wording only; same claim as before',
          'nr'),
         ("Reina's page edit, 11 Dec: 'usually measures'", 'wording only', 'v'),
         ('Rewritten 11 Dec in the usual research sense: focus = the part studied, placed among other AI-energy work '
          '(LBNL totals, per-request energy, EcoServe); scope = what is covered and what is left out, with the reason. '
          'Limitations stay in §9. Citations reuse sources already checked',
          'Reina asked to evaluate it against research usage; not rechecked',
          'nr'),
         ("steady chatbot likely understates; bursty one is an upper bound; 'servers switched on'",
          "David's finding, meetings/report-check-david-2026-12-11.md",
          'v'),
         ("scope cut to one sentence plus pointer to §9 (11 Dec); 'likely understate' kept",
          'same source as before; limits now listed in §9',
          'v'),
         ("average intensity, no cooling / start-up / embodied → 'likely understate'",
          "protocol-amendment-v0.6.md:15 ('likely understates'); first draft said 'lower bound', fixed",
          'vf'),
         ('about 55–60 servers on average',
          'results/f1_shaped/levels_azure_chat_c0.1.csv 54.4–58.8; protocol-amendment-v0.6.md:39',
          'v')],
 'b08': [("Reina's page edit, 12 Dec: ', not money,' dropped from (1); (3) kept as option B",
          'Wording only; Reina wrote it',
          'me'),
         ("(3) reworded (Reina chose option B, 12 Dec): 'Where and when the extra carbon is emitted: on our two grids, "
          'the choice of grid changes the carbon of extra reliability more than the hours in which the extra servers '
          "run.'",
          'Wording only; same scoped claim (§7.1 The grid and the hour)',
          'nr'),
         ("'A price list of reliability' replaced: 'The cost of each reliability level in idle electricity and carbon, "
          "not money' (Reina, 12 Dec)",
          'Wording only; the study measures no money cost (§1 Focus and scope)',
          'nr'),
         ('Contributions trimmed: numbers left to the abstract and results; grid claim narrowed to these two grids',
          'Changed in the 11 Dec restructure (review fixes); not rechecked yet. Earlier checked text: '
          'walkthrough/checked-archive-2026-12-11.md; verified: independent check, 11 Dec ~23:20 (fresh verifier; '
          'recomputed from results files and source notes)',
          'v'),
         ('Rewritten 11 Dec to lead with results: 215→407 kWh, +60–66 kg/day (22–24 t/yr), 2–3× per point above 95%, '
          'rising to 99.9% (bursty), PJM ≈1.10× ERCOT, dirtiest-hours share 22–34% vs 26–28% even spread, ~1% per 1% '
          'moved',
          "same numbers as the abstract and §6/§7, verified there (David's check 11 Dec; independent checks); wording "
          'not rechecked',
          'nr'),
         ('contribution (4) now says the shift is assumed',
          "Steven's finding, meetings/report-check-steven-2026-12-11.md",
          'v'),
         ('Four contributions', 'Summary of §6–§8; each number is checked where it first appears', 'inf')],
 'b09': [('Roadmap updated to the new section order',
          'Changed in the 11 Dec restructure (review fixes); not rechecked yet. Earlier checked text: '
          'walkthrough/checked-archive-2026-12-11.md; verified: independent check, 11 Dec ~23:20 (fresh verifier; '
          'recomputed from results files and source notes)',
          'v'),
         ('Roadmap', 'Section numbers from main.aux', 'v')],
 'b10': [('Latif (idle power), Elsworth (per-request energy)', 'data-review-checklist.md:26', 'v'),
         ("DynamoLLM, EcoServe; 'hold the service target fixed'",
          'meetings/new-focus-options-2026-11-24.md:9–19 (abstract level only)',
          'v')],
 'b11': [('SageServe: hourly forecasts, saves GPU-hours vs reactive',
          'background/industry-practice.md (full text: ARIMA hourly, 20–24% fewer instance-hours)',
          'v'),
         ('Chronos-2 forecasts without training', 'models.md:82', 'v')],
 'b12': [("Fixed after the check: FREESH: 'in the parts we read' restored (only about 70% read)",
          'independent check, 11 Dec ~23:20 (fresh verifier; recomputed from results files and source notes); fix not '
          'rechecked yet',
          'nr'),
         ("'in the parts we read' replaced with 'As far as we found' (FREESH read about 70%); 'data centers' spelling",
          'Changed in the 11 Dec restructure (review fixes); not rechecked yet. Earlier checked text: '
          'walkthrough/checked-archive-2026-12-11.md; verified: independent check, 11 Dec ~23:20 (fresh verifier; '
          'recomputed from results files and source notes)',
          'v'),
         ('Topcu: fixed number of servers, fixed latency targets, no forecasting',
          'meetings/topcu-novelty-check-2026-11-30.md:7–15',
          'v'),
         ('CASA: serverless trade-off', 'meetings/stage1-review-reina-2026-11-30.md:12 (abstract only)', 'v'),
         ("FREESH: forecasts, one fixed target, 'in the parts we read'",
          'topcu-novelty-check:19–23 (about 70% read; marginal emissions)',
          'vf'),
         ('none sweeps the reliability level', 'Same notes; a claim about the papers read, not a full survey', 'inf')],
 'b13': [("David's page edit (12 Dec): 'The first three move jobs that can wait' removed; Google sentence and "
          'extension sentence reworded (moving demand also changes how many idle servers stay on)',
          "David's own wording; ticked by David",
          'me'),
         ("Fixed after the check: 'All of these' → 'The first three move jobs that can wait'",
          'independent check, 11 Dec ~23:20 (fresh verifier; recomputed from results files and source notes); fix not '
          'rechecked yet',
          'nr'),
         ("Moving-computing paragraph rewritten with Steven's precise wordings and Sukprasert et al. (EuroSys 2024)",
          'Changed in the 11 Dec restructure (review fixes); not rechecked yet. Earlier checked text: '
          'walkthrough/checked-archive-2026-12-11.md; verified: independent check, 11 Dec ~23:20 (fresh verifier; '
          'recomputed from results files and source notes)',
          'v'),
         ('plain-wording pass, 11 Dec (no number or claim changed)', 'wording only', 'v'),
         ('Zheng 2020 (curtailed power across datacenters)',
          'Steven read the full text (S1, report/source-notes-steven.md): citation accurate',
          'vf'),
         ('Radovanovic 2023 (capacity limits in dirty hours)',
          'Steven read the full text (S1, report/source-notes-steven.md): citation accurate; description from memory '
          'confirmed',
          'vf'),
         ('Wiesner 2021 (delaying jobs that can wait)',
          'Steven read the full text (S1, report/source-notes-steven.md): citation accurate (slightly narrow: also '
          'moves scheduled jobs earlier)',
          'vf'),
         ('providers already price waiting',
          'OpenAI Batch, OpenAI flex, Anthropic batch pages re-fetched 11 Dec; D114',
          'v')],
 'b14': [("David's page edit (12 Dec): herding sentence reworded; closing contrast now 'They weigh reliability against "
          "grid capacity on the grid's side; we measure its cost on the data center's side'; average-intensity "
          'sentence removed',
          "David's own wording; ticked by David",
          'me'),
         ("Fixed after the check: Lin et al.: '25% more data center capacity' (not number of data centers)",
          'independent check, 11 Dec ~23:20 (fresh verifier; recomputed from results files and source notes); fix not '
          'rechecked yet',
          'nr'),
         ('Lin & Chien 2023: shifting together raises grid carbon; PlanShare 11.6–12.6% vs 3.2–5.4%',
          'source-notes-grid.md (abstract, §3, verbatim); verified: independent check, 11 Dec ~23:20 (fresh verifier; '
          'recomputed from results files and source notes)',
          'v'),
         ('Lin et al. 2024: EirGrid ≤8 h/yr (99.9%); 80% reliable → 25% more data center capacity',
          'source-notes-grid.md (§3, §3.2, verbatim); verified: independent check, 11 Dec ~23:20 (fresh verifier; '
          'recomputed from results files and source notes)',
          'v')],
 'b15': [('two services, one week, 27.3 M chat requests, 12–18 May 2024', 'data/README.md:21, 28', 'v'),
         ('weight 0.47; input token costs about half', 'params.yaml:36–42, 60–73 (3.39e-5 / 7.24e-5)', 'v')],
 'b16': [('Fixed after the check: 5.29 million is both files; conversation log 235,279 requests; scaled on training '
          'days',
          'independent check, 11 Dec (fresh verifier, recomputed from results files); fix rechecked by a second fresh '
          'verifier (11 Dec)',
          'vf'),
         ('ChatGPT and GPT-4 traffic on Azure; first two files, 121 days, 5.29 M requests; conversation log only',
          "sources.md:10; protocol-amendment-v0.6.md:45. First draft said 'over four months' and 'conversation "
          "traffic', fixed",
          'vf'),
         ("trace clock; weekends inferred; scaled to Azure chat's server need; upper bound",
          'protocol-amendment-v0.6.md:15, 45–47',
          'v')],
 'b17': [("David's page edit (12 Dec): 'Both are dirtiest in the evening, ERCOT also early in the morning' removed",
          "David's own wording; ticked by David",
          'me'),
         ("'constant factor' corrected: about 6% on average; PJM gap 2.6–8.5% by hour "
          '(data/carbon/em_crosscheck/README.md)',
          'Changed in the 11 Dec restructure (review fixes); not rechecked yet. Earlier checked text: '
          'walkthrough/checked-archive-2026-12-11.md; verified: independent check, 11 Dec ~23:20 (fresh verifier; '
          'recomputed from results files and source notes)',
          'v'),
         ('Electricity Maps cross-check: ours about 6% higher; ERCOT shape identical; 5 of 6 PJM dirtiest hours; PJM '
          'best at +1 h, unexplained',
          "data/carbon/em_crosscheck/README.md, summary.csv (Steven S3, 1 Dec; checker Reina's AI)",
          'v'),
         ('average intensity, as Wiesner et al., who judge marginal too uncertain',
          'Wiesner et al. §3.4, read in full by Steven (source notes §3)',
          'v'),
         ('PJM cleanest at night and in the morning; ERCOT also dirty early morning',
          'David recomputed from data/carbon/profiles.csv, meetings/report-check-david-2026-12-11.md',
          'v'),
         ('plain-wording pass, 11 Dec (no number or claim changed)', 'wording only', 'v'),
         ('EIA-930 + 2023 EIA factors: coal 1,048, gas 435, petroleum 1,116, others 0',
          'data/carbon/README.md:18–20',
          'v'),
         ('weekday and non-weekday (weekends + Memorial Day) profiles',
          "data/carbon/README.md:22. First draft said 'weekend', fixed",
          'vf'),
         ('ERCOT 270–364, cleanest late morning; PJM 331–368, cleanest at night; both dirtiest in the evening',
          'data/carbon/profiles.csv weekday (min 10:00 and 03:00; max 20–21)',
          'v'),
         ("David's sign-off on the carbon inputs",
          'Signed off 2 Dec (project/board.md:104); files unchanged (sha256 all OK, '
          'meetings/signoff-prep-david-2026-12-11.md); README line 50 is stale',
          'v')],
 'b18': [('Pointer to Table 1', '—', 'v')],
 'b19': [('1.86 kW measured; 2.7 kW assumed upper range [Oviedo]', 'params.yaml:44–52', 'v'),
         ('9,000 tok/s (TensorRT-LLM + ML.ENERGY, Llama 3.1 70B, latency target); 0.47 from the TensorRT-LLM fit',
          "params.yaml:27–42. First draft said 'same benchmarks' for 0.47, fixed",
          'vf'),
         ('10-minute start-up / lead time [SageServe]', 'sources.md:20; background/industry-practice.md', 'v')],
 'b20': [('weekday profiles; six dirtiest marked',
          'figures/fig3_grid.py:10–21 reads data/carbon/profiles.csv; checker re-ran it, PNG identical',
          'v')],
 'b21': [("S_t written for readers (Reina, 11 Dec): K = 300C named as one server's capacity per interval; max(·,0) "
          'said in words; N_t and spare servers in words',
          'Same formula as src/simulator.py:91, 94 (ceil(max(f+m,0)/(capacity*300)); spare = max(servers - '
          'ceil(actual/(capacity*300)), 0)); not rechecked',
          'nr'),
         ('formulas trimmed 11 Dec: only servers-on displayed; achieved reliability defined once (Metrics)',
          'wording/layout; same definitions as meetings/metrics-formulas-2026-12-03.md',
          'v'),
         ('servers-on and spare-server formulas now displayed', 'layout only', 'v'),
         ('S_t formula, short minute, 1,440 minutes, N_t, spare',
          'submission/f1-final-metrics.tex:42–53; src/simulator.py',
          'v')],
 'b22': [("workflow boxes; shift 'changes the trace, adjusts the forecast, re-tunes the margin'",
          "submission/f1-final-metrics.tex:40–59; models.md; src/shift.py:17–20 ('adjusts the forecast' was added "
          'after check 2)',
          'vf')],
 'b23': [('LightGBM inputs: 11 lags, day-ago value, time of day; predicts the change', 'models.md:69–70', 'v'),
         ('Chronos-2 zero-shot; copy-yesterday', 'models.md:82; submission/f1-final-metrics.tex', 'v'),
         ('forecaster energy 0.08 Wh/test day, about a million times smaller',
          'submission/f1-final-metrics.tex:106 (0.08 Wh vs 126 kWh ≈ 1.6 × 10⁶)',
          'v')],
 'b24': [('Reason sentence made concrete (12 Dec): an hour-of-day margin needs, for each hour, enough past forecast '
          "errors to estimate e_h; BurstGPT has 28 training days, Azure chat 2-3. Reina's page edit applied: 'compare "
          "the chatbots not by size but by the shape of their cost curves'",
          'Training days: models.md:42 and :55; protocol.md amendment v0.7 item 1; not rechecked',
          'nr'),
         ('Reasons added (Reina, 12 Dec): rules differ because of training-data length (Azure too few days for an '
          'hourly error shape); chosen before the levels were run so results could not steer the choice',
          'protocol.md amendment v0.7 item 1 (reason: Azure has too few training days to learn an hourly error shape); '
          'decided before any F1 result was viewed (v0.7 header); not rechecked',
          'nr'),
         ('Confound sentence added: different margin rules, so chatbots compared by shape, not size',
          'Changed in the 11 Dec restructure (review fixes); not rechecked yet. Earlier checked text: '
          'walkthrough/checked-archive-2026-12-11.md; verified: independent check, 11 Dec ~23:20 (fresh verifier; '
          'recomputed from results files and source notes)',
          'v'),
         ('Plain-wording pass for submission (Reina, 11 Dec): no internal records, no AI phrasing; same facts',
          'wording only; not rechecked',
          'nr'),
         ("Fixed after the check: 'before viewing any result of the reliability runs' (earlier results had been seen)",
          'independent check, 11 Dec (fresh verifier, recomputed from results files); fix rechecked by a second fresh '
          'verifier (11 Dec)',
          'vf'),
         ("0.001 grid for Azure only; BurstGPT in steps of 1/100 of one server's 5-min capacity",
          "src/shaped.py:49; src/simulator.py:127; David's finding (was wrong)",
          'v'),
         ('plain-wording pass, 11 Dec (no number or claim changed)', 'wording only', 'v'),
         ('Azure M = cF; BurstGPT M = e_h + c (99th percentile of copy-yesterday errors); fixed before results',
          'submission/f1-final-metrics.tex:40; project/decisions.md D96',
          'v'),
         ('smallest c on 0.001 grid; ≤10/5/1/0.1% short; none for 100%',
          'submission/f1-final-metrics.tex:41; protocol-amendment-v0.6.md:40',
          'v')],
 'b25': [("'does not dominate' reworded (Reina, 12 Dec): rounding up adds at most one extra server per interval, small "
          'next to the 55-60 servers on',
          'true by construction of S_t (ceiling adds < 1 server); wording not rechecked',
          'nr'),
         ("Results moved out of Methods (Reina, 12 Dec): the 'lands within four points' sentence and Table 2 moved to "
          "the start of Results; '(100% is left open)' removed",
          'Methods now describes design only; numbers unchanged; not rechecked',
          'nr'),
         ('tuned margin lands within about 4 points at 90 and 95%, within 2 at 99%; misses both ways',
          'results/runs_shaped.csv (lgbm; chat scale 0.1 folds 1–2; burstgpt_conv folds 4, 8, 13, 16); achieved = 1 − '
          'short_minute_pct (a fraction)',
          'v'),
         ("'servers switched on on average'", "Table 2 mean servers on 54–59; David's finding", 'v'),
         ("'learned' forecasters are trained (Chronos-2 is not)",
          "models.md:82. First draft said 'each forecaster', fixed",
          'vf'),
         ('like-day rule (r ≥ 0.9, total within 15%); 15 and 16 May; ≈3 short minutes at 99.9%',
          'protocol-amendment-v0.6.md:28, 37',
          'v'),
         ('BurstGPT: 4 like days, 28-day training, run to 100% and left open',
          'data/processed/folds.csv; protocol-amendment-v0.6.md:48. Fixed for consistency with §6',
          'vf'),
         ('servers for Azure chat at ten times demand, 55–60 servers', 'protocol-amendment-v0.6.md:39', 'v')],
 'b26': [('idle electricity displayed in words: 1.86 kW × spare server-hours',
          'wording/layout; same definitions as meetings/metrics-formulas-2026-12-03.md',
          'v'),
         ('idle-electricity formula now displayed', 'layout only', 'v'),
         ('plain-wording pass, 11 Dec (no number or claim changed)', 'wording only', 'v'),
         ('E formula; ERCOT UTC−5, PJM UTC−4; trace hour for BurstGPT', 'submission/f1-final-metrics.tex:56–59', 'v')],
 'b27': [("Reina's page edit (12 Dec): benchmark clause reworded", "Reina's own wording", 'me'),
         ("Results moved out of Methods (Reina, 12 Dec): Table reference replaced by the design reason; '(all three "
          "give the same answer)' removed (outcome reported in Results)",
          'wording only; not rechecked',
          'nr'),
         ('Plain-wording pass for submission (Reina, 11 Dec): no internal records, no AI phrasing; same facts',
          'wording only; not rechecked',
          'nr'),
         ("Fixed after the check: robustness test run on electricity and on both grids' carbon, same verdicts "
          '(checked: robustness_*.csv)',
          'independent check, 11 Dec (fresh verifier, recomputed from results files); fix rechecked by a second fresh '
          'verifier (11 Dec)',
          'vf'),
         ('displays cut to reliability, cost per point, dirtiest share, written in words; interpolation, carbon and '
          'robustness in prose',
          'wording/layout; same definitions as meetings/metrics-formulas-2026-12-03.md',
          'v'),
         ('formulas for R, CO2, interpolation, cost per point, not separable, robustness, dirtiest share',
          'meetings/metrics-formulas-2026-12-03.md; src/f1_analysis.py:30–52 (carbon interpolated like kWh; dirtiest '
          'share from tuned runs)',
          'v'),
         ('plain-wording pass, 11 Dec (no number or claim changed)', 'wording only', 'v'),
         ("robustness verdict 'tested on idle electricity'",
          "src/f1_analysis.py robustness(..., value='d_idle_kwh_per_point')",
          'v'),
         ('interpolation, never extrapolated, mean over like days', 'submission/f1-final-metrics.tex:61–63', 'v'),
         ("robustness rule 'in total and on every Azure like day / ≥75% BurstGPT days'",
          "submission/f1-final-metrics.tex:68. 'in total and' was missing, fixed",
          'vf'),
         ('flat benchmark 27.8% / 26.3%, added after the first look',
          'data/carbon/profiles.csv weekday 0.2780 / 0.2626; project/decisions.md D103 (approved 3 Dec, after the 2 '
          'Dec first look)',
          'vf')],
 'b28': [("'for whether the cost rises' dropped (Reina, 12 Dec): it misstated the test, which checks whether each step "
          'costs more per point than the one before',
          'deletion only',
          'me'),
         ('Results are descriptive over 2–4 days; no CIs; robustness test stands in',
          'Methods design; Table 2; verified: independent check, 11 Dec ~23:20 (fresh verifier; recomputed from '
          'results files and source notes)',
          'v')],
 'b29': [('Moved from Methods (Reina, 12 Dec): same sentence as before, ending now points to the interpolation in '
          'Methods',
          'Numbers match Table 2 (verified table, b30): 90%: 85.8-92.5, 95%: 91.9-96.7, 99%: 97.5-99.5; wording of the '
          'last clause not rechecked',
          'nr')],
 'b30': [('Table: achieved reliability per target, ranges over like test days (85.8–90.0, 91.9–96.0, 98.3–99.4; '
          '88.1–92.5, 93.0–96.7, 97.5–99.5, 98.8–100, 99.5–100)',
          'results/runs_shaped.csv (lgbm; chat scale 0.1 folds 1–2; burstgpt_conv folds 4, 8, 13, 16); achieved = 1 − '
          'short_minute_pct (a fraction)',
          'v')],
 'b31': [],
 'b32': [("Page edit (12 Dec, unsigned): per-point carbon numbers dropped; 'carbon rises the same way on both grids'",
          'deletions and rewording; numbers unchanged; not rechecked',
          'nr'),
         ("'about 60' changed to 'about 55–60' servers",
          'Changed in the 11 Dec restructure (review fixes); not rechecked yet. Earlier checked text: '
          'walkthrough/checked-archive-2026-12-11.md; verified: independent check, 11 Dec ~23:20 (fresh verifier; '
          'recomputed from results files and source notes)',
          'v'),
         ('Figure 3 now described as the minute-by-minute view',
          'fig1_steady.py: two-hour close-up, not a cost curve',
          'v'),
         ('plain-wording pass, 11 Dec (no number or claim changed)', 'wording only', 'v'),
         ('carbon per point 4–5 kg (90→95), 10–11 kg (95→99), either grid',
          'results/f1_shaped/steps_azure_chat_c0.1.csv, LightGBM like days, cols d_kg_co2_ERCOT_per_point / '
          'd_kg_co2_PJM_per_point: ERCOT 3.6–4.7, 9.7–10.0; PJM 3.9–5.2, 10.7–11.0',
          'v'),
         ('215 → 407 kWh', 'results/f1_shaped/levels_azure_chat_c0.1.csv; submission/f1-final-metrics.tex:79', 'v'),
         ('11–15 kWh/pt (90→95), about 31 (95→99), 2–3×',
          'results/f1_shaped/steps_azure_chat_c0.1.csv: 11.3 / 15.0; 31.8 / 31.1',
          'v'),
         ('rise holds on both like days',
          'results/f1_shaped/robustness_azure_chat_c0.1.csv, LightGBM 95→99: holds, share 1.0',
          'v'),
         ('+60 kg ERCOT, +66 kg PJM', 'results/f1_shaped/levels_azure_chat_c0.1.csv', 'v'),
         ("22–24 tonnes a year 'if every day were like the two test days'",
          'derived: 60 × 365, 66 × 365; qualifier added after check 1',
          'vf')],
 'b33': [("Page edit (12 Dec, unsigned): reordered; 'on average' kept before 'about 7% less' because one Azure day "
          'reached 11%',
          'levels CSVs (recomputed 12 Dec: -6.9%/-6.8%, one day 11%); not rechecked',
          'nr'),
         ("Fixed after the check: 'on average about 7% less' (one day is 11%)",
          'independent check, 11 Dec ~23:20 (fresh verifier; recomputed from results files and source notes); fix not '
          'rechecked yet',
          'nr'),
         ("'need about the same margin' narrowed: same at 99%; Chronos-2 about 7% less at 95% (262 vs 281) and at 90% "
          'on 16 May (194 vs 208)',
          'Changed in the 11 Dec restructure (review fixes); not rechecked yet. Earlier checked text: '
          'walkthrough/checked-archive-2026-12-11.md; verified: independent check, 11 Dec ~23:20 (fresh verifier; '
          'recomputed from results files and source notes)',
          'v'),
         ('copy-yesterday about a third more on 16 May at 90 and 95% (284 vs 208; 370 vs 283 kWh)',
          'results/f1_shaped/levels_azure_chat_c0.1.csv naive_yday and lgbm rows, 2024-05-16',
          'v'),
         ("'the two learned forecasters' (copy-yesterday costs more)",
          "Steven's finding (was wrong in §8): levels_*.csv copy-yesterday rows",
          'v'),
         ('plain-wording pass, 11 Dec (no number or claim changed)', 'wording only', 'v'),
         ('Chronos-2 401 vs LightGBM 407 kWh at 99%',
          'results/f1_shaped/levels_azure_chat_c0.1.csv Chronos-2 99%: 401.24 / 401.29',
          'v'),
         ('copy-yesterday 99% unreadable: 15 May all runs >99% (606–1,125 kWh); 16 May none reached 99%',
          'results/runs_shaped.csv naive_yday folds 1–2; submission/f1-final-metrics.tex:93 corrected the same way. '
          'First draft was wrong',
          'vf'),
         ("'misses grow more slowly than demand' labelled exploratory",
          'submission/f1-final-metrics.tex:99; project/decisions.md D100',
          'vf')],
 'b34': [("Page edit (12 Dec, unsigned): '(mean of 2 like test days)' dropped; legend for * and -- kept so the table's "
          'marks stay explained',
          'caption only; not rechecked',
          'nr'),
         ('Chronos-2 194* / 262 / 401; copy-yesterday 284* / 370* / –',
          'levels_azure_chat_c0.1.csv: chronos2 90% 16 May only 193.6; 95% mean 272.2, 251.3; 99% 401.2, 401.3; '
          'naive_yday 15 May not observed, 16 May 99% not reached',
          'v'),
         ('Table values 215/281/407 kWh; 67/88/127 and 74/97/140 kg; servers 54/56/59',
          'results/f1_shaped/levels_azure_chat_c0.1.csv; submission/f1-final-metrics.tex:79–81',
          'v')],
 'b35': [('whole day: 90% run short 144 minutes, 99% run 8',
          "fig1_steady.py rerun 11 Dec by Reina's AI: prints 27 3 144 8",
          'v'),
         ("Figure 3 merged from David's branch: demand vs servers on at 90% and 99%, 15 May, 22:00–24:00; 'far fewer "
          "such minutes'",
          'figures/fig1_steady.py (prints 27 vs 3 short minutes in the window, per its docstring; not rerun here)',
          'v')],
 'b36': [("Page edit (12 Dec, unsigned): caption reworded; 'different scales / scaled upper bound' note dropped",
          'caption only; not rechecked',
          'nr'),
         ('bars average 2 and 2 (steady), 3, 4 and 3 (bursty)',
          "Steven's finding: five bars in fig_steps.pdf; steps_*.csv ok + like_day",
          'v'),
         ('plain-wording pass, 11 Dec (no number or claim changed)', 'wording only', 'v'),
         ("reads only LightGBM like-day 'ok' rows", 'figures/fig_steps.py:19; checker re-ran it, PNG identical', 'v'),
         ('means 13.1, 31.5 (Azure); 216.7, 521.0, 3,212.8 (BurstGPT)',
          'results/f1_shaped/steps_azure_chat_c0.1.csv; results/f1_shaped/steps_burstgpt_burstgpt_conv_c4.561e-05.csv',
          'v'),
         ("'bars average 2, 3, 4 and 3 days'", "added at 754c745 from the checker's suggestion", 'v')],
 'b37': [],
 'b38': [('Page edit (12 Dec, unsigned): LightGBM level list and per-point carbon numbers dropped (levels remain in '
          'Table 4)',
          'deletions and rewording; not rechecked',
          'nr'),
         ('Fixed after the check: copy-yesterday 6,120 kWh at 99% added (checked: levels_burstgpt mean)',
          'independent check, 11 Dec (fresh verifier, recomputed from results files); fix rechecked by a second fresh '
          'verifier (11 Dec)',
          'vf'),
         ('100% value flagged as not separable', "Steven's finding; tables/burstgpt.tex †", 'v'),
         ('Chronos-2 BurstGPT runs complete: 20 runs (4 folds × 5 levels), forecast hashes match',
          "David's walkthrough check, 11 Dec (meetings/walkthrough-check-david-2026-12-11.md on david/report, 7e04c65)",
          'v'),
         ('plain-wording pass, 11 Dec (no number or claim changed)', 'wording only', 'v'),
         ('carbon per point about 60–90, 150–210, 510–1,560 kg',
          'results/f1_shaped/steps_burstgpt_burstgpt_conv_c4.561e-05.csv, LightGBM like days, same cols: ERCOT '
          '57.1–88.1, 151.1–189.6, 506.3–1,422.3; PJM 63.1–91.0, 162.9–208.6, 556.8–1,564.3',
          'v'),
         ('2,564 / 3,582 / 5,666 / 8,589 / 10,063 kWh',
          'results/f1_shaped/levels_burstgpt_burstgpt_conv_c4.561e-05.csv LightGBM means',
          'v'),
         ("180–280, 480–600, 1,600–4,500 kWh/pt; rises 'up to 99.9%'",
          'results/f1_shaped/steps_burstgpt_burstgpt_conv_c4.561e-05.csv: 182–277, 480–603, 1,609–4,519; 99.9→100 not '
          "separable. 'every step' was fixed",
          'vf'),
         ('holds on ≥3 of 4 days (95→99, 99→99.9)',
          'results/f1_shaped/robustness_burstgpt_*.csv LightGBM, share 0.75',
          'v'),
         ('99.9 vs 100 not separable',
          'results/f1_shaped/steps_burstgpt_burstgpt_conv_c4.561e-05.csv status; protocol-amendment-v0.6.md:69',
          'v'),
         ('Chronos-2 5,670 vs 5,666', 'results/f1_shaped/levels_burstgpt_burstgpt_conv_c4.561e-05.csv', 'v')],
 'b39': [('Page edit (12 Dec, unsigned): last sentence reworded', 'wording only; not rechecked', 'nr'),
         ('plain-wording pass, 11 Dec (no number or claim changed)', 'wording only', 'v'),
         ('bursts and scaling explain the size; the shape is the finding',
          'Interpretation; scaling rule in protocol-amendment-v0.6.md:45–47',
          'inf')],
 'b40': [('plain-wording pass, 11 Dec (no number or claim changed)', 'wording only', 'v'),
         ('Table 3 values and days read (3/4/4/3/3)',
          'tables/make_tables.py from results/f1_shaped/levels_burstgpt_burstgpt_conv_c4.561e-05.csv; checker re-ran '
          'it: byte-identical',
          'v')],
 'b41': [("Figure 5 merged from David's branch: LightGBM and Chronos-2 by level, lines = means, dots = days",
          'figures/fig2_bursty.py; results/f1_shaped/levels_burstgpt_*.csv',
          'v')],
 'b42': [('Heading made descriptive',
          'Changed in the 11 Dec restructure (review fixes); not rechecked yet. Earlier checked text: '
          'walkthrough/checked-archive-2026-12-11.md; verified: independent check, 11 Dec ~23:20 (fresh verifier; '
          'recomputed from results files and source notes)',
          'v')],
 'b43': [("Page edit (12 Dec, unsigned): 'timing matters less'; bursty clause narrowed to PJM, since ERCOT's 24-28% is "
          'not above the even 27.8%',
          'f1 dirtiest-share CSVs; not rechecked',
          'nr'),
         ('Interpretations removed from Results (moved to Discussion, labelled untested)',
          'Changed in the 11 Dec restructure (review fixes); not rechecked yet. Earlier checked text: '
          'walkthrough/checked-archive-2026-12-11.md; verified: independent check, 11 Dec ~23:20 (fresh verifier; '
          'recomputed from results files and source notes)',
          'v'),
         ('sentence pointing to the new timing figure', 'wording', 'v'),
         ("'does not concentrate in' (was 'line up with')", "Steven's finding", 'v'),
         ('PJM ≈10% above ERCOT',
          'results/f1_shaped/levels_azure_chat_c0.1.csv ratio 1.10; submission/f1-final-metrics.tex:81',
          'v'),
         ('flat benchmark 27.8 / 26.3%', 'data/carbon/profiles.csv; D103', 'v'),
         ('LightGBM: Azure 27–28 / 22–23%; BurstGPT 24–28 / 26–34%',
          'results/f1_shaped/dirtiest_share_*.csv LightGBM rows: Azure 27.0–27.7 / 21.5–23.2; BurstGPT 23.8–27.9 / '
          '26.2–33.5. First draft used all-forecaster ranges, fixed',
          'vf')],
 'b44': [('Figure: extra kg per hour, 95→99% step, Azure LightGBM, mean of 15–16 May; 27% ERCOT, 22% PJM in dirtiest '
          'hours',
          'figures/fig_q3_timing.py; per-day shares 0.2761/0.2696 and 0.2169/0.2155 equal '
          'results/f1_shaped/dirtiest_share_azure_chat_c0.1.csv',
          'v')],
 'b45': [("new subsection 'Further checks': sensitivity and side tests moved out of 6.2 and 6.3 (11 Dec)",
          'structure only',
          'v')],
 'b46': [('plain-wording pass, 11 Dec (no number or claim changed)', 'wording only', 'v'),
         ("'unscaled Azure chat demand (one-tenth as many servers)', reworded from 'unscaled Azure fleet' on 11 Dec",
          'protocol-amendment-v0.6.md:39 (the main run scales demand ×10); '
          'results/f1_shaped/levels_azure_chat_c1.0.csv',
          'v'),
         ('2.7 kW scales by 1.45', '2.7 / 1.86 = 1.452; submission/f1-final-metrics.tex:101', 'v'),
         ('unscaled Azure chat and coding: same pattern, verdict inconclusive',
          'robustness_azure_chat_c1.0.csv, robustness_azure_coding_c0.1.csv; submission/f1-final-metrics.tex:100',
          'v')],
 'b47': [("'consistent with…' relabelled as an untested possibility",
          'Changed in the 11 Dec restructure (review fixes); not rechecked yet. Earlier checked text: '
          'walkthrough/checked-archive-2026-12-11.md; verified: independent check, 11 Dec ~23:20 (fresh verifier; '
          'recomputed from results files and source notes)',
          'v'),
         ('plain-wording pass, 11 Dec (no number or claim changed)', 'wording only', 'v'),
         ('single all-day margin 391 kWh at 99% (against 407), Azure chat, exploratory',
          'submission/f1-final-metrics.tex:99; results/f1_shaped/levels_azure_chat_c0.1.csv',
          'v'),
         ('moved from 6.1 into Further checks (11 Dec)', 'structure only', 'v')],
 'b48': [('Heading made descriptive',
          'Changed in the 11 Dec restructure (review fixes); not rechecked yet. Earlier checked text: '
          'walkthrough/checked-archive-2026-12-11.md; verified: independent check, 11 Dec ~23:20 (fresh verifier; '
          'recomputed from results files and source notes)',
          'v'),
         ('plain-wording pass, 11 Dec (no number or claim changed)', 'wording only', 'v'),
         ('5.1× LightGBM (28,704 vs 5,666); 8.5× Chronos-2 (48,072 vs 5,670); exploration',
          'results/exploration/f1_pct_burstgpt/; project/decisions.md D106; board AI-88. First draft mixed the two, '
          'fixed',
          'vf')],
 'b49': [("Caption label '(exploration)' changed to '(tentative)' (Reina, 11 Dec)",
          'Wording only; §7 text still says the extension was approved after the main results were viewed (D111)',
          'v'),
         ("Table 4 values; 'negative = less carbon'",
          'tables/make_tables.py from results/exploration/shift_v2/analysis_summary.csv + '
          'results/exploration/shift_v2/analysis_params.csv; checker re-ran it: byte-identical; sign convention '
          'checked',
          'v')],
 'b50': [("Caption label '(exploration)' changed to '(tentative)' (Reina, 11 Dec)",
          'Wording only; §7 text still says the extension was approved after the main results were viewed (D111)',
          'v'),
         ("script reads SUM + PAR at 99%; 'roughly follows'",
          "figures/fig4_shift.py; PNG re-made identical. 'follows' softened to 'roughly follows'",
          'vf')],
 'b51': [("Reworded from the provider's side (Reina chose option A, 12 Dec); same claim as before",
          'wording only',
          'nr'),
         ("Page edit (12 Dec, unsigned): surcharge example and the 'added after seeing the main results' sentence "
          "removed; the post-hoc disclosure remains in the Limitations (sec:limits) and 'tentative' in the "
          'Introduction and captions',
          'deletions only; not rechecked',
          'nr'),
         ("Opening leads with the break-even question; no longer calls an interpretation 'our main result'",
          'Changed in the 11 Dec restructure (review fixes); not rechecked yet. Earlier checked text: '
          'walkthrough/checked-archive-2026-12-11.md; verified: independent check, 11 Dec ~23:20 (fresh verifier; '
          'recomputed from results files and source notes)',
          'v'),
         ('plain-wording pass, 11 Dec (no number or claim changed)', 'wording only', 'v'),
         ("'exploratory and its results are tentative' (11 Dec)", 'label only; matches abstract and captions', 'v'),
         ('approved after the results, so exploratory', 'project/decisions.md D111', 'v')],
 'b52': [("Reina's page edit (12 Dec) with grammar smoothed: 'if we raised the price of some hours by a given amount'",
          'wording only; not rechecked',
          'nr'),
         ('Reordered for clarity (Reina chose option A, 12 Dec): missing elasticity first, then the assumed response '
          "(10% or 20% of each charged hour waits for one of the day's cleanest hours); same design as the Design "
          'paragraph',
          'wording only; matches protocol shift design (P1-P3, 10/20%, six cleanest hours)',
          'nr'),
         ('plain-wording pass, 11 Dec (no number or claim changed)', 'wording only', 'v'),
         ('assumed response; break-even framing', 'project/decisions.md D114 (Reina chose option 1)', 'v'),
         ("elasticity 'not measured or sourced'",
          "D114. First draft said 'did not find' with no search recorded, fixed",
          'vf')],
 'b53': [("Reina's page edit (12 Dec): reason for leaving out clean hours and the waiting-limit values cut from the "
          "policy part; 'on Azure chat' kept (BurstGPT's margin does not grow with the forecast); waiting limits now "
          "'12 or 24 hours' in the run count",
          'merged with the plainer mechanics; not rechecked',
          'nr'),
         ("Mechanics made plainer and busy-power sentence moved to the 'work itself' paragraph (Reina, 12 Dec); same "
          'design',
          'wording only; not rechecked',
          'nr'),
         ('Mechanics shortened (Reina, 12 Dec): repeating day, unmoved demand stays, forecast adjusted, margin '
          're-tuned, 750 runs, carbon per kW; same design',
          'src/shift.py header; wording only; not rechecked',
          'nr'),
         ("Restructured (Reina, 12 Dec): reasons for P3 moved next to the policy definitions; P2 now 'the six dirtiest "
          "hours' (the clean-hour exclusion never binds for P2); new: 'P1 can charge busy hours that are already "
          "clean'; why P3 leaves out clean hours; 'before seeing any shift results'",
          'src/shift.py hour_sets (clean and dirty ranked from the same profile; P3 ranks non-clean hours only); '
          'results/exploration/shift_v2/analysis_params.csv: chat P1 ERCOT charges 12-16 incl. clean 14-16, chat P3 '
          'PJM skips clean hour 15; D113; not rechecked',
          'nr'),
         ("Fixed after the check: 'may also switch off idle servers' (mechanism not isolated)",
          'independent check, 11 Dec (fresh verifier, recomputed from results files); fix rechecked by a second fresh '
          'verifier (11 Dec)',
          'vf'),
         ('day treated as repeating; destination = clean hours not charged; forecast lowered in charged hours, raised '
          'by the moved amount in clean hours',
          'David: src/shift.py:13–18, 78, 85, 126–133; D111, D113',
          'v'),
         ("open: David's review of the D112 exception in the shift-run file check (moved here when §5 Verification was "
          'dropped)',
          'project/decisions.md D112',
          'wait'),
         ('plain-wording pass, 11 Dec (no number or claim changed)', 'wording only', 'v'),
         ('P3 chosen as main before any result was viewed',
          "project/decisions.md D113 (Reina: 'both busyness and dirtiness should be taken into consideration')",
          'v'),
         ('why P3: a fixed share moves, so busy and dirty hours move more demand away from more carbon; P2 can charge '
          'quiet hours',
          'reasoning from the design (src/shift.py share of charged-hour demand); Reina and AI, 11 Dec',
          'v'),
         ('Azure chat busy hours hold the largest margins (margin = c × forecast)',
          '§5 Margin rules (M = cF); not claimed for BurstGPT',
          'v'),
         ("Design paragraph shortened 11 Dec ('spread evenly', '25 scenarios' dropped)", 'wording only', 'v'),
         ('P1 / P2 / P3 definitions; 10/20%; 12/24 h; even spread; unmovable demand stays',
          'project/decisions.md D113; src/shift.py:6–16 (busy hours from training days; clean / dirty from the grid '
          'profile)',
          'v'),
         ('forecast adjusted; margin re-tuned; simulator unchanged', 'src/shift.py:17–20', 'v'),
         ('25 scenarios, 750 runs; baseline reproduces main results',
          'results/exploration/shift_v2/runs_*.csv (250 + 500); D112; board',
          'v'),
         ('serving carbon per kW of busy power', 'D114; no sourced busy-power figure', 'v')],
 'b54': [("Page edit (12 Dec, unsigned): reworded; 90% and BurstGPT-PJM caveats dropped; 'busy-and-dirty rule' for P3",
          'numbers unchanged (analysis_summary.csv); not rechecked',
          'nr'),
         ("Fixed after the check: mixed combinations 'all on PJM'",
          'independent check, 11 Dec (fresh verifier, recomputed from results files); fix rechecked by a second fresh '
          'verifier (11 Dec)',
          'vf'),
         ('plain-wording pass, 11 Dec (no number or claim changed)', 'wording only', 'v'),
         ("at most ~9% of day's demand on average (11% on one day)",
          'results/exploration/shift_v2/analysis_params.csv: highest scenario mean 9.3%; one BurstGPT day 10.7%',
          'vf'),
         ('idle carbon cut up to ~9%', 'results/exploration/shift_v2/analysis_summary.csv: largest cut 8.8%', 'v'),
         ('P3 20% 24 h: 5–8%; ~8 kg and 120–130 kg at 99%',
          'results/exploration/shift_v2/analysis_summary.csv: 5.1–8.2%; 7.78 / 7.57 kg; 120.9 / 130.2 kg',
          'v'),
         ('same sign in 81 of 96 scenario-levels; 90% often unreadable; BurstGPT PJM above 99% mixed',
          'results/exploration/shift_v2/analysis_summary.csv (4 moved nothing; 11 mixed, mostly PJM; 44 of 48 rows at '
          '90% not observed)',
          'vf'),
         ('≈1% idle carbon per 1% moved; median 0.75–1.5',
          'recomputed from results/exploration/shift_v2/analysis_summary.csv + '
          'results/exploration/shift_v2/analysis_params.csv: 0.75, 0.87, 1.02, 1.47',
          'v'),
         ('mechanism not isolated; chat peak servers rose',
          'results/exploration/shift_v2/runs_chat_c0.1.csv: c 0.162→0.153, peak 83→94 (ERCOT P3 20% 24 h 99%). First '
          "draft said 'flattening the peak', contradicted, fixed",
          'vf')],
 'b55': [('Mechanisms for developers and consumers',
          'Proposals, not tested (caption says so); D114 scope: developers and consumers',
          'inf')],
 'b56': [('Page edit (12 Dec, unsigned): break-even spelled out (7.8 / 3.65 = 2.1 kW); average-intensity caveat '
          'dropped; per-kW reason kept',
          '7.8/3.65 = 2.14; not rechecked',
          'nr'),
         ('Reason for per-kW reporting moved here from Design (no published busy-server power)',
          'wording only; not rechecked',
          'nr'),
         ('plain-wording pass, 11 Dec (no number or claim changed)', 'wording only', 'v'),
         ('ERCOT P2/P3: 3.6–4.1 kg/kW',
          'results/exploration/shift_v2/analysis_params.csv: chat 4.05 / 3.65; BurstGPT 3.72 / 4.00',
          'vf'),
         ('PJM P3: 0.7–1.2 kg/kW',
          'results/exploration/shift_v2/analysis_params.csv: 0.67 (chat), 1.17 (BurstGPT)',
          'vf'),
         ('average-intensity caveat', 'protocol-amendment-v0.6.md:15', 'vf'),
         ('P1 saves least, can add carbon',
          'results/exploration/shift_v2/analysis_params.csv: BurstGPT P1 12 h ERCOT +0.15 / +0.31; P1 charges clean '
          'hours 10, 11, 14',
          'v'),
         ('break-even ≈2.1 kW vs 1.86 idle', '7.78 / 3.65 = 2.13', 'v')],
 'b57': [('12 h: ERCOT evening and PJM daytime cannot reach clean hours; 24 h moves all',
          'results/exploration/shift_v2/analysis_params.csv unmoved hours (ERCOT 19–20 local; PJM 4, 8–12 local); none '
          'with 24 h',
          'v'),
         ('24-hour batch turnaround', 'OpenAI Batch, Anthropic Message Batches pages re-fetched 11 Dec', 'v')],
 'b58': [('New subsection heading',
          'structure only; verified: independent check, 11 Dec ~23:20 (fresh verifier; recomputed from results files '
          'and source notes)',
          'v')],
 'b59': [("David's page edit (12 Dec): per-point costs added (11-15 and 31 kWh, as in §5.1); 'four cases'; timing answer reworded", "David's own wording; numbers match §5.1 and §5.3", 'me'),
        ("Moved from Results to Discussion; 'where the users are' and 'grid matters more' removed; 55–60 servers",
          'Changed in the 11 Dec restructure (review fixes); not rechecked yet. Earlier checked text: '
          'walkthrough/checked-archive-2026-12-11.md; verified: independent check, 11 Dec ~23:20 (fresh verifier; '
          'recomputed from results files and source notes)',
          'v'),
         ('Plain-wording pass for submission (Reina, 11 Dec): no internal records, no AI phrasing; same facts',
          'wording only; not rechecked',
          'nr'),
         ("Fixed after the check: 'robustly in both' (electricity and carbon)",
          'independent check, 11 Dec (fresh verifier, recomputed from results files); fix rechecked by a second fresh '
          'verifier (11 Dec)',
          'vf'),
         ('dirtiest-hour range is LightGBM only; PJM: less for steady, about even or more for bursty (26–34%)',
          'Steven: dirtiest_share_*.csv lgbm; copy-yesterday Azure PJM 18.8%',
          'v'),
         ('plain-wording pass, 11 Dec (no number or claim changed)', 'wording only', 'v'),
         ("'in electricity and in carbon' and robustness",
          "carbon per point rises step to step in both step files; robustness test run on kWh and on each grid's "
          "carbon, same verdicts (robustness_*.csv; David's check 11 Dec)",
          'v'),
         ('roughly doubles; 60–66 kg; about 60 servers',
          'results/f1_shaped/levels_azure_chat_c0.1.csv; submission/f1-final-metrics.tex:79–81',
          'v'),
         ('robust: LightGBM 95→99 both, 99→99.9 bursty; Chronos-2 95→99 bursty',
          "robustness_burstgpt_*.csv rows 0, 9, 18 (Chronos-2 share 0.75). Rewritten at 754c745 with the checker's "
          'wording; submission/f1-final-metrics.tex:91 fixed too',
          'nr'),
         ('22–34%, never concentrated; ≈ even on ERCOT, less for steady chatbot on PJM',
          "results/f1_shaped/dirtiest_share_*.csv LightGBM; flat 27.8 / 26.3. Rewritten at 754c745 with the checker's "
          'wording',
          'v')],
 'b60': [('Grid vs hour, stated as a qualitative comparison of unlike measures, for ERCOT and PJM only; explanation '
          'untested',
          '§5 Carbon numbers; sukprasert2024 §1 (source-notes-grid.md); verified: independent check, 11 Dec ~23:20 '
          '(fresh verifier; recomputed from results files and source notes)',
          'v')],
 'b61': [('New subsection heading',
          'structure only; verified: independent check, 11 Dec ~23:20 (fresh verifier; recomputed from results files '
          'and source notes)',
          'v')],
 'b62': [('Item (3) narrowed to the two grids',
          'Changed in the 11 Dec restructure (review fixes); not rechecked yet. Earlier checked text: '
          'walkthrough/checked-archive-2026-12-11.md; verified: independent check, 11 Dec ~23:20 (fresh verifier; '
          'recomputed from results files and source notes)',
          'v'),
         ("Fixed after the check: (2) Chronos-2 within about 7% of LightGBM, about even at 99%; copy-yesterday 'on "
          "average'",
          'independent check, 11 Dec (fresh verifier, recomputed from results files); fix rechecked by a second fresh '
          'verifier (11 Dec)',
          'vf'),
         ('(2) Chronos-2 did not lower the bill vs LightGBM; copy-yesterday cost more where measured',
          "Steven's finding (was wrong): BurstGPT 6,120 vs 5,666 kWh at 99%; Azure 16 May 90/95%",
          'v'),
         ('trimmed 11 Dec: numbers dropped, points refer back to §6 (5–8.5× now only in 6.4)', 'wording only', 'v'),
         ('(1)–(3) from the main results', '§6 values above', 'v'),
         ("'should be a deliberate choice, with its carbon shown'", 'Recommendation', 'inf')],
 'b63': [("Fixed after the check: second half labelled as speculation: 'such work might also accept less reliable "
          "power'; 'more data center capacity'",
          'independent check, 11 Dec ~23:20 (fresh verifier; recomputed from results files and source notes); fix not '
          'rechecked yet',
          'nr'),
         ('For the grid: idle margin as supplied-for-a-promise electricity; links to Lin et al. 2024 and Lin & Chien '
          '2023',
          'source-notes-grid.md; proposal, not tested',
          'inf')],
 'b64': [('New subsection heading',
          'structure only; verified: independent check, 11 Dec ~23:20 (fresh verifier; recomputed from results files '
          'and source notes)',
          'v')],
 'b65': [("extension assumes how much demand moves; 'what such a link could save'", "Steven's finding", 'v'),
         ('OpenAI Batch 50% / 24 h; async windows 30% (2 h), 40% (8 h); Anthropic 50% / 24 h',
          'provider pages re-fetched 11 Dec; D114',
          'v'),
         ('no page links windows to carbon', 'four pages re-fetched; 0 hits', 'v')],
 'b66': [('Developers and Consumers merged and trimmed (phone-plan analogy dropped)',
          'Changed in the 11 Dec restructure (review fixes); not rechecked yet. Earlier checked text: '
          'walkthrough/checked-archive-2026-12-11.md; verified: independent check, 11 Dec ~23:20 (fresh verifier; '
          'recomputed from results files and source notes)',
          'v'),
         ('carbon-aware windows; surcharge on P3 hours', 'Proposal, D114', 'inf'),
         ('defaults, clean-hour allowances', 'Proposal, D114; phone-plan analogy is illustrative', 'inf')],
 'b67': [("Fixed after the check: PJM: 'the moved work itself saves little carbon' (idle carbon still falls)",
          'independent check, 11 Dec (fresh verifier, recomputed from results files); fix rechecked by a second fresh '
          'verifier (11 Dec)',
          'vf'),
         ('trimmed 11 Dec: clean-hour times now by reference to Figure 1 and §7', 'wording only', 'v'),
         ('ERCOT clean late morning, charge evening / early morning; PJM clean at night, charge daytime',
          'results/exploration/shift_v2/analysis_params.csv P3 charged hours: ERCOT local 20, 21, 3, 6, 7, 8; PJM 9–14 '
          '(+21)',
          'v'),
         ('PJM saves little because its profile is flat',
          '§7 and profiles.csv. First draft gave a different reason, fixed',
          'vf'),
         ('most realistic on solar-heavy grids', 'Stated as an expectation; not tested', 'inf')],
 'b68': [("Long-term consequences trimmed into 'Risks' (dishwasher analogy and global-user-base sentence dropped)",
          'Changed in the 11 Dec restructure (review fixes); not rechecked yet. Earlier checked text: '
          'walkthrough/checked-archive-2026-12-11.md; verified: independent check, 11 Dec ~23:20 (fresh verifier; '
          'recomputed from results files and source notes)',
          'v'),
         ('Fixed after the check: discount paid from idle electricity, not capacity (peak did not always fall, §7)',
          'independent check, 11 Dec (fresh verifier, recomputed from results files); fix rechecked by a second fresh '
          'verifier (11 Dec)',
          'vf'),
         ("'we expect a global user base to …' now labelled an expectation", "Steven's finding", 'v'),
         ('rebound, new peaks, fairness; clean hours move to midday with solar',
          'Expectations, labelled as such',
          'inf'),
         ("'less idle margin was needed in our runs'",
          "First draft said 'a flatter load needs fewer servers', contradicted; fixed",
          'vf')],
 'b69': [("Heading renamed 'Limitations and threats to validity'; now closes the Discussion",
          'Changed in the 11 Dec restructure (review fixes); not rechecked yet. Earlier checked text: '
          'walkthrough/checked-archive-2026-12-11.md; verified: independent check, 11 Dec ~23:20 (fresh verifier; '
          'recomputed from results files and source notes)',
          'v')],
 'b70': [('Threats: descriptive days; margin-rule confound; like-day selection favours the forecast; two grids only',
          '§4 Methods; §5 Results; verified: independent check, 11 Dec ~23:20 (fresh verifier; recomputed from results '
          'files and source notes)',
          'v')],
 'b71': [("Fixed after the check: 'would likely miss by more'",
          'independent check, 11 Dec (fresh verifier, recomputed from results files); fix rechecked by a second fresh '
          'verifier (11 Dec)',
          'vf'),
         ('two like test days for the steady chatbot, four for the bursty one; stop at 99%',
          'results/f1_shaped levels files; §5 Test design',
          'v'),
         ('tuned margin missed by up to four points; unusual days would likely miss by more',
          "Table 2 (results/runs_shaped.csv); 'likely' is an expectation",
          'v')],
 'b72': [("Fixed after the check: forecaster's computing does not grow with the margin",
          'independent check, 11 Dec (fresh verifier, recomputed from results files); fix rechecked by a second fresh '
          'verifier (11 Dec)',
          'vf'),
         ("idle electricity only; cooling, power delivery, start-up, embodied carbon and the forecaster's computing "
          'left out; steady chatbot likely understates',
          "§9 rewritten 11 Dec (Reina: 'the written ones are far from enough'); earlier §9 text; David's finding",
          'v')],
 'b73': [('one month, typical weekday and non-weekday profiles; EIA combustion factors',
          '§4 Grid carbon; data/carbon/README.md',
          'v'),
         ('about 6% above Electricity Maps; unexplained one-hour PJM offset; average vs marginal could err either way',
          "§4 (Steven's cross-check); earlier §9 text",
          'v')],
 'b74': [("Fixed after the check: 'upper bound for a service of that size' (no size comparison between the chatbots)",
          'independent check, 11 Dec ~23:20 (fresh verifier; recomputed from results files and source notes); fix not '
          'rechecked yet',
          'nr'),
         ('Plain-wording pass for submission (Reina, 11 Dec): no internal records, no AI phrasing; same facts',
          'wording only; not rechecked',
          'nr'),
         ("Fixed after the check: servers ready when the 10-minute lead ends (instead of 'start instantly')",
          'independent check, 11 Dec (fresh verifier, recomputed from results files); fix rechecked by a second fresh '
          'verifier (11 Dec)',
          'vf'),
         ('simulated servers; benchmark capacity; instant start; fixed 10-minute lead; short minutes, not waiting '
          'time; BurstGPT an upper bound',
          '§5 Simulated provider; §4 Traffic',
          'v')],
 'b75': [('extension assumes how much demand moves; each day repeats; no measured price response found',
          '§7 Design',
          'v')],
 'b76': [("Fixed after the check: 'keeps rising up to 99.9% with the tree model' (Chronos-2 inconclusive at 99→99.9)",
          'independent check, 11 Dec ~23:20 (fresh verifier; recomputed from results files and source notes); fix not '
          'rechecked yet',
          'nr'),
         ('Conclusion: restates checked results (§5) and limits; closing argument is interpretation',
          '§5 Results; Table 3; verified: independent check, 11 Dec ~23:20 (fresh verifier; recomputed from results '
          'files and source notes)',
          'v'),
         ("'a reliability level should be chosen, and sold, with its carbon in view'", 'interpretation', 'inf')],
 'b78': [("Page edit (12 Dec, unsigned): 'one of the eight forecaster setups we were testing then'",
          'wording only',
          'nr'),
         ('Plain-wording pass for submission (Reina, 11 Dec): no internal records, no AI phrasing; same facts',
          'wording only; not rechecked',
          'nr'),
         ('Fixed after the check: origin of the question corrected to D90 (check-in, 20 Nov meeting); was unsupported',
          'independent check, 11 Dec (fresh verifier, recomputed from results files); fix rechecked by a second fresh '
          'verifier (11 Dec)',
          'vf'),
         ('first test day: 1 of 8 versions reached its target, most more reliable; compare at equal achieved '
          'reliability; this led to the question',
          'project/decisions.md D72; D90',
          'v')],
 'b79': [('Page edit (12 Dec, unsigned): last sentence dropped', 'deletion only', 'nr'),
         ('Plain-wording pass for submission (Reina, 11 Dec): no internal records, no AI phrasing; same facts',
          'wording only; not rechecked',
          'nr'),
         ("Fixed after the check: Chronos-2 'lowered it only slightly' (401 vs 407); copy-yesterday third more on one "
          'day, 8% more on BurstGPT at 99%',
          'independent check, 11 Dec (fresh verifier, recomputed from results files); fix rechecked by a second fresh '
          'verifier (11 Dec)',
          'vf'),
         ('margin, not forecaster, set the cost; Chronos-2 no lower than LightGBM; copy-yesterday about a third more',
          '§6.1 and Table 3; proposal.md (bigger-model hope)',
          'v')],
 'b80': [("Page edit (12 Dec, unsigned): 'a margin that grows with the forecast'", 'wording only', 'nr'),
         ('Fixed after the check: explanation labelled untested (D107 addendum)',
          'independent check, 11 Dec (fresh verifier, recomputed from results files); fix rechecked by a second fresh '
          'verifier (11 Dec)',
          'vf'),
         ("share-of-forecast margin on BurstGPT cost 5.1–8.5× at 99%; 'bursts do not grow with the forecast' is our "
          'explanation, not tested',
          'project/decisions.md D106, D107 addendum; §6 Further checks',
          'v')],
 'b81': [('Page edit (12 Dec, unsigned): sentence split', 'wording only', 'nr'),
         ('99.9% ≈ one short minute a day; 100% not separable from 99.9% (bursty); steady stops at 99%',
          '0.001 × 1,440 = 1.44; §6',
          'v')],
 'b82': [('Page edit (12 Dec, unsigned): last sentence dropped', 'deletion only', 'nr'),
         ('Plain-wording pass for submission (Reina, 11 Dec): no internal records, no AI phrasing; same facts',
          'wording only; not rechecked',
          'nr'),
         ('code charged busiest non-clean hours for P1', 'project/decisions.md D113', 'v'),
         ('drafts misstated the margin-grid step and copy-yesterday',
          "today's team checks (meetings/report-check-*-2026-12-11.md); D114 note",
          'v')],
 'b84': [('Restructured 9.2 (Reina, 12 Dec): lesson is to research the market first; the late change of question is '
          "kept as worth making (insufficient market knowledge led to misjudging the project's value)",
          "Reina's direction; wording by Reina's AI; not rechecked",
          'nr'),
         ('proposal options (bigger model, smarter goal, shared servers) and check-in feedback moved here from §2, '
          "whose 'How the question changed' paragraph was dropped (Reina, 11 Dec)",
          'proposal.md; meetings/checkin-feedback-2026-11-19.md:7–11',
          'nr'),
         ('Plain-wording pass for submission (Reina, 11 Dec): no internal records, no AI phrasing; same facts',
          'wording only; not rechecked',
          'nr'),
         ('changed question after the check-in, about a week before the talk; pipeline, simulator, forecasters carried '
          'over',
          'checkin feedback; the assigned checker checks it',
          'inf')],
 'b85': [("Restructured 9.2 (Reina, 12 Dec): check the data, then set parameters and metrics; 'Working with AI "
          "assistants' and 'Dividing the work' dropped",
          "Reina's direction; wording by Reina's AI; not rechecked",
          'nr'),
         ('Rewritten 11 Dec as a team lesson (Reina: lessons are not assigned to single members; the split by person '
          'was for the talk). Combines the three talk lessons: the question came from what providers sell and the '
          'check-in feedback; too many parameters before the question was clear; short public traces limit what can be '
          'answered',
          'talk lessons (meetings/talk-script-2026-12-03.md:134–138); check-in feedback; not rechecked',
          'nr')],
 'b87': [("Page edit (12 Dec, unsigned): 'fix' -> 'set' fewer parameters", 'wording only', 'nr'),
         ('market and data length in week one; fewer parameters; lighter process; price-response evidence first',
          "§9 rewritten 11 Dec (Reina: 'the written ones are far from enough'); earlier §9 text",
          'v')],
 'b88': [('Item (4) widened (Reina, 12 Dec): compare other ways of moving demand, including price designs, and replace the assumed response with a measured or modelled price elasticity', 'future work; no claim; not rechecked', 'nr'),
        ('five next steps, incl. grid-dependent margin (F2) and actual hourly intensity',
          "§9 rewritten 11 Dec (Reina: 'the written ones are far from enough'); proposals, not results",
          'inf')],
 'b89': [('coordinated; set the question and rules with the team', 'checkin-feedback; D90, D91, D96', 'v'),
         ('ran the Chronos-2 forecasts for Azure chat on Colab',
          "D79 (fold 1, Phase A, Reina's Colab); folds 2–4 Reina's commits f7caee4, cedf257, 88a0a02. 'for Azure chat' "
          'added at 754c745',
          'v'),
         ('designed the demand-shift extension', "Your own statement ('proposed no, designed yes'); D114 note", 'me')],
 'b90': [("'and checked the report' added (Reina, 12 Dec)", 'David checked the Related work, Data, Results and Discussion paragraphs in this walkthrough', 'nr'),
        ("David's sentence",
          'Approved by David (david/report fab4d68, 11 Dec 23:23 UTC) and entered by him on the walkthrough page; same '
          'wording as report/contrib-david.md',
          'me')],
 'b91': [("Steven's sentence",
          'Entered by Steven on the walkthrough page, 11 Dec 21:52 UTC (his approval); same wording as '
          'report/contrib-steven.md',
          'me')]}
