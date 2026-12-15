> **What this file is for:** a record of the report as it stood before the 11 Dec restructure (Discussion and Conclusion added, Limitations moved, Related work extended, claims narrowed, Implications trimmed), so nothing already checked is lost. For each paragraph: its text, its walkthrough statuses with their sources, and who had ticked it. Report source at commit e9f1039 (Reina, 11 Dec: "make sure that the checked contents are recorded if some parts of them are trimmed").

## b00 · main · Abstract (text)
Tick key `main-fd8aab2965`; ticked by: Reina

> Behind every instant chatbot reply stand GPU servers that were switched on before the requests arrived, and the spare ones sit idle, drawing power, waiting for a burst that may never come. We ask what each extra level of reliability—the target share of minutes in which enough servers are on—costs in idle electricity and grid carbon. For each reliability level, we simulate a provider that decides how many servers to keep on from a demand forecast plus a safety margin. We run it on real traffic from a steady service (Azure chat) and a bursty one (BurstGPT), and measure its environmental impact as the carbon emitted by each hour's idle electricity, using the hourly carbon intensity of the Texas (ERCOT) and Mid-Atlantic (PJM) grids. Reliability going from 90% to 99% almost doubles idle electricity (215 to 407 kWh a day for a group of about 60 servers) and adds 60–66 kg CO₂ a day; each point above 95% costs two to three times as much as one below it, in electricity and in carbon, and, for the bursty chatbot, past 99% the cost rises faster still. A larger forecaster does not change this, and the grid matters more than the hour. Building on these results, we test a tentative solution: if demand moves from busy, dirty hours to clean ones, each 1% of the day's demand moved saves roughly 1% of idle carbon; we discuss how providers, who already discount waiting, could offer such a price signal to developers and consumers.

