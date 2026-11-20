> **What this file is for:** Reina's prep list for meeting Rajini Wijayawardana (LSSG, datacenter–grid research) on Fri 20 Nov, the consultant the professor suggested after the check-in. She heard the talk and already has feedback, so the meeting is mainly to listen; this list makes sure we can answer her and leave with clear next steps.

# Prep: meeting with Rajini (Fri 20 Nov)

## Bring
- Laptop with the check-in deck (appendix pages 12–13 for models per comparison and sources).
- `meetings/checkin-feedback-2026-11-19.md` (professor's feedback, Q1 vs Q3) and `notes/grid-data-check.md` (what grid data exists).
- Something to take notes; write them up the same day in `meetings/`.

## Know in one breath
- **Study:** we replay Microsoft's Azure LLM trace (chat + coding, one week each) through a server simulator and compare three ways to waste less idle electricity at the same reliability: bigger forecaster, 99% goal, shared servers. The forecaster's own electricity is counted.
- **Status:** all chat test rounds have run; the comparison is paused by our own fairness check; **no energy or savings result has been viewed**, so we can still change focus cleanly. Don't give numbers.
- **New direction:** sustainability through the power grid (#40), still to be confirmed by the team.

## Where her view matters most (only if she doesn't cover it)
1. **Q1 or Q3** (#41): carbon per hour only, or carbon plus load avoided at grid peak hours?
2. **Grid data:** EIA-930 hourly generation by fuel is complete for 12 US grids, 10–20 May 2024. Good enough for hourly carbon intensity, or another source?
3. **Emission factors** per fuel: which source (eGRID, EIA, IPCC)?
4. **Generation vs consumption:** is ignoring imports acceptable for a course project?
5. **Region unknown:** is comparing a clean and a coal-heavy grid a sound way to handle it? Which grids?
6. **Simplify:** which of our parameters she would drop (capacity grid, start-up times, "AI more efficient" scales, extra checks).
7. **Her work:** does anything from her e-Energy 2024 paper ("Exploding AI Power Use…") or her variable-capacity datacenter work apply, e.g. framing idle servers as flexible load?

## Don't
- Don't promise new runs or a scope change in the meeting: suggestions go to the team as decisions (#40, #41).
- Don't give or guess result numbers (D80; none viewed).

## After
- Write her feedback into `meetings/` the same day.
- Turn any suggestions into options for #40 and #41 for the next team meeting.
- Thank-you email.

## Power grid primer (background, written by Reina's AI from general knowledge; not sourced study inputs, so check before citing)

- **Supply must match demand every moment.** Grid operators ("balancing authorities", e.g. PJM in the Mid-Atlantic, CAISO in California, ERCOT in Texas) switch generators up and down to follow load. EIA-930 reports this hour by hour.
- **Merit order.** Cheapest plants run first: wind, solar, nuclear and hydro (near-zero running cost), then gas, coal and oil. At high demand, more expensive and often dirtier plants are switched on.
- **Carbon intensity** (grams CO2 per kWh) depends on which plants are running, so it changes **by grid and by hour**: lower when sun and wind are high, higher when coal or gas cover the load. Coal emits roughly twice as much per kWh as gas; nuclear, wind, solar and hydro emit almost nothing while running.
- **Average vs marginal emissions.** Average = the mix of everything generating that hour. Marginal = the plant that actually changes when a load goes up or down (usually gas or coal). For "electricity we saved", the marginal view is often argued to be more accurate; it is harder to get data for. A key question for Rajini.
- **Generation vs consumption.** A grid's fuel mix is what it generates; it also imports from and exports to neighbours. Using the generation mix for a datacenter's electricity is a common simplification.
- **Peak load.** Grids are sized for their highest-demand hours. New load at peak may require new power plants and transmission lines, which is why big AI datacenters wait in grid connection queues (the topic of Rajini's e-Energy 2024 paper). Cutting load at peak hours helps the grid more than cutting it at night.
- **Flexible load / demand response.** Loads that can reduce or shift use when the grid is stressed are valuable to the grid, and operators may pay them. Datacenters (and idle servers) are discussed as potential flexible load.
- **Location-based vs market-based carbon.** Location-based = the actual grid mix where electricity is used. Market-based = after a company's renewable contracts and certificates (how firms say "100% renewable"). Research on real grid impact usually uses location-based.
- **24/7 carbon-free energy.** Matching every hour of use with clean supply, not just the yearly total; an industry push related to hourly carbon.
- **PUE (power usage effectiveness).** Facility power ÷ IT power; above 1 because of cooling and losses. Our main figure leaves it out (IT energy only).
- **Units.** kW = power at a moment; kWh = energy over time. One idle 8-GPU server at 1.86 kW for 24 hours uses about 45 kWh. MW and MWh are 1,000 times bigger; grid data is in MW.
