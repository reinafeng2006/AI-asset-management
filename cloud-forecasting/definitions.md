> **What this file is for:** the agreed meaning and limits of every term the research question depends on, so that the protocol, code and report use them the same way. **New so far:** demand is measured in tokens (output-only in the main analysis, a weighted input + output sum as a sensitivity check), because server load depends on tokens, not request count.

# Definitions and boundaries

Working record of the terms the research question depends on. Agreed with Reina on 6 Nov 2026, one term at a time. **Draft, not yet confirmed by the team.** Each entry gives the definition, the boundary (what is excluded or assumed), and why.

Research question (proposal v0.6): *At the same reliability, which option saves the most idle electricity, do they add up or overlap, and how much electricity could a bigger forecasting model use before it stops paying for itself, now and as AI becomes more efficient?*

## 1. Demand

**Definition.** Demand is the number of **tokens** a service must process in a 5-minute interval, taken from the Azure LLM Inference Trace 2024. It is not the number of requests.

- **Main analysis:** output tokens only. Server capacity is then output tokens per second per server, from one sourced benchmark.
- **Sensitivity check:** weighted tokens, w × input tokens + output tokens. Here w = c_in / c_out, the cost of one input token relative to one output token. In practice w = decode throughput ÷ prefill throughput, measured on the same hardware and model, so w < 1. The value of w must come from a sourced measurement. The check shows whether the coding service's conclusions change, since that service has long inputs.

**Why tokens.** Server load depends on tokens, not request count. LLM requests vary widely in length, and the trace records input and output tokens for every request.

**Why output tokens in the main analysis.** Generating output (decode) takes one model pass per token and dominates GPU time. Reading input (prefill) processes all input tokens in parallel and is cheap per token. Output-only needs one external number; the weighted sum needs a second one (w).

**Boundary (assumptions of a linear token cost).** The weighted sum treats each token as having a fixed cost. It ignores:

1. attention cost growing faster than linearly for very long inputs;
2. long inputs making each output token slower;
3. batching, which lowers the cost per token as load rises;
4. GPU memory (KV cache), which may limit how many requests run at once before time does.

This approximation is acceptable for capacity planning at 5-minute intervals with whole servers, and because the study ranks options rather than estimating absolute energy. Points 1, 2 and 4 bear most on the coding service.