- **vf** — Fixed after the check: 'past 99% rises faster still' limited to the bursty chatbot — _independent check, 11 Dec (fresh verifier, recomputed from results files); fix rechecked by a second fresh verifier (11 Dec)_
- **v** — 'in electricity and in carbon': carbon per point also 2–3× above 95% (Azure ERCOT 4.1→9.9, PJM 4.5→10.9 kg) — _results/f1_shaped/steps_azure_chat_c0.1.csv, LightGBM like days, cols d_kg_co2_ERCOT_per_point / d_kg_co2_PJM_per_point_
- **v** — Abstract edits applied 11 Dec from Reina's page edit: 'requests arrived', 'Reliability going from…', 'Building on these results…'; the method sentence split in two; 'the target share of minutes' (page edit); 'measure its environmental impact as the carbon emitted by each hour's idle electricity'; the extension called 'a tentative solution' (Reina, 11 Dec) — _Wording only. Reina dropped 'exploratory' in the abstract; §7 still says it was approved after the main results were viewed (D111). 'If demand moves' keeps the assumed response visible_
- **v** — Opening sentence (rewritten 11 Dec at Reina's request): servers switched on in advance; the spare ones sit idle, drawing power — _Spare servers are idle by definition (§5); idle power 1.86 kW (params.yaml:44–52). 'many of them' was avoided: at 99% the steady chatbot has about 9 spare of about 59 (407 kWh ÷ 1.86 kW ÷ 24 h)_
- **v** — 215 → 407 kWh a day, 90% → 99% — _results/f1_shaped/levels_azure_chat_c0.1.csv (LightGBM, 15 May 222.1 / 16 May 208.0 at 90%; 406.1 / 407.0 at 99%); submission/f1-final-metrics.tex:79_
- **v** — adds 60–66 kg CO₂ a day — _results/f1_shaped/levels_azure_chat_c0.1.csv: ERCOT 127.06 − 66.97; PJM 140.22 − 74.14_
- **v** — group of about 60 servers — _results/f1_shaped/levels_azure_chat_c0.1.csv mean_servers_on 54.4–58.8_
- **v** — each point above 95% costs 2–3× one below — _results/f1_shaped/steps_azure_chat_c0.1.csv: 11.3 / 15.0 vs 31.8 / 31.1 kWh per point_
- **v** — larger forecaster does not change this; grid matters more than hour — _results/f1_shaped/levels_azure_chat_c0.1.csv Chronos-2 vs LightGBM; results/f1_shaped/dirtiest_share_*.csv; submission/f1-final-metrics.tex:92–93_
- **v** — roughly 1% idle carbon per 1% demand moved (exploration) — _results/exploration/shift_v2/analysis_summary.csv + results/exploration/shift_v2/analysis_params.csv: medians 0.75, 0.87, 1.02, 1.47_

## b01 · 01-context · Context (text)
Tick key `01-context-399ab15030`; ticked by: Reina

> Users expect an AI chatbot to answer at once, anytime. To keep that promise, a provider must have enough GPU servers switched on before the requests arrive—a server that serves a large language model (LLM) takes minutes to start, so it would be too late to turn it on when a burst of requests has already begun. Providers therefore forecast demand and keep a margin of extra servers on top of the forecast, in the same way that a power grid keeps a reserve margin of generators ready for an unexpected rise in load.

- **v** — Reworded 11 Dec from Reina's page edit; 'LLM' spelled out on first use — _Wording only; the facts and sources below are unchanged_
- **inf** — Servers take minutes to start; providers forecast and keep a margin — _Context, written as background; mirrors protocol-amendment-v0.6.md §1_

## b02 · 01-context · Context (text)
Tick key `01-context-d5b552c04c`; ticked by: Reina

> Those extra servers are not free, and their cost is environmental as well as financial. US data centers used 4.7% of the country's electricity in 2024 and may use 11.8% by 2030 [18]. AI servers are sized for peak demand, so outside the peak they often sit waiting; LBNL assumes they use, on average, only about 10–20% of their computing capacity, like ordinary enterprise servers, and notes that measured data are lacking [18]. Waiting still draws power: an idle eight-GPU H100 server uses about 1.86 kW [7], and at Google, idle machines held ready account for about 10% of the energy of a typical Gemini text prompt [4]. These waiting servers are what a reliability margin keeps on, and the margin can be large: in two of Google's clusters, planned capacity sits about 18% and 33% above average demand because the load forecast is uncertain [17]. How many idle servers a provider keeps depends on how reliable it expects the service to be: holding enough capacity 99% of the time requires a larger margin than holding it 90% of the time. Providers do not explicitly reveal their reliability levels, but the service tiers they sell suggest that different work needs different reliability. For example, cheaper “flex” service warns of slower responses and occasional resource unavailability, batch service promises results within 24 hours, and priority or provisioned service has a defined latency target, provisioned capacity being reserved for one customer [14, 13, 9]. Every tier has a price in dollars, yet none states its electricity or carbon.

- **vf** — Fixed after the check: LBNL 10–20% now stated as LBNL's assumption, with its note that data are lacking — _independent check, 11 Dec (fresh verifier, recomputed from results files); fix rechecked by a second fresh verifier (11 Dec)_
- **v** — Google: planned capacity about 18% and 33% above average demand in two clusters, because the load forecast is uncertain — _Radovanović et al. §IV, read in full by Steven (report/source-notes-steven.md §2)_
- **v** — 'may use only 10–20% of their computing capacity, like ordinary enterprise servers' (was 'busy only 10–20% of the time') — _LBNL 2025 Update §3.4.3, full text: inference utilisation 'may be similar to … enterprise data centers', assumed 10% (2014) → 20% (2030); Steven's finding, meetings/report-check-steven-2026-12-11.md_
- **v** — US data centers 4.7% of US electricity in 2024; may use 11.8% by 2030 (reference case) [Smith et al., LBNL 2026] — _LBNL-2001758 (doi 10.71468/P1RP4F), full text read 11 Dec: p.4 executive summary; p.5 Section 2. Added at Reina's request (motivation)_
- **v** — AI servers sized for peak demand; outside the peak often waiting, perhaps busy only 10–20% of the time — _LBNL-2001758 §3.4.3 p.20–21: inference 'provisioned for peak usage… outside of those peak periods, servers may operate at relatively low utilization rates'; utilization similar to enterprise conventional servers, 10% (2014) to 20% (2030); report notes a lack of verifiable data. Added 11 Dec_
- **v** — at Google, idle machines held ready ≈10% of the energy of a typical Gemini text prompt [Elsworth] — _project/decisions.md:99 (D27 full-text check: provisioned idle machines are 10% of the 0.24 Wh median Gemini Apps text prompt); number added 11 Dec in place of 'a recognized part'_
- **v** — Reworded 11 Dec from Reina's page edit; citations [11, 10, 8] kept — _Wording only; the facts and sources below are unchanged_
- **vf** — idle 8×H100 server ≈ 1.86 kW, measured on an idle node [Latif] — _params.yaml:44–52; checker asked for the 'idle node' wording, added_
- **v** — reserved idle capacity is part of per-request energy [Elsworth] — _data-review-checklist.md:26 (§4.1, about 10%)_
- **v** — Rewritten 11 Dec (Reina): providers do not state reliability in our terms; tiers read as an inferred example. Flex: 'slower response times and occasional resource unavailability' (429 error); batch: results within 24 hours; Azure priority / provisioned: 'defined latency target per model'; provisioned: 'reserves that amount of compute and holds it for your deployment' — _provider pages re-fetched 11 Dec (OpenAI flex, OpenAI batch, Azure deployment types); quotes checked by Reina's AI against the saved pages_
- **v** — no tier states electricity or carbon — _0 hits for carbon / emission / renewable on all four pages_

## b03 · 01-context · Context (text)
Tick key `01-context-ecd7a1c0b4`; ticked by: Reina

> The carbon of the idle electricity also depends on where and when it is drawn. A kilowatt-hour from a grid with much coal and gas emits more than one from a grid with much nuclear or solar power, and within one grid the mix changes hour by hour. So the environmental cost of reliability is a question about the power grid as much as about computing: how much electricity a reliability promise keeps idle, and how much carbon that electricity emits on the grid that supplies it. It also hints at a smarter use of energy: shifting some AI work toward cleaner hours, an idea we explore in §7.

- **inf** — Vision added 11 Dec (Reina): shifting some AI work toward cleaner hours, explored in §7 — _Statement of aim; the evidence for the extension is in §7 (D111–D114)_
- **inf** — Grid mix differs by place and hour — _Background statement; the data for it are in §4 (profiles.csv)_

## b04 · 02-introduction · Introduction (text)
Tick key `02-introduction-5602f91d78`; ticked by: Reina

> ⟦Objective.⟧ We ask what each extra level of reliability costs an AI chatbot service in idle electricity and grid carbon. Reliability here is defined as the target share of minutes in a day in which the servers that are switched on can serve all demand. We measure the cost at five levels—90, 95, 99, 99.9 and 100%, the last two only for the bursty chatbot—for two real chatbot workloads on two US grids, asking three questions about it: (1) How much more: how much extra idle electricity and carbon each step up in reliability costs, per percentage point. (2) Does it keep climbing: whether each step costs more per point than the step before. (3) When does the carbon land: whether the extra carbon falls in the grid's dirtiest hours or is spread over the day.

- **v** — 'the last two only for the bursty chatbot' — _Steven's finding; Azure stops at 99% (§5 Test design)_
- **v** — 'defined as the target share'; 'on two US grids' (Reina's page edit, 11 Dec) — _wording only; same definition as abstract and §5 (target vs achieved reliability)_
- **v** — five levels; three questions — _protocol-amendment-v0.6.md §3–5; submission/f1-final-metrics.tex:27–46_

## b05 · 02-introduction · Introduction (text)
Tick key `02-introduction-de4d9c8841`; ticked by: Reina

> ⟦Approach.⟧ Providers do not publish what each level of reliability costs, so we simulate one: a provider that switches on servers ahead of time for its demand forecast plus a safety margin. Only the margin changes between reliability levels, so any change in idle electricity is the cost of reliability itself. We set the margin for each level on one day and measure what it achieves and costs on a separate day. We compare two forecasters, a tree model (LightGBM) and a large pre-trained model (Chronos-2) [1], with copy-yesterday as a simple reference, on real demand from a steady service (Azure chat [10]) and a bursty one (BurstGPT [23]), and convert each hour's idle electricity into carbon with hourly grid data for Texas (ERCOT) and the Mid-Atlantic (PJM) [21]. Finally, as a tentative extension, we test moving some demand into cleaner hours (§7).

- **vf** — Fixed after the check: copy-yesterday named as a simple reference — _independent check, 11 Dec (fresh verifier, recomputed from results files); fix rechecked by a second fresh verifier (11 Dec)_
- **v** — tune day then test day; two traces; two grids — _protocol-amendment-v0.6.md §3–5; submission/f1-final-metrics.tex:27–46; EIA-930_
- **v** — 'Providers do not publish what each level of reliability costs' (rewritten 11 Dec) — _§1 provider pages: tiers state no reliability share or electricity; inference_
- **v** — 'Only the margin changes between reliability levels' — _§5 Figure 2 caption; params.yaml (margin is the only per-level setting)_
- **v** — two forecasters compared, LightGBM and Chronos-2 — _§5 Forecasters; results/f1_shaped/levels_*.csv_
- **v** — tentative extension, §7 — _project/decisions.md D111–D114_

## b06 · 02-introduction · Introduction (text)
Tick key `02-introduction-8609ad7e63`; ticked by: nobody

> ⟦Focus and scope.⟧ Work on the energy of AI measures the electricity of whole data centers [18], the energy of each request [4], or the operational and embodied carbon of serving systems [8]. We focus on one part that these totals include but do not vary: the servers a provider keeps switched on but idle as a margin against forecast error, and how that margin grows with the reliability it promises. The study covers chatbot inference, not training or batch jobs; two traffic traces; two US grids in one month (May 2024); a simulated provider of about 55–60 servers rather than a real data center; and the carbon of idle electricity at average grid intensity. It leaves out the electricity of serving demand, which is the same at every level, as well as cooling, start-up and embodied carbon, the delay users feel, and the money cost of servers and power. Because of what is left out, the steady chatbot's numbers likely understate the real cost, while the bursty chatbot's are an upper bound (§9).

- **nr** — Rewritten 11 Dec in the usual research sense: focus = the part studied, placed among other AI-energy work (LBNL totals, per-request energy, EcoServe); scope = what is covered and what is left out, with the reason. Limitations stay in §9. Citations reuse sources already checked — _Reina asked to evaluate it against research usage; not rechecked_
- **v** — steady chatbot likely understates; bursty one is an upper bound; 'servers switched on' — _David's finding, meetings/report-check-david-2026-12-11.md_
- **v** — scope cut to one sentence plus pointer to §9 (11 Dec); 'likely understate' kept — _same source as before; limits now listed in §9_
- **vf** — average intensity, no cooling / start-up / embodied → 'likely understate' — _protocol-amendment-v0.6.md:15 ('likely understates'); first draft said 'lower bound', fixed_
- **v** — about 55–60 servers on average — _results/f1_shaped/levels_azure_chat_c0.1.csv 54.4–58.8; protocol-amendment-v0.6.md:39_

## b07 · 02-introduction · Introduction (text)
Tick key `02-introduction-e95df2db08`; ticked by: nobody

> ⟦Contributions.⟧ (1) A price list of reliability on real traffic: going from 90 to 99% almost doubles the steady chatbot's idle electricity (215 to 407 kWh a day) and adds 60–66 kg CO₂ a day, about 22–24 tonnes a year for a group of about 55–60 servers. (2) Evidence that the last points cost the most: each point above 95% costs two to three times as much as one below it, and on the bursty chatbot the cost per point keeps rising up to 99.9%. (3) For carbon, the grid matters more than the hour: the same step emits about 10% more on PJM than on ERCOT, while the share of its extra carbon that falls in the grid's six dirtiest hours (22–34%) stays near the 26–28% of an even spread over the day. (4) A tentative extension that assumes some demand moves into the grid's clean hours, which saves roughly 1% of idle carbon for each 1% of demand moved, and a discussion of how pricing could encourage such moves among developers and consumers. For a provider, this puts a carbon cost next to each reliability level it sells.

- **nr** — Rewritten 11 Dec to lead with results: 215→407 kWh, +60–66 kg/day (22–24 t/yr), 2–3× per point above 95%, rising to 99.9% (bursty), PJM ≈1.10× ERCOT, dirtiest-hours share 22–34% vs 26–28% even spread, ~1% per 1% moved — _same numbers as the abstract and §6/§7, verified there (David's check 11 Dec; independent checks); wording not rechecked_
- **v** — contribution (4) now says the shift is assumed — _Steven's finding, meetings/report-check-steven-2026-12-11.md_
- **inf** — Four contributions — _Summary of §6–§8; each number is checked where it first appears_

## b08 · 02-introduction · Introduction (text)
Tick key `02-introduction-ffd9e5d29d`; ticked by: nobody

> The rest of the report covers related work (§3), data (§4), methods (§5), results (§6), the demand-shift extension (§7), implications (§8), lessons (§9) and each member's contributions (§10).

- **v** — Roadmap — _Section numbers from main.aux_

## b09 · 03-related · Related work (text)
Tick key `03-related-a23720399e`; ticked by: David, Steven

> ⟦Energy of serving AI models.⟧ Measurements of GPU servers give the idle power we use [7], and estimates of the energy per AI request include the reserved idle capacity that a provider keeps ready [4]. Systems work reduces serving energy by reconfiguring clusters under latency targets [19] or by designing carbon-aware inference systems [8]. These studies hold the service target fixed; we vary it.

- **v** — Latif (idle power), Elsworth (per-request energy) — _data-review-checklist.md:26_
- **v** — DynamoLLM, EcoServe; 'hold the service target fixed' — _meetings/new-focus-options-2026-11-24.md:9–19 (abstract level only)_

## b10 · 03-related · Related work (text)
Tick key `03-related-35bb7cc95e`; ticked by: Steven

> ⟦Provisioning from forecasts.⟧ SageServe scales GPU capacity from hourly traffic forecasts on Microsoft's production traffic and shows that forecast-aware scaling saves GPU-hours over reacting to load [6]. Pre-trained time-series models such as Chronos-2 forecast new series without training [1]; we use it as the “bigger” forecaster against LightGBM.

- **v** — SageServe: hourly forecasts, saves GPU-hours vs reactive — _background/industry-practice.md (full text: ARIMA hourly, 20–24% fewer instance-hours)_
- **v** — Chronos-2 forecasts without training — _models.md:82_

## b11 · 03-related · Related work (text)
Tick key `03-related-5162e2d179`; ticked by: Steven

> ⟦Carbon and service targets.⟧ The closest studies trade carbon against service-level violations. Topcu et al. route LLM requests between datacenters with hourly grid carbon at fixed latency targets on a fixed number of servers, without demand forecasting [20]; CASA does the same trade-off for serverless autoscaling [16]; FREESH provisions LLM GPU pools from traffic forecasts and emissions at one fixed service target, in the parts we read [5]. None of them sweeps the reliability level and prices each step in electricity and carbon, which is the question we ask.

- **v** — Topcu: fixed number of servers, fixed latency targets, no forecasting — _meetings/topcu-novelty-check-2026-11-30.md:7–15_
- **v** — CASA: serverless trade-off — _meetings/stage1-review-reina-2026-11-30.md:12 (abstract only)_
- **vf** — FREESH: forecasts, one fixed target, 'in the parts we read' — _topcu-novelty-check:19–23 (about 70% read; marginal emissions)_
- **inf** — none sweeps the reliability level — _Same notes; a claim about the papers read, not a full survey_

## b12 · 03-related · Related work (text)
Tick key `03-related-a3bdd80af5`; ticked by: David, Steven

> ⟦Moving computing in time and space.⟧ A separate line of work shifts flexible computing to hours or places where the grid is cleaner: across datacenters to use power that would otherwise be curtailed [25], within a company's datacenters by limiting capacity in carbon-intensive hours [17], and by delaying jobs that can wait [24]. Our extension (§7) asks the same question for an interactive chatbot service whose capacity, not only its jobs, is sized from a forecast, and links it to how providers already price waiting [13, 2, 14].

- **v** — plain-wording pass, 11 Dec (no number or claim changed) — _wording only_
- **vf** — Zheng 2020 (curtailed power across datacenters) — _Steven read the full text (S1, report/source-notes-steven.md): citation accurate_
- **vf** — Radovanovic 2023 (capacity limits in dirty hours) — _Steven read the full text (S1, report/source-notes-steven.md): citation accurate; description from memory confirmed_
- **vf** — Wiesner 2021 (delaying jobs that can wait) — _Steven read the full text (S1, report/source-notes-steven.md): citation accurate (slightly narrow: also moves scheduled jobs earlier)_
- **v** — providers already price waiting — _OpenAI Batch, OpenAI flex, Anthropic batch pages re-fetched 11 Dec; D114_

## b13 · 04-data · Data and setup (text)
Tick key `04-data-612ecccc47`; ticked by: David

> ⟦Steady chatbot: Azure chat.⟧ Microsoft's Azure LLM inference trace 2024 records every request to two LLM services for one week in May 2024, with arrival time and token counts [10]. We use the chat service (27.3 million requests, 12–18 May 2024). Demand is measured in weighted tokens per minute, 0.47×input + output tokens, because reading an input token costs a server about half as much as generating an output token. The trace is large and steady, but one week leaves only a few test days (§5).

- **v** — two services, one week, 27.3 M chat requests, 12–18 May 2024 — _data/README.md:21, 28_
- **v** — weight 0.47; input token costs about half — _params.yaml:36–42, 60–73 (3.39e-5 / 7.24e-5)_

## b14 · 04-data · Data and setup (text)
Tick key `04-data-6353500beb`; ticked by: David

> ⟦Bursty chatbot: BurstGPT.⟧ BurstGPT records ChatGPT and GPT-4 traffic served on Azure [23]; we use its first two files (121 days, about four months; 5.29 million requests in all) and only their conversation log (235,279 requests). It is much smaller and burstier than Azure chat: quiet periods broken by sudden spikes. Its timestamps count seconds from the start of the trace in an unnamed local time, so hours of day are the trace's own clock and weekends are inferred from the weekly pattern of the training days. We scale its demand so that its average server need on the training days equals Azure chat's. Scaling a small service up keeps its spikes, which a large service would smooth out, so its results are an upper bound for a service of that size.

- **vf** — Fixed after the check: 5.29 million is both files; conversation log 235,279 requests; scaled on training days — _independent check, 11 Dec (fresh verifier, recomputed from results files); fix rechecked by a second fresh verifier (11 Dec)_
- **vf** — ChatGPT and GPT-4 traffic on Azure; first two files, 121 days, 5.29 M requests; conversation log only — _sources.md:10; protocol-amendment-v0.6.md:45. First draft said 'over four months' and 'conversation traffic', fixed_
- **v** — trace clock; weekends inferred; scaled to Azure chat's server need; upper bound — _protocol-amendment-v0.6.md:15, 45–47_

## b15 · 04-data · Data and setup (text)
Tick key `04-data-d4587b87e7`; ticked by: nobody

> ⟦Grid carbon.⟧ For each hour of May 2024 we compute the average carbon intensity of ERCOT (Texas) and PJM (Mid-Atlantic) from the EIA-930 generation by fuel [21] and EIA's 2023 emission factor of each fuel [22] (coal 1,048, natural gas 435, petroleum 1,116 kg CO₂/MWh; nuclear, hydro, wind and solar 0). Averaging by local hour gives a weekday and a non-weekday profile (weekends and Memorial Day) per grid (Figure 1). ERCOT swings widely (270–364 kg CO₂/MWh on weekdays) and is cleanest in the late morning; PJM is dirtier on average and flatter (331–368), and is cleanest at night and in the morning. Both are dirtiest in the evening, ERCOT also early in the morning. Our May averages lie within 30% of the EPA's eGRID2022 regional rates (ERCOT 10% lower). Against Electricity Maps' hourly direct intensity for 2024 [3], ours are about 6% higher on both grids, a constant factor that leaves every comparison between steps, grids and hours unchanged; ERCOT's hourly shape matches exactly, and five of PJM's six dirtiest hours agree. The PJM series line up best with a one-hour offset, which we could not explain. We use average, not marginal, intensity, as Wiesner et al. do, who judge marginal intensity too uncertain to act on [24].

- **vf** — Fixed after the check: eGRID agreement restated as 'within 30%' (ERCOT 10% lower) — _independent check, 11 Dec (fresh verifier, recomputed from results files); fix rechecked by a second fresh verifier (11 Dec)_
- **v** — Electricity Maps cross-check: ours about 6% higher; ERCOT shape identical; 5 of 6 PJM dirtiest hours; PJM best at +1 h, unexplained — _data/carbon/em_crosscheck/README.md, summary.csv (Steven S3, 1 Dec; checker Reina's AI)_
- **v** — average intensity, as Wiesner et al., who judge marginal too uncertain — _Wiesner et al. §3.4, read in full by Steven (source notes §3)_
- **v** — PJM cleanest at night and in the morning; ERCOT also dirty early morning — _David recomputed from data/carbon/profiles.csv, meetings/report-check-david-2026-12-11.md_
- **v** — plain-wording pass, 11 Dec (no number or claim changed) — _wording only_
- **v** — EIA-930 + 2023 EIA factors: coal 1,048, gas 435, petroleum 1,116, others 0 — _data/carbon/README.md:18–20_
- **vf** — weekday and non-weekday (weekends + Memorial Day) profiles — _data/carbon/README.md:22. First draft said 'weekend', fixed_
- **v** — ERCOT 270–364, cleanest late morning; PJM 331–368, cleanest at night; both dirtiest in the evening — _data/carbon/profiles.csv weekday (min 10:00 and 03:00; max 20–21)_
- **v** — eGRID2022 check passed; average intensity — _data/carbon/README.md:31–36; data/carbon/egrid_sanity_check.csv_
- **v** — David's sign-off on the carbon inputs — _Signed off 2 Dec (project/board.md:104); files unchanged (sha256 all OK, meetings/signoff-prep-david-2026-12-11.md); README line 50 is stale_

## b16 · 04-data · Data and setup (text)
Tick key `04-data-e628697bcb`; ticked by: nobody

> ⟦Outside numbers.⟧ Only a few numbers come from outside the traces (Table 1).

- **v** — Pointer to Table 1 — _—_

## b17 · 04-data · Data and setup (Table)
Tick key `04-data-d4465dd075`; ticked by: nobody

> Table 1: Numbers from outside sources.

- **v** — 1.86 kW measured; 2.7 kW assumed upper range [Oviedo] — _params.yaml:44–52_
- **vf** — 9,000 tok/s (TensorRT-LLM + ML.ENERGY, Llama 3.1 70B, latency target); 0.47 from the TensorRT-LLM fit — _params.yaml:27–42. First draft said 'same benchmarks' for 0.47, fixed_
- **v** — 10-minute start-up / lead time [SageServe] — _sources.md:20; background/industry-practice.md_

## b18 · 04-data · Data and setup (Figure)
Tick key `04-data-1485205d85`; ticked by: nobody

> Figure 1: Average carbon intensity by local hour, ERCOT and PJM, weekdays of May 2024; dots mark each grid's six dirtiest hours.

- **v** — weekday profiles; six dirtiest marked — _figures/fig3_grid.py:10–21 reads data/carbon/profiles.csv; checker re-ran it, PNG identical_

## b19 · 05-methods · Methods (text)
Tick key `05-methods-bd0f21e495`; ticked by: nobody

> ⟦Simulated provider.⟧ Figure 2 shows the workflow. Time is cut into 5-minute intervals. Ten minutes before each interval, the provider forecasts its demand F_t, adds a margin M_t, and switches on [ S_t=left⌈ fracmax(F_t+M_t,0)300 Cright⌉ ] servers, where C is one server's capacity in weighted tokens per second. A minute is short if its demand exceeds what the S_t servers can serve in that minute. Achieved reliability counts the minutes that are not short (below). The servers the demand actually needs are N_t=⌈ D_t/(300 C)⌉, and the spare servers are max(S_t-N_t,0).

- **v** — formulas trimmed 11 Dec: only servers-on displayed; achieved reliability defined once (Metrics) — _wording/layout; same definitions as meetings/metrics-formulas-2026-12-03.md_
- **v** — servers-on and spare-server formulas now displayed — _layout only_
- **v** — S_t formula, short minute, 1,440 minutes, N_t, spare — _submission/f1-final-metrics.tex:42–53; src/simulator.py_

## b20 · 05-methods · Methods (Figure)
Tick key `05-methods-cf6e6027fa`; ticked by: nobody

> Figure 2: The simulation workflow. Only the margin changes between reliability levels; the demand-shift extension (§7) changes the demand trace, adjusts the forecast and re-tunes the margin.

- **vf** — workflow boxes; shift 'changes the trace, adjusts the forecast, re-tunes the margin' — _submission/f1-final-metrics.tex:40–59; models.md; src/shift.py:17–20 ('adjusts the forecast' was added after check 2)_

## b21 · 05-methods · Methods (text)
Tick key `05-methods-113d37f695`; ticked by: nobody

> ⟦Forecasters.⟧ The main forecaster is LightGBM, a gradient-boosted tree model that predicts the change from the latest interval from the 11 previous intervals, the same interval a day earlier and the time of day. We compare it with Chronos-2, a large pre-trained forecasting model used without training on our data [1], and with copy-yesterday, which repeats the demand of the same interval one day earlier. The forecasters' own electricity is about 0.08 Wh per test day for Chronos-2 and less for LightGBM, a million times smaller than the steps we measure, and the same at every reliability level, so we leave it out.

- **v** — LightGBM inputs: 11 lags, day-ago value, time of day; predicts the change — _models.md:69–70_
- **v** — Chronos-2 zero-shot; copy-yesterday — _models.md:82; submission/f1-final-metrics.tex_
- **v** — forecaster energy 0.08 Wh/test day, about a million times smaller — _submission/f1-final-metrics.tex:106 (0.08 Wh vs 126 kWh ≈ 1.6 × 10⁶)_

## b22 · 05-methods · Methods (text)
Tick key `05-methods-d845a00614`; ticked by: nobody

> ⟦Margin rules.⟧ The margin is the only thing the reliability target changes. For Azure chat the margin is a share of the forecast, M_t=c F_t. For BurstGPT it follows the hour of day, M_t=e_h(t)+c, where e_h is the 99th percentile of copy-yesterday's errors in hour h on the training days; the bursty trace is long enough to learn that hourly shape, the steady one is not. We chose both rules before running the reliability levels. For each target we choose the smallest c (on a 0.001 grid for Azure chat; for BurstGPT in steps of 1/100 of one server's five-minute capacity) that keeps the short minutes on the tune day, the day before the test day, at or below the target: at most 10%, 5%, 1% or 0.1% of 1,440 minutes for 90, 95, 99 and 99.9%, and none for 100%.

- **nr** — Plain-wording pass for submission (Reina, 11 Dec): no internal records, no AI phrasing; same facts — _wording only; not rechecked_
- **vf** — Fixed after the check: 'before viewing any result of the reliability runs' (earlier results had been seen) — _independent check, 11 Dec (fresh verifier, recomputed from results files); fix rechecked by a second fresh verifier (11 Dec)_
- **v** — 0.001 grid for Azure only; BurstGPT in steps of 1/100 of one server's 5-min capacity — _src/shaped.py:49; src/simulator.py:127; David's finding (was wrong)_
- **v** — plain-wording pass, 11 Dec (no number or claim changed) — _wording only_
- **v** — Azure M = cF; BurstGPT M = e_h + c (99th percentile of copy-yesterday errors); fixed before results — _submission/f1-final-metrics.tex:40; project/decisions.md D96_
- **v** — smallest c on 0.001 grid; ≤10/5/1/0.1% short; none for 100% — _submission/f1-final-metrics.tex:41; protocol-amendment-v0.6.md:40_

## b23 · 05-methods · Methods (text)
Tick key `05-methods-ded96e5d8e`; ticked by: nobody

> ⟦Test design.⟧ The learned forecasters are trained on earlier days, the margin is tuned on the next day and it is tested on the day after. We keep only like days: test days of the same day type as their tune day, with hourly demand correlated at least 0.9 and a daily total within 15%. Azure chat gives two like test days (15 and 16 May 2024), so we report it up to 99%; at 99.9%, two days allow only about three short minutes, too few to estimate. BurstGPT gives four like test days after a 28-day training period, so we run it up to 100% (100% is left open, §6). Our group of servers for Azure chat is scaled to ten times the trace's demand, about 55–60 servers switched on on average, so that rounding to whole servers does not dominate. A margin tuned on one day lands within about four points of its target on the next at 90 and 95%, and within two at 99% (Table 2); the misses go both ways, which is why each level is read from the runs around it rather than from the run tuned for it.

- **v** — tuned margin lands within about 4 points at 90 and 95%, within 2 at 99%; misses both ways — _results/runs_shaped.csv (lgbm; chat scale 0.1 folds 1–2; burstgpt_conv folds 4, 8, 13, 16); achieved = 1 − short_minute_pct (a fraction)_
- **v** — 'servers switched on on average' — _Table 2 mean servers on 54–59; David's finding_
- **vf** — 'learned' forecasters are trained (Chronos-2 is not) — _models.md:82. First draft said 'each forecaster', fixed_
- **v** — like-day rule (r ≥ 0.9, total within 15%); 15 and 16 May; ≈3 short minutes at 99.9% — _protocol-amendment-v0.6.md:28, 37_
- **vf** — BurstGPT: 4 like days, 28-day training, run to 100% and left open — _data/processed/folds.csv; protocol-amendment-v0.6.md:48. Fixed for consistency with §6_
- **v** — servers for Azure chat at ten times demand, 55–60 servers — _protocol-amendment-v0.6.md:39_

## b24 · 05-methods · Methods (Table)
Tick key `05-methods-73f30a0cc7`; ticked by: nobody

> Table 2: Reliability reached on the test days by the LightGBM runs tuned for each target (%, range over the like test days). The steady chatbot is reported only up to 99%.

- **v** — Table: achieved reliability per target, ranges over like test days (85.8–90.0, 91.9–96.0, 98.3–99.4; 88.1–92.5, 93.0–96.7, 97.5–99.5, 98.8–100, 99.5–100) — _results/runs_shaped.csv (lgbm; chat scale 0.1 folds 1–2; burstgpt_conv folds 4, 8, 13, 16); achieved = 1 − short_minute_pct (a fraction)_

## b25 · 05-methods · Methods (text)
Tick key `05-methods-c3839e5805`; ticked by: nobody

> ⟦Electricity and carbon.⟧ Idle electricity is the spare server-hours times idle power, [ textIdle electricity (kWh a day)=1.86 textkW×textspare server-hours, ] where each 5-minute interval adds max(S_t-N_t,0)/12 server-hours; we keep it hour by hour. Carbon is each hour's idle kWh times the grid's intensity in that local hour (ERCOT UTC-5, PJM UTC-4 for Azure; the trace's own hour for BurstGPT).

- **v** — idle electricity displayed in words: 1.86 kW × spare server-hours — _wording/layout; same definitions as meetings/metrics-formulas-2026-12-03.md_
- **v** — idle-electricity formula now displayed — _layout only_
- **v** — plain-wording pass, 11 Dec (no number or claim changed) — _wording only_
- **v** — E formula; ERCOT UTC−5, PJM UTC−4; trace hour for BurstGPT — _submission/f1-final-metrics.tex:56–59_

## b26 · 05-methods · Methods (text)
Tick key `05-methods-46ebf1cb9c`; ticked by: nobody

> ⟦Metrics.⟧ A run's achieved reliability on its test day is [ textReliability=1-fractextshort minutes1,440, ] and its carbon on a grid is the sum over hours of the hour's idle kWh times the grid's intensity in that local hour. A margin tuned for a level does not land exactly on it on the test day (Table 2), so the value (kWh or kg) at each level is read by linear interpolation between the two runs whose achieved reliability brackets it, never extrapolated, and averaged over the like days where it can be measured. Between two levels L_1<L_2 the cost per point is [ textcost per point=fracV(L_2)-V(L_1)textpercentage points from L_1 text to L_2, ] where V is the value read at each level; from 95 to 99%, for example, the extra kWh are divided by 4. Two levels cannot be separated when the runs tuned for them reach achieved reliabilities closer than half the gap between their targets. The robustness test, run on idle electricity and on each grid's carbon (all three give the same answer), calls a rising cost robust only if each step costs more per point than the step before, both for the averaged values and on every Azure like day, or on at least 75% of BurstGPT test days. The dirtiest share of a step is [ textdirtiest share=fractextextra carbon in the grid's six dirtiest hourstextextra carbon over the whole day, ] where the extra carbon of each hour is the difference between the runs tuned for the two levels (hourly data exist per run, not per interpolated level). If the extra electricity were flat over the day, this share would be 27.8% on ERCOT and 26.3% on PJM; this benchmark uses only the grid profiles, not our runs.

- **nr** — Plain-wording pass for submission (Reina, 11 Dec): no internal records, no AI phrasing; same facts — _wording only; not rechecked_
- **vf** — Fixed after the check: robustness test run on electricity and on both grids' carbon, same verdicts (checked: robustness_*.csv) — _independent check, 11 Dec (fresh verifier, recomputed from results files); fix rechecked by a second fresh verifier (11 Dec)_
- **v** — displays cut to reliability, cost per point, dirtiest share, written in words; interpolation, carbon and robustness in prose — _wording/layout; same definitions as meetings/metrics-formulas-2026-12-03.md_
- **v** — formulas for R, CO2, interpolation, cost per point, not separable, robustness, dirtiest share — _meetings/metrics-formulas-2026-12-03.md; src/f1_analysis.py:30–52 (carbon interpolated like kWh; dirtiest share from tuned runs)_
- **v** — plain-wording pass, 11 Dec (no number or claim changed) — _wording only_
- **v** — robustness verdict 'tested on idle electricity' — _src/f1_analysis.py robustness(..., value='d_idle_kwh_per_point')_
- **v** — interpolation, never extrapolated, mean over like days — _submission/f1-final-metrics.tex:61–63_
- **vf** — robustness rule 'in total and on every Azure like day / ≥75% BurstGPT days' — _submission/f1-final-metrics.tex:68. 'in total and' was missing, fixed_
- **vf** — flat benchmark 27.8% / 26.3%, added after the first look — _data/carbon/profiles.csv weekday 0.2780 / 0.2626; project/decisions.md D103 (approved 3 Dec, after the 2 Dec first look)_

## b27 · 06-results · Results: the cost of reliability (heading)
Tick key `06-results-771060f110`; ticked by: nobody

> Steady chatbot: the last points cost the most


## b28 · 06-results · Results: the cost of reliability (text)
Tick key `06-results-4dd8f92df2`; ticked by: David

> Table 3 shows the Azure chat result for LightGBM, and Figure 3 shows what the two targets mean minute by minute. Going from 90% to 99% reliability almost doubles the idle electricity, from 215 to 407 kWh a day. The cost rises faster near the top: each point from 90 to 95% costs 11–15 kWh, each point from 95 to 99% about 31 kWh, two to three times as much (Figure 4). The rise appears on both like days. Carbon climbs the same way: each point costs about 4–5 kg CO₂ from 90 to 95% and 10–11 kg from 95 to 99%, on either grid. In all, 90% to 99% adds 60 kg CO₂ a day on ERCOT and 66 kg on PJM; if every day were like the two test days, that is 22–24 tonnes a year for this one group of about 60 servers.

- **v** — Figure 3 now described as the minute-by-minute view — _fig1_steady.py: two-hour close-up, not a cost curve_
- **v** — plain-wording pass, 11 Dec (no number or claim changed) — _wording only_
- **v** — carbon per point 4–5 kg (90→95), 10–11 kg (95→99), either grid — _results/f1_shaped/steps_azure_chat_c0.1.csv, LightGBM like days, cols d_kg_co2_ERCOT_per_point / d_kg_co2_PJM_per_point: ERCOT 3.6–4.7, 9.7–10.0; PJM 3.9–5.2, 10.7–11.0_
- **v** — 215 → 407 kWh — _results/f1_shaped/levels_azure_chat_c0.1.csv; submission/f1-final-metrics.tex:79_
- **v** — 11–15 kWh/pt (90→95), about 31 (95→99), 2–3× — _results/f1_shaped/steps_azure_chat_c0.1.csv: 11.3 / 15.0; 31.8 / 31.1_
- **v** — rise holds on both like days — _results/f1_shaped/robustness_azure_chat_c0.1.csv, LightGBM 95→99: holds, share 1.0_
- **v** — +60 kg ERCOT, +66 kg PJM — _results/f1_shaped/levels_azure_chat_c0.1.csv_
- **vf** — 22–24 tonnes a year 'if every day were like the two test days' — _derived: 60 × 365, 66 × 365; qualifier added after check 1_

## b29 · 06-results · Results: the cost of reliability (text)
Tick key `06-results-aa40e5b40c`; ticked by: nobody

> The choice between the two learned forecasters made little difference. At 99%, Chronos-2 needs 401 kWh a day against LightGBM's 407; copy-yesterday's 99% value could not be measured: on 15 May every one of its runs was already above 99% (at 606–1,125 kWh, far above LightGBM), and on 16 May none reached 99%. Two very different learned forecasters thus need about the same margin. The simple forecast costs more: on 16 May, the only day where it could be measured at 90 and 95%, copy-yesterday needs about a third more idle electricity than LightGBM (Table 3).

- **v** — copy-yesterday about a third more on 16 May at 90 and 95% (284 vs 208; 370 vs 283 kWh) — _results/f1_shaped/levels_azure_chat_c0.1.csv naive_yday and lgbm rows, 2024-05-16_
- **v** — 'the two learned forecasters' (copy-yesterday costs more) — _Steven's finding (was wrong in §8): levels_*.csv copy-yesterday rows_
- **v** — plain-wording pass, 11 Dec (no number or claim changed) — _wording only_
- **v** — Chronos-2 401 vs LightGBM 407 kWh at 99% — _results/f1_shaped/levels_azure_chat_c0.1.csv Chronos-2 99%: 401.24 / 401.29_
- **vf** — copy-yesterday 99% unreadable: 15 May all runs >99% (606–1,125 kWh); 16 May none reached 99% — _results/runs_shaped.csv naive_yday folds 1–2; submission/f1-final-metrics.tex:93 corrected the same way. First draft was wrong_
- **vf** — 'misses grow more slowly than demand' labelled exploratory — _submission/f1-final-metrics.tex:99; project/decisions.md D100_

## b30 · 06-results · Results: the cost of reliability (Table)
Tick key `06-results-2b20e8f226`; ticked by: nobody

> Table 3: Azure chat, LightGBM: idle electricity and carbon per day at each level (mean of 2 like test days), with the other two forecasters' idle electricity below. ^*16 May only, where LightGBM needs 208 and 283 kWh; –: not measurable.

- **v** — Chronos-2 194* / 262 / 401; copy-yesterday 284* / 370* / – — _levels_azure_chat_c0.1.csv: chronos2 90% 16 May only 193.6; 95% mean 272.2, 251.3; 99% 401.2, 401.3; naive_yday 15 May not observed, 16 May 99% not reached_
- **v** — Table values 215/281/407 kWh; 67/88/127 and 74/97/140 kg; servers 54/56/59 — _results/f1_shaped/levels_azure_chat_c0.1.csv; submission/f1-final-metrics.tex:79–81_

## b31 · 06-results · Results: the cost of reliability (Figure)
Tick key `06-results-1d29650a6b`; ticked by: nobody

> Figure 3: Steady chatbot (Azure chat, LightGBM), two hours of 15 May 2024: real demand each minute against the servers switched on when aiming for 90% and for 99%. Dots mark minutes with too few servers; aiming for 99% keeps a few more servers on and leaves far fewer such minutes. Over the whole day, the 90% run is short in 144 minutes (exactly 10%) and the 99% run in 8.

- **v** — whole day: 90% run short 144 minutes, 99% run 8 — _fig1_steady.py rerun 11 Dec by Reina's AI: prints 27 3 144 8_
- **v** — Figure 3 merged from David's branch: demand vs servers on at 90% and 99%, 15 May, 22:00–24:00; 'far fewer such minutes' — _figures/fig1_steady.py (prints 27 vs 3 short minutes in the window, per its docstring; not rerun here)_

## b32 · 06-results · Results: the cost of reliability (Figure)
Tick key `06-results-1e896f77b2`; ticked by: nobody

> Figure 4: Idle electricity per percentage point of reliability for each step up (LightGBM). Dots are like test days, bars their mean; steps that could not be measured on a day are left out, so the bars average 2 and 2 days (steady chatbot) and 3, 4 and 3 days (bursty chatbot). Note the different scales: the bursty chatbot is a scaled upper bound.

- **v** — bars average 2 and 2 (steady), 3, 4 and 3 (bursty) — _Steven's finding: five bars in fig_steps.pdf; steps_*.csv ok + like_day_
- **v** — plain-wording pass, 11 Dec (no number or claim changed) — _wording only_
- **v** — reads only LightGBM like-day 'ok' rows — _figures/fig_steps.py:19; checker re-ran it, PNG identical_
- **v** — means 13.1, 31.5 (Azure); 216.7, 521.0, 3,212.8 (BurstGPT) — _results/f1_shaped/steps_azure_chat_c0.1.csv; results/f1_shaped/steps_burstgpt_burstgpt_conv_c4.561e-05.csv_
- **v** — 'bars average 2, 3, 4 and 3 days' — _added at 754c745 from the checker's suggestion_

## b33 · 06-results · Results: the cost of reliability (heading)
Tick key `06-results-c991416130`; ticked by: nobody

> Bursty chatbot: past 99%, steeper still


## b34 · 06-results · Results: the cost of reliability (text)
Tick key `06-results-4d84ef5cea`; ticked by: nobody

> With BurstGPT's four like test days we can go past 99% (Table 4, Figure 5). LightGBM needs 2,564, 3,582, 5,666, 8,589 and 10,063 kWh a day at 90, 95, 99, 99.9 and 100% (100% cannot be separated from 99.9%; see below). The cost per point rises at every step up to 99.9% (Figure 4): about 180–280 kWh per point from 90 to 95%, 480–600 from 95 to 99%, and 1,600–4,500 from 99 to 99.9%; in carbon, about 60–90, 150–210 and 510–1,560 kg CO₂ per point (ERCOT and PJM). For LightGBM the rise appears from 95 to 99% and from 99 to 99.9% on at least three of the four days. Between 99.9 and 100% the runs tuned for the two targets reach almost the same reliability on the test days, so we cannot separate them and leave 100% open. Chronos-2 again lands next to LightGBM (5,670 against 5,666 kWh at 99%), and copy-yesterday needs 6,120 kWh.

- **vf** — Fixed after the check: copy-yesterday 6,120 kWh at 99% added (checked: levels_burstgpt mean) — _independent check, 11 Dec (fresh verifier, recomputed from results files); fix rechecked by a second fresh verifier (11 Dec)_
- **v** — 100% value flagged as not separable — _Steven's finding; tables/burstgpt.tex †_
- **v** — Chronos-2 BurstGPT runs complete: 20 runs (4 folds × 5 levels), forecast hashes match — _David's walkthrough check, 11 Dec (meetings/walkthrough-check-david-2026-12-11.md on david/report, 7e04c65)_
- **v** — plain-wording pass, 11 Dec (no number or claim changed) — _wording only_
- **v** — carbon per point about 60–90, 150–210, 510–1,560 kg — _results/f1_shaped/steps_burstgpt_burstgpt_conv_c4.561e-05.csv, LightGBM like days, same cols: ERCOT 57.1–88.1, 151.1–189.6, 506.3–1,422.3; PJM 63.1–91.0, 162.9–208.6, 556.8–1,564.3_
- **v** — 2,564 / 3,582 / 5,666 / 8,589 / 10,063 kWh — _results/f1_shaped/levels_burstgpt_burstgpt_conv_c4.561e-05.csv LightGBM means_
- **vf** — 180–280, 480–600, 1,600–4,500 kWh/pt; rises 'up to 99.9%' — _results/f1_shaped/steps_burstgpt_burstgpt_conv_c4.561e-05.csv: 182–277, 480–603, 1,609–4,519; 99.9→100 not separable. 'every step' was fixed_
- **v** — holds on ≥3 of 4 days (95→99, 99→99.9) — _results/f1_shaped/robustness_burstgpt_*.csv LightGBM, share 0.75_
- **v** — 99.9 vs 100 not separable — _results/f1_shaped/steps_burstgpt_burstgpt_conv_c4.561e-05.csv status; protocol-amendment-v0.6.md:69_
- **v** — Chronos-2 5,670 vs 5,666 — _results/f1_shaped/levels_burstgpt_burstgpt_conv_c4.561e-05.csv_

## b35 · 06-results · Results: the cost of reliability (text)
Tick key `06-results-be6a23bf25`; ticked by: nobody

> The amounts are far larger than on the steady chatbot because bursty demand needs a much larger margin, and because scaling a small service up keeps its bursts; so what we report is the shape of the curve; the size is an upper bound.

- **v** — plain-wording pass, 11 Dec (no number or claim changed) — _wording only_
- **inf** — bursts and scaling explain the size; the shape is the finding — _Interpretation; scaling rule in protocol-amendment-v0.6.md:45–47_

## b36 · 06-results · Results: the cost of reliability (Table)
Tick key `06-results-24762543f7`; ticked by: nobody

> Table 4: BurstGPT (scaled), idle electricity and carbon per day at each level: mean over the like test days where the level could be measured (3 days at 90%, 99.9% and 100%, 4 otherwise). †100% cannot be separated from 99.9% on the test days.

- **v** — plain-wording pass, 11 Dec (no number or claim changed) — _wording only_
- **v** — Table 3 values and days read (3/4/4/3/3) — _tables/make_tables.py from results/f1_shaped/levels_burstgpt_burstgpt_conv_c4.561e-05.csv; checker re-ran it: byte-identical_

## b37 · 06-results · Results: the cost of reliability (Figure)
Tick key `06-results-435def30e3`; ticked by: nobody

> Figure 5: Bursty chatbot (BurstGPT, scaled): idle electricity per day at each level for LightGBM and Chronos-2. Lines are means over the like test days where the level could be measured; dots are single days. 100% cannot be separated from 99.9%.

- **v** — Figure 5 merged from David's branch: LightGBM and Chronos-2 by level, lines = means, dots = days — _figures/fig2_bursty.py; results/f1_shaped/levels_burstgpt_*.csv_

## b38 · 06-results · Results: the cost of reliability (heading)
Tick key `06-results-28852b6930`; ticked by: nobody

> Carbon: the grid matters more than the hour


## b39 · 06-results · Results: the cost of reliability (text)
Tick key `06-results-8fa875dbba`; ticked by: nobody

> The same idle electricity emits about 10% more CO₂ on PJM than on ERCOT (Table 3). The timing of the extra carbon matters less. If the extra electricity of a step were spread evenly over the day, 27.8% (ERCOT) or 26.3% (PJM) of its carbon would fall in the grid's six dirtiest hours. For LightGBM on Azure chat we find 27–28% on ERCOT and 22–23% on PJM; on BurstGPT 24–28% on ERCOT and 26–34% on PJM. The extra servers follow when people use the service, and in our data that does not concentrate in the dirtiest hours. Figure 6 shows this for the steady chatbot's most expensive step: the extra carbon is spread over the whole day on both grids. Which grid a service runs on changes its carbon more than which hours its extra servers run.

- **v** — sentence pointing to the new timing figure — _wording_
- **v** — 'does not concentrate in' (was 'line up with') — _Steven's finding_
- **v** — PJM ≈10% above ERCOT — _results/f1_shaped/levels_azure_chat_c0.1.csv ratio 1.10; submission/f1-final-metrics.tex:81_
- **v** — flat benchmark 27.8 / 26.3% — _data/carbon/profiles.csv; D103_
- **vf** — LightGBM: Azure 27–28 / 22–23%; BurstGPT 24–28 / 26–34% — _results/f1_shaped/dirtiest_share_*.csv LightGBM rows: Azure 27.0–27.7 / 21.5–23.2; BurstGPT 23.8–27.9 / 26.2–33.5. First draft used all-forecaster ranges, fixed_

## b40 · 06-results · Results: the cost of reliability (Figure)
Tick key `06-results-96ef7f7652`; ticked by: nobody

> Figure 6: Extra carbon of the step from 95 to 99% in each hour, steady chatbot (Azure chat, LightGBM, mean of the two like test days), on each grid in its own local time. Dark bars are the grid's six dirtiest hours.

- **v** — Figure: extra kg per hour, 95→99% step, Azure LightGBM, mean of 15–16 May; 27% ERCOT, 22% PJM in dirtiest hours — _figures/fig_q3_timing.py; per-day shares 0.2761/0.2696 and 0.2169/0.2155 equal results/f1_shaped/dirtiest_share_azure_chat_c0.1.csv_

## b41 · 06-results · Results: the cost of reliability (heading)
Tick key `06-results-6788827cd9`; ticked by: nobody

> Further checks

- **v** — new subsection 'Further checks': sensitivity and side tests moved out of 6.2 and 6.3 (11 Dec) — _structure only_

## b42 · 06-results · Results: the cost of reliability (text)
Tick key `06-results-e23f953aaa`; ticked by: nobody

> ⟦Sensitivity.⟧ With 2.7 kW instead of 1.86 kW of idle power, every kWh and kg scales by 1.45; the pattern is unchanged. The unscaled Azure chat demand (one-tenth as many servers) and the Azure coding service show the same rising pattern, but with too few servers or days to call the rise robust.

- **v** — plain-wording pass, 11 Dec (no number or claim changed) — _wording only_
- **v** — 'unscaled Azure chat demand (one-tenth as many servers)', reworded from 'unscaled Azure fleet' on 11 Dec — _protocol-amendment-v0.6.md:39 (the main run scales demand ×10); results/f1_shaped/levels_azure_chat_c1.0.csv_
- **v** — 2.7 kW scales by 1.45 — _2.7 / 1.86 = 1.452; submission/f1-final-metrics.tex:101_
- **v** — unscaled Azure chat and coding: same pattern, verdict inconclusive — _robustness_azure_chat_c1.0.csv, robustness_azure_coding_c0.1.csv; submission/f1-final-metrics.tex:100_

## b43 · 06-results · Results: the cost of reliability (text)
Tick key `06-results-55ba92648c`; ticked by: nobody

> ⟦One margin for the whole day.⟧ In a side test on Azure chat, a single margin for the whole day (M_t=c) instead of a share of the forecast gives 391 kWh at 99% (against 407), consistent with the forecast misses growing much more slowly than demand through the day.

- **v** — plain-wording pass, 11 Dec (no number or claim changed) — _wording only_
- **v** — single all-day margin 391 kWh at 99% (against 407), Azure chat, exploratory — _submission/f1-final-metrics.tex:99; results/f1_shaped/levels_azure_chat_c0.1.csv_
- **v** — moved from 6.1 into Further checks (11 Dec) — _structure only_

## b44 · 06-results · Results: the cost of reliability (text)
Tick key `06-results-0c3293d80f`; ticked by: nobody

> ⟦The margin rule must suit the service.⟧ In a side test added after the main results, we applied Azure chat's share-of-forecast margin to BurstGPT. At 99% it cost 5.1 times more idle electricity than the hour-of-day margin for LightGBM (28,704 against 5,666 kWh a day) and 8.5 times more for Chronos-2.

- **v** — plain-wording pass, 11 Dec (no number or claim changed) — _wording only_
- **vf** — 5.1× LightGBM (28,704 vs 5,666); 8.5× Chronos-2 (48,072 vs 5,670); exploration — _results/exploration/f1_pct_burstgpt/; project/decisions.md D106; board AI-88. First draft mixed the two, fixed_

## b45 · 06-results · Results: the cost of reliability (heading)
Tick key `06-results-eedcde7ecf`; ticked by: nobody

> Answers to our three questions


## b46 · 06-results · Results: the cost of reliability (text)
Tick key `06-results-f0969b8423`; ticked by: nobody

> How much more? On the steady chatbot, 90% to 99% roughly doubles idle electricity and adds 60–66 kg CO₂ a day for about 60 servers. Does it keep climbing? Yes: each step costs more per point than the one before, in electricity and in carbon. The rise passes our robustness test for LightGBM from 95 to 99% on both chatbots and from 99 to 99.9% on the bursty one, and for Chronos-2 from 95 to 99% on the bursty one; the other steps and forecasters are inconclusive, and 100% cannot be separated from 99.9%. When does the carbon land? Across the day, where the users are: for LightGBM the grid's six dirtiest hours receive 22–34% of the extra carbon, never concentrated there: about what an even spread would give (26–28%) on ERCOT, and on PJM less for the steady chatbot and about even or somewhat more for the bursty one, so the grid a service runs on matters more than the hours its extra servers run.

- **nr** — Plain-wording pass for submission (Reina, 11 Dec): no internal records, no AI phrasing; same facts — _wording only; not rechecked_
- **vf** — Fixed after the check: 'robustly in both' (electricity and carbon) — _independent check, 11 Dec (fresh verifier, recomputed from results files); fix rechecked by a second fresh verifier (11 Dec)_
- **v** — dirtiest-hour range is LightGBM only; PJM: less for steady, about even or more for bursty (26–34%) — _Steven: dirtiest_share_*.csv lgbm; copy-yesterday Azure PJM 18.8%_
- **v** — plain-wording pass, 11 Dec (no number or claim changed) — _wording only_
- **v** — 'in electricity and in carbon' and robustness — _carbon per point rises step to step in both step files; robustness test run on kWh and on each grid's carbon, same verdicts (robustness_*.csv; David's check 11 Dec)_
- **v** — roughly doubles; 60–66 kg; about 60 servers — _results/f1_shaped/levels_azure_chat_c0.1.csv; submission/f1-final-metrics.tex:79–81_
- **nr** — robust: LightGBM 95→99 both, 99→99.9 bursty; Chronos-2 95→99 bursty — _robustness_burstgpt_*.csv rows 0, 9, 18 (Chronos-2 share 0.75). Rewritten at 754c745 with the checker's wording; submission/f1-final-metrics.tex:91 fixed too_
- **v** — 22–34%, never concentrated; ≈ even on ERCOT, less for steady chatbot on PJM — _results/f1_shaped/dirtiest_share_*.csv LightGBM; flat 27.8 / 26.3. Rewritten at 754c745 with the checker's wording_

## b47 · 07-shift · Extension: moving demand to clean hours (text)
Tick key `07-shift-eed7a809e6`; ticked by: nobody

> Our main result says the extra carbon of reliability follows when people use the service. A natural follow-up is whether a price signal—for example a surcharge in busy or dirty hours—could move some of that use to cleaner hours. We added this extension after seeing the main results, so it was not planned in advance and its results are tentative.

- **v** — plain-wording pass, 11 Dec (no number or claim changed) — _wording only_
- **v** — 'exploratory and its results are tentative' (11 Dec) — _label only; matches abstract and captions_
- **v** — approved after the results, so exploratory — _project/decisions.md D111_

## b48 · 07-shift · Extension: moving demand to clean hours (text)
Tick key `07-shift-dffeb0a90f`; ticked by: nobody

> ⟦What we can and cannot answer.⟧ We do not model how people respond to a price. Instead we assume a response—a fixed share of each charged hour's demand moves later—and measure what it does to servers and carbon. The result answers a break-even question: how much demand must move to save how much carbon. Whether a given price moves that much demand needs a price elasticity for AI services by hour, which we did not measure and could not find.

- **v** — plain-wording pass, 11 Dec (no number or claim changed) — _wording only_
- **v** — assumed response; break-even framing — _project/decisions.md D114 (Reina chose option 1)_
- **vf** — elasticity 'not measured or sourced' — _D114. First draft said 'did not find' with no search recorded, fixed_

## b49 · 07-shift · Extension: moving demand to clean hours (text)
Tick key `07-shift-ba68e6ce2b`; ticked by: nobody

> ⟦Design.⟧ On each test day we put a charge on six hours, chosen in one of three ways from the training days: P1, the six busiest hours; P2, the six dirtiest hours that are not among the six cleanest; and P3, the six hours, other than the clean ones, where demand times carbon intensity is highest. A share of the demand in each charged hour (10% or 20%) then moves to the six cleanest hours that are not charged, waiting at most 12 or 24 hours. Each test day is treated as repeating, as like days assume, so demand moved past midnight lands in the morning of the same simulated day; demand that cannot reach a clean hour in time stays where it is, and none is lost. The forecast is lowered by the moved share in charged hours and raised by the moved amount in clean hours, the margin is re-tuned and the simulator is left unchanged. All combinations of the three choices, two shares, two waiting limits and two grids, plus a run with no shift that reproduces the main results, give 750 LightGBM runs. We found no published figure for the power of a busy server, so we report the moved work's own carbon per kW of that power. We chose P3 as the main case before seeing any results. Because a fixed share of each charged hour moves, charging a busy, dirty hour moves more demand away from more carbon than charging a quiet one; P2 looks only at how dirty an hour is, so it can charge quiet hours where little demand moves. On Azure chat, busy hours also hold the largest margins, because the margin grows with the forecast, so moving demand out of them may also switch off idle servers.

- **vf** — Fixed after the check: 'may also switch off idle servers' (mechanism not isolated) — _independent check, 11 Dec (fresh verifier, recomputed from results files); fix rechecked by a second fresh verifier (11 Dec)_
- **v** — day treated as repeating; destination = clean hours not charged; forecast lowered in charged hours, raised by the moved amount in clean hours — _David: src/shift.py:13–18, 78, 85, 126–133; D111, D113_
- **wait** — open: David's review of the D112 exception in the shift-run file check (moved here when §5 Verification was dropped) — _project/decisions.md D112_
- **v** — plain-wording pass, 11 Dec (no number or claim changed) — _wording only_
- **v** — P3 chosen as main before any result was viewed — _project/decisions.md D113 (Reina: 'both busyness and dirtiness should be taken into consideration')_
- **v** — why P3: a fixed share moves, so busy and dirty hours move more demand away from more carbon; P2 can charge quiet hours — _reasoning from the design (src/shift.py share of charged-hour demand); Reina and AI, 11 Dec_
- **v** — Azure chat busy hours hold the largest margins (margin = c × forecast) — _§5 Margin rules (M = cF); not claimed for BurstGPT_
- **v** — Design paragraph shortened 11 Dec ('spread evenly', '25 scenarios' dropped) — _wording only_
- **v** — P1 / P2 / P3 definitions; 10/20%; 12/24 h; even spread; unmovable demand stays — _project/decisions.md D113; src/shift.py:6–16 (busy hours from training days; clean / dirty from the grid profile)_
- **v** — forecast adjusted; margin re-tuned; simulator unchanged — _src/shift.py:17–20_
- **v** — 25 scenarios, 750 runs; baseline reproduces main results — _results/exploration/shift_v2/runs_*.csv (250 + 500); D112; board_
- **v** — serving carbon per kW of busy power — _D114; no sourced busy-power figure_

## b50 · 07-shift · Extension: moving demand to clean hours (text)
Tick key `07-shift-5ff8cf7d0f`; ticked by: nobody

> ⟦Idle carbon falls with the amount moved.⟧ Moving 10–20% of charged-hour demand moves at most about 9% of the day's demand on average over the like days (11% on one day), because the charged hours are six of 24 and some cannot reach a clean hour within the wait. That cuts idle carbon at 95 and 99% by up to about 9% (Figure 7, Table 5); for P3 with 20% moved and a 24-hour wait, by 5–8% on both chatbots (about 8 kg and 120–130 kg CO₂ a day at 99%). Idle carbon falls on every like day in 81 of the 96 combinations of scenario and level at 95 and 99% (4 moved nothing; the mixed ones are all on PJM); at 90% the value often cannot be measured, because every run was more reliable, and above 99% BurstGPT on PJM is mixed. Across all three rules, the cut depends mostly on how much demand moves, not on which hours are charged: each percent of the day's demand moved saves roughly 1% of idle carbon (median 0.75–1.5% across the two chatbots and the two levels). The re-tuned margin is smaller after the shift; we did not isolate the mechanism, and on the steady chatbot the peak number of servers even rose.

- **vf** — Fixed after the check: mixed combinations 'all on PJM' — _independent check, 11 Dec (fresh verifier, recomputed from results files); fix rechecked by a second fresh verifier (11 Dec)_
- **v** — plain-wording pass, 11 Dec (no number or claim changed) — _wording only_
- **vf** — at most ~9% of day's demand on average (11% on one day) — _results/exploration/shift_v2/analysis_params.csv: highest scenario mean 9.3%; one BurstGPT day 10.7%_
- **v** — idle carbon cut up to ~9% — _results/exploration/shift_v2/analysis_summary.csv: largest cut 8.8%_
- **v** — P3 20% 24 h: 5–8%; ~8 kg and 120–130 kg at 99% — _results/exploration/shift_v2/analysis_summary.csv: 5.1–8.2%; 7.78 / 7.57 kg; 120.9 / 130.2 kg_
- **vf** — same sign in 81 of 96 scenario-levels; 90% often unreadable; BurstGPT PJM above 99% mixed — _results/exploration/shift_v2/analysis_summary.csv (4 moved nothing; 11 mixed, mostly PJM; 44 of 48 rows at 90% not observed)_
- **v** — ≈1% idle carbon per 1% moved; median 0.75–1.5 — _recomputed from results/exploration/shift_v2/analysis_summary.csv + results/exploration/shift_v2/analysis_params.csv: 0.75, 0.87, 1.02, 1.47_
- **vf** — mechanism not isolated; chat peak servers rose — _results/exploration/shift_v2/runs_chat_c0.1.csv: c 0.162→0.153, peak 83→94 (ERCOT P3 20% 24 h 99%). First draft said 'flattening the peak', contradicted, fixed_

## b51 · 07-shift · Extension: moving demand to clean hours (text)
Tick key `07-shift-f6a79222aa`; ticked by: nobody

> ⟦The work itself emits less when the rule targets carbon.⟧ Running the moved work in cleaner hours saves carbon in proportion to the busy-server power. With 20% moved and a 24-hour wait on ERCOT, P2 and P3 save about 3.6–4.1 kg CO₂ a day per kW of busy power; on PJM, whose intensity varies little over the day, P3 saves only 0.7–1.2. These savings use average intensity; we did not measure the marginal effect. P1 saves the least and can even add carbon, because some of the busiest hours are already clean, so it moves work between clean hours. For the steady chatbot with P3 at 20% and 24 hours on ERCOT, the serving saving (3.65 kg per kW) exceeds the idle saving (7.8 kg) whenever a busy server draws more than about 2.1 kW, against 1.86 kW when idle.

- **v** — plain-wording pass, 11 Dec (no number or claim changed) — _wording only_
- **vf** — ERCOT P2/P3: 3.6–4.1 kg/kW — _results/exploration/shift_v2/analysis_params.csv: chat 4.05 / 3.65; BurstGPT 3.72 / 4.00_
- **vf** — PJM P3: 0.7–1.2 kg/kW — _results/exploration/shift_v2/analysis_params.csv: 0.67 (chat), 1.17 (BurstGPT)_
- **vf** — average-intensity caveat — _protocol-amendment-v0.6.md:15_
- **v** — P1 saves least, can add carbon — _results/exploration/shift_v2/analysis_params.csv: BurstGPT P1 12 h ERCOT +0.15 / +0.31; P1 charges clean hours 10, 11, 14_
- **v** — break-even ≈2.1 kW vs 1.86 idle — _7.78 / 3.65 = 2.13_

## b52 · 07-shift · Extension: moving demand to clean hours (text)
Tick key `07-shift-8ca901eda3`; ticked by: nobody

> ⟦Waiting limits matter.⟧ With a 12-hour limit, some charged hours have no clean hour within reach: on ERCOT the evening hours cannot reach the late-morning clean hours, and on PJM the daytime peak cannot reach the night. A 24-hour window, the turnaround that batch services already offer [13, 2], lets all charged demand move.

- **v** — 12 h: ERCOT evening and PJM daytime cannot reach clean hours; 24 h moves all — _results/exploration/shift_v2/analysis_params.csv unmoved hours (ERCOT 19–20 local; PJM 4, 8–12 local); none with 24 h_
- **v** — 24-hour batch turnaround — _OpenAI Batch, Anthropic Message Batches pages re-fetched 11 Dec_

## b53 · 07-shift · Extension: moving demand to clean hours (Table)
Tick key `07-shift-60a6921a1a`; ticked by: nobody

> Table 5: Demand shift (tentative), all scenarios at 99% reliability, mean over like days. Moved: share of the day's demand moved (%). Idle: change in idle carbon against no shift (%). Serv.: change in the carbon of the moved work, kg CO₂ per day per kW of busy-server power (average intensity). Negative values mean less carbon. P1 busiest hours; P2 dirtiest hours; P3 busy × dirty (main).

- **v** — Caption label '(exploration)' changed to '(tentative)' (Reina, 11 Dec) — _Wording only; §7 text still says the extension was approved after the main results were viewed (D111)_
- **v** — Table 4 values; 'negative = less carbon' — _tables/make_tables.py from results/exploration/shift_v2/analysis_summary.csv + results/exploration/shift_v2/analysis_params.csv; checker re-ran it: byte-identical; sign convention checked_

## b54 · 07-shift · Extension: moving demand to clean hours (Figure)
Tick key `07-shift-bc266e263a`; ticked by: nobody

> Figure 7: Demand shift (tentative): change in idle carbon at 99% reliability against the share of the day's demand moved, one point per scenario (rule × share × wait × grid), mean over like days. The cut roughly follows the amount moved, whichever hours are charged.

- **v** — Caption label '(exploration)' changed to '(tentative)' (Reina, 11 Dec) — _Wording only; §7 text still says the extension was approved after the main results were viewed (D111)_
- **vf** — script reads SUM + PAR at 99%; 'roughly follows' — _figures/fig4_shift.py; PNG re-made identical. 'follows' softened to 'roughly follows'_

## b55 · 08-implications · Implications and business model (text)
Tick key `08-implications-f1126f01eb`; ticked by: Steven

> ⟦For providers.⟧ Given these answers, four things follow. (1) A 99% or higher target should be a deliberate choice, with its carbon shown next to its price, because the last points cost the most. (2) A larger pre-trained forecaster (Chronos-2) lowered the bill little, if at all: it stayed within about 7% of LightGBM at every level and about even at 99%; the simple copy-yesterday forecast cost more on average wherever it could be measured. (3) Where a service runs matters more for its carbon than when its extra servers run. (4) Margins should be sized for each kind of traffic, not copied from one service to another (§6, Further checks).

- **vf** — Fixed after the check: (2) Chronos-2 within about 7% of LightGBM, about even at 99%; copy-yesterday 'on average' — _independent check, 11 Dec (fresh verifier, recomputed from results files); fix rechecked by a second fresh verifier (11 Dec)_
- **v** — (2) Chronos-2 did not lower the bill vs LightGBM; copy-yesterday cost more where measured — _Steven's finding (was wrong): BurstGPT 6,120 vs 5,666 kWh at 99%; Azure 16 May 90/95%_
- **v** — trimmed 11 Dec: numbers dropped, points refer back to §6 (5–8.5× now only in 6.4) — _wording only_
- **v** — (1)–(3) from the main results — _§6 values above_
- **inf** — 'should be a deliberate choice, with its carbon shown' — _Recommendation_

## b56 · 08-implications · Implications and business model (text)
Tick key `08-implications-da24cfe01b`; ticked by: Steven

> ⟦A price for waiting already exists.⟧ Providers already pay customers to wait. OpenAI's Batch API costs 50% less in exchange for results within 24 hours [13], and its asynchronous completion windows cost 30% less for a 2-hour window and 40% less for an 8-hour window [14]; Anthropic's batch processing also costs 50% of standard prices with a 24-hour window [2]. None of the pages we read links these windows to the grid's clean hours or to carbon. Our extension, which assumes how much demand moves rather than modelling prices, shows what such a link could save: the idle saving grows with the amount of demand that moves, and the serving saving depends on moving it into hours that are actually cleaner. Two customer groups need different mechanisms (Table 6).

- **v** — extension assumes how much demand moves; 'what such a link could save' — _Steven's finding_
- **v** — OpenAI Batch 50% / 24 h; async windows 30% (2 h), 40% (8 h); Anthropic 50% / 24 h — _provider pages re-fetched 11 Dec; D114_
- **v** — no page links windows to carbon — _four pages re-fetched; 0 hits_

## b57 · 08-implications · Implications and business model (Table)
Tick key `08-implications-96efb11cab`; ticked by: Steven

> Table 6: How a clean-hour price signal could reach each customer group (proposals, not tested).

- **inf** — Mechanisms for developers and consumers — _Proposals, not tested (caption says so); D114 scope: developers and consumers_

## b58 · 08-implications · Implications and business model (text)
Tick key `08-implications-84e0c650d7`; ticked by: Steven

> ⟦Developers.⟧ Developers already choose between standard, flexible and batch processing, so the simplest change is to make the discounted windows carbon-aware: a job submitted in the evening is promised for the next clean hours instead of “within 24 hours”. A surcharge in the charged hours of P3 would add a stick to that carrot. This also extends our main finding: services differ not only in the reliability they need but in how long they can wait, and both can be priced.

- **inf** — carbon-aware windows; surcharge on P3 hours — _Proposal, D114_

## b59 · 08-implications · Implications and business model (text)
Tick key `08-implications-204a8952a0`; ticked by: Steven

> ⟦Consumers.⟧ Chat subscribers do not see a price per message, so a price change must become something they notice at the moment they act. Defaults are the strongest lever: long, non-urgent tasks could offer “deliver by morning” as the pre-selected option, so the work moves unless the person opts out. Usage allowances that count clean-hour messages for less, as phone plans once did with free nights, would reward people who can choose when to work. Short interactive chat would stay instant; the target is the heavy, delayable work.

- **inf** — defaults, clean-hour allowances — _Proposal, D114; phone-plan analogy is illustrative_

## b60 · 08-implications · Implications and business model (text)
Tick key `08-implications-640eb6fdbd`; ticked by: Steven

> ⟦When the clean hours fall.⟧ The same rule asks different things on different grids (Figure 1, §7). On ERCOT the ask is “use AI at midday”, which fits a working day; on PJM only work that can wait overnight, often automated, can follow it, and its flat intensity means the moved work itself saves little carbon. We expect a clean-hour price to be most realistic on grids whose clean hours fall in the working day, such as solar-heavy ones; we did not test other grids.

- **vf** — Fixed after the check: PJM: 'the moved work itself saves little carbon' (idle carbon still falls) — _independent check, 11 Dec (fresh verifier, recomputed from results files); fix rechecked by a second fresh verifier (11 Dec)_
- **v** — trimmed 11 Dec: clean-hour times now by reference to Figure 1 and §7 — _wording only_
- **v** — ERCOT clean late morning, charge evening / early morning; PJM clean at night, charge daytime — _results/exploration/shift_v2/analysis_params.csv P3 charged hours: ERCOT local 20, 21, 3, 6, 7, 8; PJM 9–14 (+21)_
- **vf** — PJM saves little because its profile is flat — _§7 and profiles.csv. First draft gave a different reason, fixed_
- **inf** — most realistic on solar-heavy grids — _Stated as an expectation; not tested_

## b61 · 08-implications · Implications and business model (text)
Tick key `08-implications-bdace41d5d`; ticked by: Steven

> ⟦Long-term consequences.⟧ If such pricing worked, heavy AI work would become asynchronous—submitted in the evening and read in the morning, as dishwashers are run overnight. Three risks come with it. Rebound: cheaper clean hours may raise total use, which our runs, holding demand fixed, do not capture and which could cancel the saving. New peaks: if everyone moves to the same clean hours, those hours become the new peak, so the charged hours must be updated as demand and the grid change; we expect clean hours to move toward midday as solar grows. Fairness: people with deadlines or fixed schedules would pay more, although we expect a global user base to fill one region's night with another region's day. The business case for the provider is that less idle margin was needed in our runs, so part of the discount could be paid from the idle electricity it no longer spends (peak capacity did not always fall, §7); pricing that case needs an hourly power price and server cost, which we leave to future work.

- **vf** — Fixed after the check: discount paid from idle electricity, not capacity (peak did not always fall, §7) — _independent check, 11 Dec (fresh verifier, recomputed from results files); fix rechecked by a second fresh verifier (11 Dec)_
- **v** — 'we expect a global user base to …' now labelled an expectation — _Steven's finding_
- **inf** — rebound, new peaks, fairness; clean hours move to midday with solar — _Expectations, labelled as such_
- **vf** — 'less idle margin was needed in our runs' — _First draft said 'a flatter load needs fewer servers', contradicted; fixed_

## b62 · 09-lessons · Limitations, lessons and what we would do better (heading)
Tick key `09-lessons-a7c04c64ed`; ticked by: nobody

> Limitations


## b63 · 09-lessons · Limitations, lessons and what we would do better (text)
Tick key `09-lessons-ba7a96ed92`; ticked by: nobody

> ⟦Test days.⟧ The steady chatbot gives only two like test days (15 and 16 May), and the bursty chatbot four, so every cost per point rests on a handful of days. Two days cannot measure 99.9% (about one short minute a day), so we stop at 99% for the steady chatbot. We tested only days that resemble the day before; even then the tuned margin missed its target by up to four points (Table 2). On unusual days, such as holidays or product launches, the forecast would likely miss by more, and keeping the same target would likely cost more than we report.

- **vf** — Fixed after the check: 'would likely miss by more' — _independent check, 11 Dec (fresh verifier, recomputed from results files); fix rechecked by a second fresh verifier (11 Dec)_
- **v** — two like test days for the steady chatbot, four for the bursty one; stop at 99% — _results/f1_shaped levels files; §5 Test design_
- **v** — tuned margin missed by up to four points; unusual days would likely miss by more — _Table 2 (results/runs_shaped.csv); 'likely' is an expectation_

## b64 · 09-lessons · Limitations, lessons and what we would do better (text)
Tick key `09-lessons-26b6791c4c`; ticked by: nobody

> ⟦What we count.⟧ We count only the electricity of servers that are on but idle, because that is what the margin adds. We leave out cooling and power-delivery overhead, the energy of switching servers on, the embodied carbon of building them and the forecaster's own computing. All but the last would add to the cost of a margin (the forecaster's computing is the same at every level), so the steady chatbot's numbers likely understate the real cost.

- **vf** — Fixed after the check: forecaster's computing does not grow with the margin — _independent check, 11 Dec (fresh verifier, recomputed from results files); fix rechecked by a second fresh verifier (11 Dec)_
- **v** — idle electricity only; cooling, power delivery, start-up, embodied carbon and the forecaster's computing left out; steady chatbot likely understates — _§9 rewritten 11 Dec (Reina: 'the written ones are far from enough'); earlier §9 text; David's finding_

## b65 · 09-lessons · Limitations, lessons and what we would do better (text)
Tick key `09-lessons-46eb2e9450`; ticked by: nobody

> ⟦Grid carbon.⟧ Our intensities come from one month (May 2024) and are averaged into a typical weekday and a typical non-weekday per grid, so a run charges each hour its typical intensity, not the intensity of that actual day. They use EIA's emission factors for burning each fuel, with no life-cycle emissions. They are about 6% above Electricity Maps' values, and the PJM series match best with a one-hour offset that we could not explain (§4). We use average, not marginal, intensity: the plant that actually responds to an extra server may be cleaner or dirtier than the average, so our carbon could be off in either direction.

- **v** — one month, typical weekday and non-weekday profiles; EIA combustion factors — _§4 Grid carbon; data/carbon/README.md_
- **v** — about 6% above Electricity Maps; unexplained one-hour PJM offset; average vs marginal could err either way — _§4 (Steven's cross-check); earlier §9 text_

## b66 · 09-lessons · Limitations, lessons and what we would do better (text)
Tick key `09-lessons-31b632773a`; ticked by: nobody

> ⟦Simulation.⟧ The servers are simulated. Capacity per server comes from public benchmarks; servers are ready exactly when the 10-minute forecast lead ends, with no start-up energy or delay. We count short minutes, not the waiting time or the requests users actually lose, so “reliability” here is a capacity measure, not a measure of user experience. BurstGPT is scaled up from a small service and keeps that service's spikes, so its results are an upper bound for a service of Azure chat's size.

- **nr** — Plain-wording pass for submission (Reina, 11 Dec): no internal records, no AI phrasing; same facts — _wording only; not rechecked_
- **vf** — Fixed after the check: servers ready when the 10-minute lead ends (instead of 'start instantly') — _independent check, 11 Dec (fresh verifier, recomputed from results files); fix rechecked by a second fresh verifier (11 Dec)_
- **v** — simulated servers; benchmark capacity; instant start; fixed 10-minute lead; short minutes, not waiting time; BurstGPT an upper bound — _§5 Simulated provider; §4 Traffic_

## b67 · 09-lessons · Limitations, lessons and what we would do better (text)
Tick key `09-lessons-71d36317ba`; ticked by: nobody

> ⟦The extension.⟧ The demand-shift runs (§7) assume how much demand moves and treat each test day as repeating. They do not model prices, customer behaviour or rebound, and we found no measured figure for how many AI requests a clean-hour price would move.

- **v** — extension assumes how much demand moves; each day repeats; no measured price response found — _§7 Design_

## b68 · 09-lessons · Limitations, lessons and what we would do better (heading)
Tick key `09-lessons-1c9efbc61f`; ticked by: nobody

> What we learned: technical


## b69 · 09-lessons · Limitations, lessons and what we would do better (text)
Tick key `09-lessons-1f0ce43c86`; ticked by: nobody

> ⟦Compare at equal reliability.⟧ Our first plan compared forecasters by the idle electricity they saved. On our first test day only one of eight forecaster versions reached its reliability target; most were more reliable than asked. A more reliable version keeps more servers on, so its electricity cannot be compared fairly with that of a less reliable one. We therefore compared every version at the same achieved reliability. Once reliability had to be set for every run, its cost became a question in itself, and feedback at the check-in turned it into the question of this report.

- **nr** — Plain-wording pass for submission (Reina, 11 Dec): no internal records, no AI phrasing; same facts — _wording only; not rechecked_
- **vf** — Fixed after the check: origin of the question corrected to D90 (check-in, 20 Nov meeting); was unsupported — _independent check, 11 Dec (fresh verifier, recomputed from results files); fix rechecked by a second fresh verifier (11 Dec)_
- **v** — first test day: 1 of 8 versions reached its target, most more reliable; compare at equal achieved reliability; this led to the question — _project/decisions.md D72; D90_

## b70 · 09-lessons · Limitations, lessons and what we would do better (text)
Tick key `09-lessons-fb0342bc6e`; ticked by: nobody

> ⟦Find the bottleneck before upgrading the model.⟧ We had expected a larger forecaster to cut idle electricity. In our runs the margin, which the reliability target sets, decided the cost: Chronos-2 lowered it only slightly compared with LightGBM (401 against 407 kWh a day at 99% on the steady chatbot). The forecast still matters: the much simpler copy-yesterday forecast needed about a third more idle electricity on the steady chatbot, on the one day where it could be measured, and 8% more on the bursty one at 99%. With either learned forecaster, the reliability target set the cost.

- **nr** — Plain-wording pass for submission (Reina, 11 Dec): no internal records, no AI phrasing; same facts — _wording only; not rechecked_
- **vf** — Fixed after the check: Chronos-2 'lowered it only slightly' (401 vs 407); copy-yesterday third more on one day, 8% more on BurstGPT at 99% — _independent check, 11 Dec (fresh verifier, recomputed from results files); fix rechecked by a second fresh verifier (11 Dec)_
- **v** — margin, not forecaster, set the cost; Chronos-2 no lower than LightGBM; copy-yesterday about a third more — _§6.1 and Table 3; proposal.md (bigger-model hope)_

## b71 · 09-lessons · Limitations, lessons and what we would do better (text)
Tick key `09-lessons-0c6ab072fb`; ticked by: nobody

> ⟦The margin rule must suit the traffic.⟧ A margin that is a share of the forecast works for the steady chatbot, but on the bursty chatbot it cost 5.1–8.5 times as much at 99% as a margin set by the hour of the day (§6). Our explanation, which we did not test, is that bursts do not grow with the forecast, so a margin that does wastes servers in busy hours and still misses bursts in quiet ones. The rule has to be chosen for the shape of the traffic, before looking at results.

- **vf** — Fixed after the check: explanation labelled untested (D107 addendum) — _independent check, 11 Dec (fresh verifier, recomputed from results files); fix rechecked by a second fresh verifier (11 Dec)_
- **v** — share-of-forecast margin on BurstGPT cost 5.1–8.5× at 99%; 'bursts do not grow with the forecast' is our explanation, not tested — _project/decisions.md D106, D107 addendum; §6 Further checks_

## b72 · 09-lessons · Limitations, lessons and what we would do better (text)
Tick key `09-lessons-948f1956ad`; ticked by: nobody

> ⟦The data decide which levels can be measured.⟧ Each level needs enough short minutes to count: 99.9% allows about one a day and 100% none, so a few test days cannot tell these levels apart: for the bursty chatbot, 100% could not be separated from 99.9%, and for the steady chatbot we stop at 99%. Before promising a result at a level, we should have counted how many test days it needs.

- **v** — 99.9% ≈ one short minute a day; 100% not separable from 99.9% (bursty); steady stops at 99% — _0.001 × 1,440 = 1.44; §6_

## b73 · 09-lessons · Limitations, lessons and what we would do better (text)
Tick key `09-lessons-1c6daeca4f`; ticked by: nobody

> ⟦Write the rules before seeing the results.⟧ We decided how to read values between runs, which test days count and which demand-shift policy is the main one before we saw those results. The side test in §6 and the extension in §7 came later, and we report them as tentative.

- **nr** — Plain-wording pass for submission (Reina, 11 Dec): no internal records, no AI phrasing; same facts — _wording only; not rechecked_
- **v** — interpolation, like days and main shift policy written before viewing results; two later analyses labelled — _D72, D96, D113; §6.4 and §7 openings_

## b74 · 09-lessons · Limitations, lessons and what we would do better (text)
Tick key `09-lessons-365bd85304`; ticked by: nobody

> ⟦Check numbers against the results, not against the text.⟧ Checks by a teammate who had not written the part caught real errors before submission: the demand-shift code first charged the wrong hours, and drafts of this report misstated how finely the margin was tuned and how much more copy-yesterday cost. In each case the text looked right, and only reading the results files showed the error.

- **nr** — Plain-wording pass for submission (Reina, 11 Dec): no internal records, no AI phrasing; same facts — _wording only; not rechecked_
- **v** — code charged busiest non-clean hours for P1 — _project/decisions.md D113_
- **v** — drafts misstated the margin-grid step and copy-yesterday — _today's team checks (meetings/report-check-*-2026-12-11.md); D114 note_

## b75 · 09-lessons · Limitations, lessons and what we would do better (heading)
Tick key `09-lessons-56c4b288fd`; ticked by: Steven

> What we learned: about projects


## b76 · 09-lessons · Limitations, lessons and what we would do better (text)
Tick key `09-lessons-cb5f030fa9`; ticked by: Steven

> ⟦Know the market and the data before the method.⟧ The question that worked came from what providers actually sell and from the feedback at the check-in, not from our first plan. Before it was clear, we tested a long list of parameters because we did not know which ones mattered to providers; once it was clear, the question told us what to measure. The data set a second limit: public traffic records are short, so what they can answer has to be checked before an answer is promised.

- **nr** — Rewritten 11 Dec as a team lesson (Reina: lessons are not assigned to single members; the split by person was for the talk). Combines the three talk lessons: the question came from what providers sell and the check-in feedback; too many parameters before the question was clear; short public traces limit what can be answered — _talk lessons (meetings/talk-script-2026-12-03.md:134–138); check-in feedback; not rechecked_

## b77 · 09-lessons · Limitations, lessons and what we would do better (text)
Tick key `09-lessons-af6d77c899`; ticked by: Steven

> ⟦Changing focus late.⟧ Our proposal asked how a provider could waste less electricity on idle servers: with a bigger forecasting model, a smarter forecasting goal, or servers shared between services. Feedback at the course check-in asked for a closer link to the power grid and for fewer parameters, and we changed our main question about a week before the talk. The new question was better, and most of the earlier work (the data pipeline, the simulator and the forecasters) carried over. What did not carry over was the time spent on parameters that the new question did not need.

- **nr** — proposal options (bigger model, smarter goal, shared servers) and check-in feedback moved here from §2, whose 'How the question changed' paragraph was dropped (Reina, 11 Dec) — _proposal.md; meetings/checkin-feedback-2026-11-19.md:7–11_
- **nr** — Plain-wording pass for submission (Reina, 11 Dec): no internal records, no AI phrasing; same facts — _wording only; not rechecked_
- **inf** — changed question after the check-in, about a week before the talk; pipeline, simulator, forecasters carried over — _checkin feedback; the assigned checker checks it_

## b78 · 09-lessons · Limitations, lessons and what we would do better (text)
Tick key `09-lessons-2563742de2`; ticked by: Steven

> ⟦Working with AI assistants.⟧ Each of us worked with an AI assistant for coding, checking and drafting, while we made the choices about method and scope ourselves and wrote each one down with its reason. This made the work faster and easier to trace, and it let us check far more numbers than we could have by hand. It also had costs: the rules we set up for working with the assistants grew until they took time of their own, and AI-written text tended to claim more than the results showed. We learned to treat every AI draft as a proposal to be checked against the results.

- **nr** — Plain-wording pass for submission (Reina, 11 Dec): no internal records, no AI phrasing; same facts — _wording only; not rechecked_
- **inf** — team lessons about AI and process — _AI-drafted; the assigned checker checks it_

## b79 · 09-lessons · Limitations, lessons and what we would do better (text)
Tick key `09-lessons-1201a6905e`; ticked by: Steven

> ⟦Dividing the work.⟧ Each of us owned separate files, and every result was checked by someone other than its author. This avoided conflicting edits and caught most of the errors above. The cost was waiting: some results stayed unchecked until the checker was free.

- **nr** — Plain-wording pass for submission (Reina, 11 Dec): no internal records, no AI phrasing; same facts — _wording only; not rechecked_
- **inf** — split by person, distinct files, non-author checks; cost was waiting — _AGENTS.md; schedule.md; the assigned checker checks it_

## b80 · 09-lessons · Limitations, lessons and what we would do better (heading)
Tick key `09-lessons-14677909b2`; ticked by: nobody

> What we would do better


## b81 · 09-lessons · Limitations, lessons and what we would do better (text)
Tick key `09-lessons-0bf3be0232`; ticked by: nobody

> ⟦If we started again.⟧ We would study the market and the length of the available data in the first week, before building a pipeline, so that the question and the levels we could measure were set early. We would fix fewer parameters and spend the time on more test days. We would start with a lighter process and add rules only when a problem appeared. For the pricing question, we would look for evidence of how AI customers respond to price and time windows before simulating a response.

- **v** — market and data length in week one; fewer parameters; lighter process; price-response evidence first — _§9 rewritten 11 Dec (Reina: 'the written ones are far from enough'); earlier §9 text_

## b82 · 09-lessons · Limitations, lessons and what we would do better (text)
Tick key `09-lessons-fec2b8ef64`; ticked by: nobody

> ⟦If we could continue.⟧ We would (1) test unusual days and more grids, and use longer traces to measure 99.9%; (2) use the actual hourly intensity of each day and compare average with marginal intensity; (3) add cooling, start-up and embodied carbon to the idle electricity; (4) measure how many requests a clean-hour price actually moves, which our extension had to assume; and (5) let the margin itself depend on the grid, keeping fewer spare servers in dirty hours, and measure what that costs in reliability.

- **inf** — five next steps, incl. grid-dependent margin (F2) and actual hourly intensity — _§9 rewritten 11 Dec (Reina: 'the written ones are far from enough'); proposals, not results_

## b83 · 10-contributions · Team contributions (text)
Tick key `10-contributions-0d4615d0d4`; ticked by: Steven

> Reina Feng coordinated the team and its decisions, set the question and study rules with the team, ran the Chronos-2 forecasts for Azure chat on Colab, designed the demand-shift extension and assembled the report.

- **v** — coordinated; set the question and rules with the team — _checkin-feedback; D90, D91, D96_
- **v** — ran the Chronos-2 forecasts for Azure chat on Colab — _D79 (fold 1, Phase A, Reina's Colab); folds 2–4 Reina's commits f7caee4, cedf257, 88a0a02. 'for Azure chat' added at 754c745_
- **me** — designed the demand-shift extension — _Your own statement ('proposed no, designed yes'); D114 note_

## b84 · 10-contributions · Team contributions (text)
Tick key `10-contributions-3204f0dc52`; ticked by: nobody

> David Lee [To write: one sentence, report/contrib-david.md]

- **wait** — David's sentence — _Drafted in report/contrib-david.md; waiting for David's approval_

## b85 · 10-contributions · Team contributions (text)
Tick key `10-contributions-adddfea4fd`; ticked by: Steven

> Steven Zhang built the hourly ERCOT and PJM carbon profiles from EIA-930 with an Electricity Maps cross-check, independently checked the simulation and analysis outputs, ran Chronos-2 on BurstGPT, and checked the report's results and sources.

- **me** — Steven's sentence — _Entered by Steven on the walkthrough page, 11 Dec 21:52 UTC (his approval); same wording as report/contrib-steven.md_
