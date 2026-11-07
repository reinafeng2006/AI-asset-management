# Data — what we have and how to get it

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
