> **What this file is for:** the prior-work check Reina asked for after the Rajini meeting (has anyone already forecast on the Azure 2024 trace, or studied carbon in LLM serving?) and three candidate new foci for the team to choose from at the next meeting (#40, #41). Finding: nobody we found treats the reliability level as a carbon lever with hourly grid carbon, so that is the proposed core. AI proposals, not decisions.

# Prior work and new focus options (24 Nov 2026)

## 1. Prior work (abstracts read on arXiv, 24 Nov; full papers not read)

| Paper | What it does | Forecasting? | Grid carbon by hour? | Reliability level as a knob? |
| --- | --- | --- | --- | --- |
| DynamoLLM (Stojkovic et al., HPCA 2025; arXiv 2408.00741). The Azure 2024 trace was released with it | Reconfigures an LLM inference cluster (instances, parallelism, GPU frequency) for energy under latency SLOs; reports energy, cost and operational carbon savings | Not stated in abstract | Not stated in abstract | No; meets SLOs |
| SageServe (Jaiswal et al., POMACS Dec 2025; arXiv 2502.14617) | Forecast-aware GPU autoscaling and routing across datacenters, on Microsoft Office 365 traffic (not the public Azure trace) | **Yes** (traffic forecast + ILP) | Not stated | No; meets SLAs |
| EcoServe (Li et al., 2025; arXiv 2502.05043) | Carbon-aware provisioning and scheduling ("4R"), from production traces of a major cloud provider | Not stated | Carbon-aware; grid intensity not named in abstract | No; meets SLOs |
| Beyond Energy / PRISM (Shi, Shen, Ding, Sep 2026; arXiv 2609.35569) | Serving decisions across energy, carbon, water and biodiversity; "where and when" serving runs drives carbon | Not stated | Implied (where/when, regional routing) | Not stated |
| Splitwise (Patel et al., 2023; arXiv 2311.18677). Rajini's pointer | Splits the prompt and generation phases of LLM inference onto different machines | Not stated | No | No |
| GreenLLM (arXiv 2508.16449); AGFT (arXiv 2508.01744) | Use the May 2024 Azure trace for GPU frequency scaling (search snippets only, not read) | – | – | – |

**What this tells us.**
- The Azure 2024 trace is already used for **energy** work (DynamoLLM, GPU frequency scaling). "Forecasting saves energy" alone would not be new.
- Forecast-driven autoscaling exists (SageServe), but on other data and without grid carbon.
- Carbon-aware serving exists (EcoServe, PRISM), but these papers keep reliability fixed.
- **Gap we found:** none of these abstracts treats the **reliability level itself** (90%, 99%, 99.9%, 100%) as a lever for electricity and **hourly grid carbon**. Checked only at abstract level, so we still need to read the full papers before claiming it.
- Splitwise is about splitting phases, not sharing servers between services; it neither supports nor refutes option C.

## 2. Candidate new foci

### F1. The carbon cost of reliability (proposed core)

> "How much electricity and grid carbon does each extra level of reliability cost an AI chatbot service, and how does that cost change with the grid (ERCOT vs PJM) and the hour of day?"

- **What we compare:** one simple forecaster; reliability targets 90%, 95%, 99%, 99.9% and 100% (no short minutes). For each: average and peak MW of servers, kWh, and kg CO2 (hourly MW × hourly average carbon intensity).
- **Why it is valuable:** it is exactly Rajini's framing (SLO percentiles; "how many MW less for 99%"); it answers the professor (grid + sustainability); it is simple (one forecaster, two metrics); and the gap above suggests it is new.
- **Effort:** low. Re-simulate from the **saved forecasts** at new targets with hourly output (our re-simulation already did 0.5%–5%); add the grid data. No new forecaster runs. Needs the fair split (#42) first.

### F2. Carbon-aware reliability (the one extension, if time allows)

> "Can a service keep the same overall reliability but save more carbon by keeping fewer spare servers when the grid is dirty and more when it is clean?"

- **What we compare:** a fixed safety margin vs a margin that follows the grid's hourly carbon intensity, at the same daily reliability.
- **Why:** turns "demand vs carbon intensity" (Rajini) into an action; directly about the grid; likely the most interesting result for a talk.
- **Effort:** medium. A new margin rule and a recorded approval; still no new forecasts. Our protocol already lists a time-aware margin as a Block 3 idea.

### F3. Does a bigger forecaster pay back its own carbon?

> "Does a large forecaster (Chronos-2) save more grid carbon than it emits itself, compared with a simple one, on clean and dirty grids?"

- **What we compare:** simple forecaster vs Chronos-2 at the same reliability; carbon saved vs the forecaster's own carbon.
- **Why:** keeps our option A and the "AI's own footprint" story; but Rajini advised starting with one simple model, and it adds a third metric.
- **Effort:** low (forecasts exist), but it splits attention.

## 3. Recommendation

**F1 as the main question, F2 as the single extension if F1 is done by about 1 Dec, F3 as one slide or appendix at most.** Drop option C (sharing servers) and the 2 × 2 × 2 table (#39). Before any of these: fix or justify the test split (#42) and decide the C3 pause (#36), before anyone views Phase B energy.

## 4. Still to check before committing

- Read the full DynamoLLM, SageServe and EcoServe papers for anything close to F1/F2 (the gap is from abstracts only).
- Electricity Maps historical access for May 2024 vs EIA-930 (EIA-930 is confirmed complete for ERCOT and PJM).
