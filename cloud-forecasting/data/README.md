> **What this file is for:** Azure demand inputs and the Block 1 frozen-source inventory; David's reproducible processing adds input/output/weighted selection, the shared pool and fixed folds, while preserving Steven's source summaries. **New (12 Nov, relay leg 6, R37):** `processed/` is rebuilt with weighted demand, 0.47 × input + output (decided, D52). **Earlier (12 Nov, review R22):** the pinned requirements install and import on Linux Python 3.13 (Colab's version); the Colab T4 check itself is still to be run with `colab_env_check.py`.

# Data — what we have and how to get it

**Final state (15 Dec 2026).** The study used three inputs, all in this folder: Azure chat demand ([processed/](processed/), weighted 0.47 × input + output tokens), BurstGPT conversation demand ([burstgpt/](burstgpt/), adopted later as the bursty test case despite the early note below), and hourly ERCOT and PJM carbon intensity for May 2024 ([carbon/](carbon/README.md), from EIA-930, with an Electricity Maps cross-check whose raw files are not redistributed). The sections below are the record from November and are kept as written.

Updated 6 Nov 2026 by Steven. **Ready to use: the per-minute and per-5-minute demand series below**, so nobody needs to download the 1.8 GB raw files to start.

## Status

| Dataset | Status | Where |
| --- | --- | --- |
| Azure LLM inference trace 2024, **chat** (conversation) | ✅ Downloaded, checked, summarized | Summaries in [summaries/](summaries/); raw file via link below |
| Azure LLM inference trace 2024, **coding** | ✅ Downloaded, checked, summarized | Same |
| BurstGPT | ⚠️ Inspected, **not recommended for training** (see [checklist item 6](../data-review-checklist.md)) | Link below |

## Ready-to-use summaries (in git)

Each file has one row per interval: `interval_start_utc, requests, input_tokens, output_tokens`. Times are UTC. No interval is empty.

| File | Service | Covers | Rows | Requests per 5 min (min / mean / max) |
| --- | --- | --- | --- | --- |
| [summaries/conv_5min.csv](summaries/conv_5min.csv) | Chat | 12–18 May 2024 | 2,016 | 5,650 / 13,543 / 24,255 |
| [summaries/conv_1min.csv](summaries/conv_1min.csv) | Chat | 12–18 May 2024 | 10,080 | |
| [summaries/code_5min.csv](summaries/code_5min.csv) | Coding | 10–16 May 2024 | 2,016 | 543 / 8,335 / 27,033 |
| [summaries/code_1min.csv](summaries/code_1min.csv) | Coding | 10–16 May 2024 | 10,080 | |

The two services overlap on **12–16 May** only, so a shared pool (option 3) can be tested on those 5 days. The 1-minute files are there because the 1% overload target is statistically thin at 5-minute steps (review note 2).

Totals match the raw files: **27,303,999** chat and **16,803,695** coding requests.

## Raw files (not in git: too big for GitHub)

| File | Size | Download | sha256 |
| --- | --- | --- | --- |
| AzureLLMInferenceTrace_conv_1week.csv | 1.1 GB | [link](https://github.com/Azure/AzurePublicDataset/releases/download/dataset-llm-2024/AzureLLMInferenceTrace_conv_1week.csv) | `a0cc9b969a9bbf0fd811802cbf4323edd3a209ace791e3799ad4f9207f213941` |
| AzureLLMInferenceTrace_code_1week.csv | 0.7 GB | [link](https://github.com/Azure/AzurePublicDataset/releases/download/dataset-llm-2024/AzureLLMInferenceTrace_code_1week.csv) | `71de5c55cbc35f8f1ed0b6b7806b4cd1e9764b0058469725a6aac98023a1448f` |

Fields: `TIMESTAMP` (UTC), `ContextTokens` (input), `GeneratedTokens` (output). Licence CC-BY 4.0. Dataset page: [Azure/AzurePublicDataset](https://github.com/Azure/AzurePublicDataset/blob/master/AzureLLMInferenceDataset2024.md).

BurstGPT (only if needed): [HPMLL/BurstGPT](https://github.com/HPMLL/BurstGPT), CC-BY 4.0.

## Rebuild everything yourself

```bash
bash cloud-forecasting/data/fetch_data.sh        # downloads the raw files to data/raw/ and checks sha256
python cloud-forecasting/data/make_summaries.py  # rebuilds summaries/ (needs pandas)
```

If the sha256 check passes, you have exactly the files we analysed. `raw/` is ignored by git.

## David's Block 1 reproducible handoff (9 Nov 2026, America/Chicago)

The historical summary above is Steven's record. The current machine-readable
source inventory is [sources.lock.json](sources.lock.json), with one path, source
URL, byte count and SHA256 per raw file. [SHA256SUMS](SHA256SUMS) is the equivalent
checksum list. Download/check receipts and upstream release/tree metadata are
under [provenance/](provenance/). Large raw files are intentionally not committed;
the exact bytes can be fetched again without a moving branch reference.

| Source | Frozen selection | Storage and provenance |
| --- | --- | --- |
| Azure LLM 2024 | Both weekly conversation/coding CSVs | `raw/AzureLLMInferenceTrace_*.csv`; existing SHA256 values above and release metadata |
| BurstGPT v2.0 | All six release CSVs, including the three `without_fails` alternatives | Paths/asset IDs and release SHA256 digests in the lock; tag commit `7eb2c4f8350f8a6985272386f5c14af1f678b299` |
| Alibaba ServeGen | All 162 `data/language/m-large/*-trace.csv` files | Commit `d70c8b2d5bc45f4b60a146fbc43dc5523f871c8b`; pinned Git blob checks plus local SHA256 |

BurstGPT alternatives are archived separately, **not concatenated**: filtered and
unfiltered files overlap. The v2.0 release page is authoritative for the selection;
its README retains an older v1.2 link. BurstGPT timestamps are relative seconds,
not UTC calendar dates. No BurstGPT demand conversion or model run was done.
ServeGen contains ten-minute fitted request rates, not observed one-minute token
totals. Token conversion is Reina's later extension and remains pending. The
repository's earlier warning about unresolved ServeGen data-license scope remains.

From the repository root:

```bash
python cloud-forecasting/data/freeze_data.py --fetch --report
python cloud-forecasting/data/freeze_data.py
python cloud-forecasting/data/prepare_demand.py
python -m unittest discover -s cloud-forecasting/src/tests -v
```

The freeze command verifies existing files rather than downloading them again,
stops on the first error and never substitutes changed source bytes. The
`--record-initial-hashes` flag is for initial maintainer bootstrap against pinned
Git blobs, not routine fetching. See the receipt for the actual checked files.
The original Azure-only `fetch_data.sh` is preserved.

### Prepared demand and calendar

`processed/` contains exactly the five interface columns
`interval_start_utc,requests,input_tokens,output_tokens,demand_tokens` in each demand
CSV. The committed `demand_tokens` is weighted demand, 0.47 × input + output tokens
(decided, D52; rebuilt in relay leg 6, R37); UTC timestamps end in `Z`.
`chat` and `coding` each contain 10,080 one-minute / 2,016 five-minute rows. `pool`
contains 7,200 / 1,440 rows over 12–16 May only. Every count and token column is
summed when pooling, and every five-minute row equals its five one-minute rows.
`folds.csv` has chat test days 15–18 May, coding 13–16 May and pool 15–16 May;
training starts at the series start, expands by one day, and excludes tune/test.

`processed/manifest.json` records the selected token measure, normalized-LF source
hashes, output SHA256 values, row counts and totals. Sources are the four unchanged
summaries at repository commit `edeefe6923011b60ba1af3ac9b9e8fb33fac9427`.
The processor checks all input timestamps, nonnegative integer counts, full UTC
coverage and agreement with Steven's five-minute files before writing outputs.
Missing rows fail validation; an explicitly observed zero row stays zero.
Raw downloads have been checked separately; this processor reuses the archived
summaries, rather than claiming to have re-aggregated all raw requests.

The committed files come from the last command below (measure and w read from
`params.yaml`). To prepare the input-only and output-only checks in separate
directories (avoid invalidating existing forecasts):

```bash
python cloud-forecasting/data/prepare_demand.py --demand-measure output --output cloud-forecasting/data/processed-output
python cloud-forecasting/data/prepare_demand.py --demand-measure input --output cloud-forecasting/data/processed-input
python cloud-forecasting/data/prepare_demand.py --params cloud-forecasting/params.yaml
```

w = 0.47 comes from `params.yaml` (an estimate with its range there); pass
`--weight` only for a labelled sensitivity check.
Weighted rounding is explicit: decimal half-even per service-minute, then sum
minutes/services. This preserves conservation but can differ from rounding the
pooled or five-minute token sum once; Reina must confirm this convention before
weighted research runs. A1 is decided (D52, weighted), so the committed files use
weighted demand; the rounding convention itself has no separate recorded decision.

Dependency pins are in `../requirements.txt`. `requirements-resolution.json`
records a successful Windows Python 3.12 dependency resolution, including package
artifact hashes; it is not a complete installed Colab/GPU environment lock.

### Linux / Python 3.13 environment check (review R22, 12 Nov 2026, David's AI)

Colab ran Python 3.13 in Steven's 10 Nov check, not the 3.12 used above. In a clean
Linux x86_64 Python 3.13.18 virtual environment (no GPU), `pip install -r
requirements.txt` from PyPI installed all 104 packages, including torch 2.8.0 built
for CUDA 12.8 and its `nvidia-*-cu12` wheels. Every pinned package imports at its
pinned version, `chronos.Chronos2Pipeline` imports, and all tests in `src/tests/`
pass in it. The installed set is in `requirements-freeze-linux-py313.txt` (a record,
not a second pin file). Notes: the pinned set has no scikit-learn, so `ml.py` uses
LightGBM's native API; `requirements.txt` still says "Python 3.12" in its header.

**Still open:** the same install on a Colab T4 runtime with a working GPU, NVML and
CodeCarbon. A person runs `colab_env_check.py` there (instructions in the file; it
fits no model) and pastes its output below before Phase A.

**Colab environment check:** run by Reina on 12 Nov 2026, 22:40 UTC, Colab T4 runtime, `h1-review` at `3a9964c` (R22). **Result: all checks passed** after one fix:
- Python 3.13.16; numpy 2.2.6, pandas 2.2.3, statsforecast 2.0.3, lightgbm 4.6.0, torch 2.8.0+cu128, chronos 2.3.2, codecarbon 3.0.7, PyYAML 6.0.3, transformers 4.57.1, accelerate 1.11.0, all matching the pins; CUDA available (build 12.8), Tesla T4, CUDA matmul ok, NVML power reading 26 W.
- CodeCarbon: no RAPL on Colab, so CPU energy falls back to a TDP-based constant estimate (as R13 expects); 10 s reading: CPU 0.000118 kWh, RAM 2.78e-05 kWh, Intel Xeon @ 2.00 GHz, 2 threads.
- **Fix needed on Colab:** the first check failed to import chronos ("Could not import module 'PreTrainedModel'"). Colab's preinstalled torchvision 0.29.1 needs torch >= 2.14, which breaks transformers' import under our torch 2.8.0. `pip uninstall -y torchvision torchaudio`, then a session restart, fixed it. Every Colab setup must run this after installing `requirements.txt` (R74). pip also warned about gradio, diffusers, google-genai and firebase-admin wanting newer huggingface-hub/httpx; these are Colab's own packages, unused here.
