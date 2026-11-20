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
