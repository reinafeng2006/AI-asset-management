> **What this file is for:** the front page of the repository for readers outside the team: what we studied, what we found, how the study was run and where to look. **New (15 Dec 2026):** rewritten for outside readers after the final report was submitted and graded; the team's working map moved to [cloud-forecasting/README.md](cloud-forecasting/README.md) and the process records are described under "How we worked".

# The Carbon Cost of Reliability

**How much idle electricity and carbon AI services spend to be ready for demand.**

Reina Feng, David Lee and Steven Zhang (team THE CHILI) · CMSC 29520 Sustainability and Computing, University of Chicago, Autumn 2026 · Final report graded 200/200.

📄 **[Read the final report (PDF, 11 pages)](cloud-forecasting/report/main.pdf)** · [LaTeX source](cloud-forecasting/report/) · [Proposal](cloud-forecasting/submission/THE-CHILI-proposal.pdf)

## The question

Behind every instant chatbot reply stand GPU servers that were switched on before the requests arrived. The spare ones sit idle, drawing power, waiting for a burst that may never come. How many spare servers a provider keeps depends on how reliable it promises to be, yet the studies of AI energy and carbon we found treat that promise as fixed.

We ask: **what does each extra step of reliability cost in idle electricity and in carbon from the power grid?** Reliability here is the share of minutes in a day in which enough servers are switched on to serve all demand.

## What we found

<img src="cloud-forecasting/report/figures/fig_steps.png" alt="Idle electricity per point of reliability: steady chatbot 13 kWh per point from 90 to 95%, 31 from 95 to 99; bursty chatbot 217, 521 and 3,213 kWh per point for the steps up to 99.9%" width="520">

*Idle electricity per percentage point of reliability, for each step up (LightGBM forecaster). Each dot is one test day.*

- **Going from 90% to 99% reliability almost doubles idle electricity**, from 215 to 407 kWh a day for about 55–60 servers, and adds 60–66 kg of CO₂ a day.
- **The last points cost the most.** Each point above 95% costs two to three times as much electricity and carbon as a point below it; for the bursty service the cost rises faster still beyond 99%.
- **A larger forecaster does not change this.** The pre-trained Chronos-2 model stayed within about 7% of a LightGBM tree model at every level.
- **Where matters more than when.** The same idle electricity emits about 10% more CO₂ on the PJM grid than on ERCOT, while the extra carbon is not concentrated in either grid's dirtiest hours.
- **A tentative remedy.** If some demand moves from busy, high-carbon hours to cleaner ones, each 1% of the day's demand moved saves roughly 1% of idle carbon. We discuss how providers, who already give discounts for waiting, could offer such a price signal.

**Limits.** The results rest on two to four test days per service, one month of grid data and a simulated provider. They show the shape and rough size of the cost, not a measurement of a real service.

## How the study works

1. **Demand.** Real per-minute traffic from two chatbot services: a steady one ([Azure LLM inference trace 2024](https://github.com/Azure/AzurePublicDataset), chat) and a bursty one ([BurstGPT](https://github.com/HPMLL/BurstGPT)).
2. **Forecast.** Each interval, a forecaster predicts the next demand: LightGBM, the pre-trained Chronos-2 model, and copy-yesterday as a reference.
3. **Provision.** A simulated provider switches on enough servers for the forecast plus a safety margin. Only the margin changes between reliability levels (90, 95, 99, 99.9 and 100%), so any change in idle electricity is the cost of reliability itself. Each margin is tuned on one day and tested on a separate day.
4. **Electricity and carbon.** Spare server-hours × 1.86 kW per idle server give idle electricity; each hour's electricity × that hour's grid carbon intensity (EIA-930, ERCOT and PJM, May 2024, cross-checked against Electricity Maps) gives carbon.
5. **Extension.** Re-run the simulation with part of the demand moved into cleaner hours, to see how much idle carbon a price signal could save.

The full method, the robustness check and the reasons behind each choice are in §3–§4 of the report.

## Repository map

| Where | What is there |
| --- | --- |
| [cloud-forecasting/report/](cloud-forecasting/report/README.md) | The final report: PDF, LaTeX sections, figures and the scripts that draw them |
| [cloud-forecasting/src/](cloud-forecasting/src/) | Python code: the simulator, the forecasters (`models/`), the margin search, the hourly carbon and demand-shift analyses, and 261 tests |
| [cloud-forecasting/data/](cloud-forecasting/data/README.md) | Processed demand series, hourly grid-carbon profiles, provenance and checksums, scripts to fetch and rebuild |
| [cloud-forecasting/results/](cloud-forecasting/results/README.md) | Every run's output: reliability reached, idle electricity, carbon, forecaster energy |
| [cloud-forecasting/protocol.md](cloud-forecasting/protocol.md), [models.md](cloud-forecasting/models.md) | The research protocol and every forecasting model, written before the main runs |
| [cloud-forecasting/README.md](cloud-forecasting/README.md) | The detailed file map of the study |
| [project/](project/board.md), [docs/](docs/), [templates/](templates/), [archive/](archive/README.md) | Process records (see below) |

## Reproduce

Python 3.12 or 3.13. From `cloud-forecasting/`:

```bash
pip install -r requirements.txt
```

```bash
python -m pytest -q src/tests
```

```bash
python -m src.runner --series chat --fold 1 --lead 10 --repeats 1 --approval D51
```

The processed demand series are in the repository, so the tests and runs need no download; [data/README.md](cloud-forecasting/data/README.md) explains how to fetch the raw traces and rebuild them. Chronos-2 runs need a GPU (we used Google Colab). Each figure script names its command in its first lines, e.g. `python report/figures/fig2_bursty.py report/figures/fig2_bursty.pdf left`. To build the report: `cd report && pdflatex main && bibtex main && pdflatex main && pdflatex main`.

## Team

- **Reina Feng** coordinated the team and its decisions, set the question and study rules with the team, ran the Chronos-2 forecasts for Azure chat, designed the demand-shift extension and assembled the report.
- **David Lee** built the frozen data, demand preparation and simulator, designed the margin search, ran the LightGBM, neural-network and BurstGPT runs, and checked the report.
- **Steven Zhang** built the hourly ERCOT and PJM carbon profiles from EIA-930 with an Electricity Maps cross-check, independently checked the simulation and analysis outputs, ran Chronos-2 on BurstGPT, and checked the report's results and sources.

## How we worked

We ran the project with AI assistants under a written six-stage research workflow ([AGENTS.md](AGENTS.md), [research-workflow.yaml](research-workflow.yaml), [docs/](docs/)): people chose the question, method and conclusions; AI proposed and drafted; and every output was checked by someone other than its author. The records of that process stay in the repository:

- [project/board.md](project/board.md): where the project stood at each point, and every consequential AI proposal with the person who confirmed or reversed it.
- [project/decisions.md](project/decisions.md): every team decision by ID (the IDs in code comments and protocol notes point here).
- [project/automation/](project/automation/README.md): the "relay" in which AI agents fixed and independently verified issues, with measured token use.
- [archive/](archive/README.md): finished or superseded material, including the project's first topic (bread supply chains), which we dropped for this question in early November.

What we learned from running the study this way is in §9 of the report.
