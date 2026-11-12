> **What this file is for:** a survey of public LLM-serving demand traces from companies other than Microsoft, done on 6 Nov 2026 so that we can test whether the best option changes with demand structure. **New finding:** Alibaba's ServeGen release (Alibaba Cloud Model Studio) has 14 days of 10-minute request rates and is the only usable candidate checked so far. Its demand is much less regular from day to day and more volatile than Azure's. Mooncake (Kimi) covers only about one hour, so it cannot be used to train forecasters.

# Non-Microsoft demand traces

Survey by Claude on 6 Nov 2026, approved by Reina (option A: "两件都做"). Descriptive checks only; no models were run. **Not independently verified.**

## Summary

| Trace | Company | What we found | Usable for us? |
| --- | --- | --- | --- |
| **ServeGen** ([github.com/alibaba/ServeGen](https://github.com/alibaba/ServeGen); arXiv 2505.09999) | Alibaba Cloud Model Studio (Bailian) | `data/language/m-large/`: 162 per-client files `chunk-i-trace.csv`, each **2,016 rows at 600 s steps = 14 days**. Columns (from `servegen/clientpool.py`): `timestamp, rate, cv, pattern, arg1, arg2`, i.e. a request rate per 10 min per client plus a fitted arrival distribution. Token-length distributions sit in `chunk-i-dataset.json`, not as per-interval totals. Also has `m-mid` (109 clients), `m-small` (43), `deepseek-r1`, `mm-image`, a hashed conversation file, and offline (batch) traces. Repo licence Apache-2.0; whether it covers the data is not stated | **Yes, best candidate.** Limits: request rates, not tokens (token demand = rate × the token distribution, an approximation); 10-min resolution; released clients may be a sample, so absolute scale may not be Alibaba's real total |
| **FineServe** ([github.com/hihiztc1/FineServe](https://github.com/hihiztc1/FineServe); arXiv 2607.19349) | An unnamed "global commercial marketplace" (a co-author is from PPIO Cloud) | 1.48 B requests over four months, 55–57 models. The replay CSVs are **Git LFS files of about 727 MB each** (e.g. `Dense_lt10B.csv`), with fields timestamp (ms), input_length, output_length, plus optional latency, architecture and scale. Parametric files cover one day at 5-min steps. "Released solely for research purposes"; no licence stated | **Maybe.** The provider is not named and the replay span is not checked (the LFS files were not downloaded) |
| **Mooncake** ([github.com/kvcache-ai/Mooncake](https://github.com/kvcache-ai/Mooncake), `FAST25-release/traces/`) | Moonshot AI (Kimi) | Downloaded. Conversation trace: 12,031 requests over **58.9 min**, median 6,909 input / 350 output tokens. Tool/agent: 23,608 requests over 58.9 min, median 6,346 / 30. Synthetic: 3,993 requests over 17 min | **No.** One hour has no daily cycle, so forecasters cannot be trained or tested |
| **Chutes** (arXiv 2608.13573, "A Year in LLM Serving") | Chutes | One year, 6.12 B requests, 9,174 models. Reportedly a 91 GB Parquet file (one blog-style source). PDF text not readable here | **Unchecked.** Promising but large; check the release before considering it |
| SageServe traces | Microsoft Office 365 | Not opened | Microsoft, so no help for "another company" |

## First look: ServeGen m-large versus Azure

Sum of the 162 m-large client rates, compared with the Azure traces resampled to 10 minutes. Computed by Claude; numbers are descriptive.

| | Alibaba m-large (14 days) | Azure chat (7 days) | Azure coding (7 days) |
| --- | --- | --- | --- |
| Mean requests per 10 min | ~117,500 | ~27,100 | ~16,700 |
| Peak ÷ mean | 2.98 | 1.77 | 3.16 |
| Variance explained by the time-of-day profile | **0.08** | 0.29 | 0.61 |
| Std of 10-min changes ÷ mean | **0.19** | 0.05 | 0.09 |

**Reading (tentative).** Alibaba's aggregate shows a much weaker repeating daily pattern and much larger short-term swings than either Azure service. This is the contrast the study needs. The Azure time-of-day figures use only 7 days against Alibaba's 14, which inflates Azure's share somewhat. ServeGen rates are per released client, so some volatility may come from a few large clients. Both points need checking before any claim.

## Next checks (not yet approved)

1. Independent re-check of the ServeGen column meaning, time span and licence for the data files.
2. Decide how to turn ServeGen request rates into token demand (A1), e.g. rate × mean tokens from `chunk-i-dataset.json`.
3. Whether to use `m-large` only or add `m-mid`, `m-small` and `deepseek-r1` as more demand structures.
4. FineServe: download one replay file and check its span, only if a second non-Microsoft trace is wanted.
