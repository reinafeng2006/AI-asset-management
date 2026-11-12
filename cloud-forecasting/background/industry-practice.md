> **What this file is for:** a record of how large companies forecast and autoscale serving capacity, gathered on 6 Nov 2026 to check whether we can borrow their structure. **New finding:** Microsoft's SageServe uses almost exactly our pipeline (token-load forecast + buffer ÷ per-server capacity = servers), and it suggests four changes (lead time, a reactive baseline, a percentage margin, input vs output tokens). None of the four has been decided yet.

# Industry practice in capacity forecasting and autoscaling

Desk search on 6 Nov 2026 by Claude, for Reina. **Access level matters:** only SageServe and the Azure dataset page were read in full or near full. Everything else was seen through abstracts, official blogs, slides or third-party summaries, so it is **orientation only** and must not be cited as fact until the original is read.

## Summary

No company has published a study of forecasting to cut idle-server *energy* that we could copy whole. SageServe (Microsoft) matches our structure step for step but measures GPU-hours, not energy, so energy is the gap we fill. The others supply precedents for parts of our design: Google for a percentile margin without AI, AWS for a forecast baseline plus reactive top-up, Alibaba for periodicity-based forecasting, and Chiron for reactive scaling with no forecast.

## Sources

| Source | Read | How it works | What it means for us |
| --- | --- | --- | --- |
| **SageServe** — Microsoft, Office 365 LLM serving; arXiv 2502.14617, ACM POMACS Dec 2025 | Full text, first ~100k of ~129k characters (Appendix B not read) | Hourly **ARIMA** forecast of **input tokens per second (TPS)** per region and model. Takes the maximum TPS forecast for the next hour and adds a buffer **β = 10% of the past hour's load**. Converts to instances using profiled per-instance TPS, then solves an ILP. Baseline: reactive scaling at >70% / <30% memory use, 15 s cooldown. Metric: **GPU-hours** (instance-hours) plus P95 latency and SLA violations. Result: 20–24% fewer instance-hours than reactive scaling (Llama-2, peak day). Lead times: about **10 min** to redeploy when weights are local, about 2 h when remote; VMs re-provisioned about every **15 min**. Hardware: 8×A100, with H100 profiled. No energy or idle power | Same pipeline as ours. Confirms tokens, not requests, as the demand unit. Its lead time is longer than our 5 min. Its real baseline is reactive. Its margin is a percentage of recent load. No forecast-accuracy figure is given; ARIMA is called "accurate enough" for diurnal load. Code and traces at [github.com/shashwatj07/SageServe](https://github.com/shashwatj07/SageServe) (MIT); the trace format is not documented in the README |
| **Google Autopilot** — EuroSys 2020, DOI 10.1145/3342195.3387524 | Abstract and authors' slides | Exponentially decaying moving window (48 h half-life), a high percentile (e.g. 95th) plus a safety margin; runs many variants and picks the best. Slack fell from 46% (manual) to 23% | Precedent for a **percentile margin without AI**, i.e. our no-AI control. But it scales per-task CPU and memory (vertical), not server count |
| **AWS EC2 Predictive Scaling** | Official AWS blog posts (2018–2021) | Ensemble ML forecasts 48 h ahead, hourly, refreshed daily. Launches baseline capacity ahead of time; reactive scaling handles deviations. AWS says it is not designed for non-cyclic spikes | Industry structure is **forecast baseline + reactive top-up**; we model only the first half |
| **Alibaba AHPA** — AAAI 2023 | Alibaba blog and third-party summaries only | Detects periods (RobustPeriod), decomposes trend (RobustSTL), then forecasts. Sources disagree on the exact pipeline | Same family as exponential smoothing in our ladder. Not citable until the paper is read |
| **Chiron** — Patke et al., arXiv 2501.08090, 2025 | Third-party summaries only | Hierarchical and reactive: queue-based global scaling, backpressure-based batch size. No forecast | Represents the no-forecast approach |
| **Azure LLM Inference Dataset 2024** (our data) | Official dataset page, in full | Fields: TIMESTAMP, ContextTokens, GeneratedTokens. Separate code and conversation traces, one week each, collected 10–19 May 2024. CC-BY; cite DynamoLLM | Confirms both token counts are available per request |

## Open choices raised (not decided)

These go to the relevant definition in [definitions.md](../definitions.md) when we reach it.

1. **Lead time** (term 3): we assume 5 min; SageServe reports about 10 min to redeploy and about 15 min re-provisioning. A longer lead time makes forecasting matter more and could change which option wins.
2. **Reactive baseline** (term 9): the real industry baseline is reactive scaling on utilization thresholds, not "same as last week". Adding it is more realistic but adds runs.
3. **Percentage margin** (term 5): SageServe's buffer is a percentage of recent load. This moves with demand without AI and could be a second no-AI control.
4. **Input vs output tokens** (term 1, decided as B3 = output-only main): SageServe forecasts **input** TPS, which suggests input is the bottleneck for prompt-heavy enterprise traffic. Revisit B3?
