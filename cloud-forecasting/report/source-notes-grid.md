> **What this file is for:** notes on the three grid-side papers added to Related work on 11 Dec 2026 (Lin & Chien 2023, Lin et al. 2024, Sukprasert et al. 2024): which parts were read word for word, and which sentence in the report rests on which passage. Read by AI fetch agents in Reina's session from the arXiv HTML; a human (the §3 checker) still has to confirm the report's sentences against these passages.

# Source notes: grid-side related work (11 Dec 2026)

## lin2023planshare — Lin & Chien, "Adapting Datacenter Capacity for Greener Datacenters and Grid", e-Energy '23, DOI 10.1145/3575813.3595197

- Read: https://arxiv.org/html/2301.03148v2. Verbatim: abstract, §1–§4, §5.1–§5.3 (part). Only a model summary of §5.4–§8 and the appendices; nothing in the report rests on those parts.
- Report sentence rests on:
  - Abstract: datacenter adaptation "can harm power grid dynamics, increasing carbon emissions, power prices, or reduce grid reliability"; PlanShare (a day-ahead capacity plan shared with the grid) "reduces DC emissions by 11.6%–12.6%", while local coordination gives "3.2%–5.4% reduction".
  - §3: local online control on average carbon intensity makes all datacenters shift together, "causing the entire grid's ACI to increase by a total equivalent to 8% of datacenter daily carbon emissions."
  - §5.1: average carbon intensity used; marginal intensity not considered, "as it is not widely available".

## lin2024exploding — Lin, Wijayawardana, Rao, Nguyen, Gnibga & Chien, "Exploding AI Power Use: an Opportunity to Rethink Grid Planning and Management", e-Energy '24, DOI 10.1145/3632775.3661959

- Read: https://arxiv.org/html/2311.11645v2. Verbatim: abstract and §1–§6. Appendices only as a model summary; nothing in the report rests on them.
- Report sentence rests on:
  - §3: EirGrid's adequacy target is "≤ 8 hours per year (99.9% reliability)"; §3.2: "Relaxing new DC QoS to 80% reliable enables EirGrid to accommodate 25% greater datacenter capacity."
  - Abstract: calls for "reliability models that incorporate load flexibility, and adaptive load abstractions."
  - No carbon-intensity metric is used in this paper.

## sukprasert2024 — Sukprasert, Souza, Bashir, Irwin & Shenoy, "On the Limitations of Carbon-Aware Temporal and Spatial Workload Shifting in the Cloud", EuroSys '24, DOI 10.1145/3627703.3650079

- Read: https://arxiv.org/html/2306.06502v2. Verbatim: about the first third (abstract, §1, §2, start of §3). §3.2 onward only as a model summary; nothing in the report rests on it.
- Report sentence rests on:
  - §1: "Carbon reductions from spatial shifting are substantially higher than those from temporal shifting"; simple policies capture most of the benefit; hourly data for 123 regions.
  - §2.1: "we focus our analysis on average carbon emissions rather than marginal carbon emissions."
