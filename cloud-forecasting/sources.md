> **What this file is for:** one short list of every outside source the study uses, what we take from it, and where the exact detail lives, so anyone can answer "where does this come from?" without searching the repo. Copied from the files named in the last column (19 Nov 2026); BurstGPT's provider and models and the Azure service labels were added from their release pages, checked 19 Nov.

# Sources

## Demand data

| Source | What we use | Detail in |
| --- | --- | --- |
| Azure LLM inference trace 2024 ([AzurePublicDataset](https://github.com/Azure/AzurePublicDataset), release `dataset-llm-2024`, CC-BY 4.0) | Two LLM services on Microsoft Azure, labelled only "Conversation" and "Code" (Microsoft does not name the products): one week each, 44.1 million requests; the main test data | `data/README.md`, `data/sources.lock.json` |
| BurstGPT ([HPMLL/BurstGPT](https://github.com/HPMLL/BurstGPT), release v2.0, CC-BY 4.0) | ChatGPT (GPT-3.5) and GPT-4 traffic served on Microsoft Azure (release README); we use files 1+2, 121 days (5.29 M requests), and the release has 110 more days in file 3. The planned second test case (D88) | `data/sources.lock.json` |
| Alibaba ServeGen ([alibaba/ServeGen](https://github.com/alibaba/ServeGen); arXiv 2505.09999) | Alibaba Cloud Model Studio (Bailian): the only non-Microsoft trace, surveyed as a possible extension | `background/other-traces.md` |

## Outside numbers

| Number | Source | Detail in |
| --- | --- | --- |
| Idle power 1.86 kW per 8×H100 server | Latif et al. 2024, arXiv 2412.08602, Table 1 (measured at the rack) | `params.yaml` `idle_kw` |
| Idle power range up to 2.7 kW | Oviedo et al. 2026 (Microsoft), arXiv 2509.20241 (an assumption, not a measurement) | `params.yaml` `idle_kw` |
| Capacity 9,000 tokens/s per server, token weight 0.47 | NVIDIA TensorRT-LLM v0.19 benchmarks (Llama 3.1 70B, 8×H100), with a response-time factor from ML.ENERGY leaderboard data | `params.yaml` `capacity_tps_weighted`, `w`, `latency_factor` |
| Start-up time 10 min (range 5–15) | SageServe (Jaiswal et al., POMACS 2025); Runpod cold-start blog | `params.yaml` `lead_min_main` |
| PUE range 1.05–1.40 (not in the main figure) | Oviedo et al. 2026 | `params.yaml` `pue` |
| Training spread over 28 days | Zanotti, arXiv 2505.00356 (retraining frequency; retail demand, an anchor not a proof) | `project/decisions.md` D87 |

## Models and tools

| Source | What we use | Detail in |
| --- | --- | --- |
| Chronos-2 (Amazon; Ansari et al., arXiv 2510.15821) | The large pre-trained forecaster for option A, used zero-shot, pinned to one Hugging Face revision | `models.md` |
| LightGBM, PyTorch | The machine-learning forecasters (LightGBM, small neural net) | `models.md`, `requirements.txt` |
| NVIDIA NVML, CodeCarbon | GPU energy measured; CPU and memory energy estimated | `notes/energy-accounting.md` |

## Background papers (proposal references)

Elsworth et al., arXiv 2508.15734 · Stojkovic et al., DynamoLLM, HPCA 2025 · Epoch AI data insight, 2024 · Chung et al., ML.ENERGY, NeurIPS 2025 · Wang et al., arXiv 2401.17644. Full list: `proposal.md`, References.
