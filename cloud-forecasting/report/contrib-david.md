> **What this file is for:** David's one-sentence contribution line for the report's "Team contributions" section (task D2, 11 Dec 2026), drafted by David's AI only from the records listed below. **Status: final. David asked for it to be used as written (11 Dec 2026); he had the checking part removed the same day, then approved this 22-word version for the report (11 Dec, also entered as his edit of b92 on the walkthrough page).** Reina's AI puts it into `sections/10-contributions.tex` as written.

**Sentence (22 words):**

David Lee built the frozen data, demand preparation and simulator, designed the margin search, and ran the LightGBM, neural-network and BurstGPT runs.

**Records behind each part** (line numbers of `project/board.md` at commit `68e85e5`; every commit was read with `git log`/`git show`):

| Part | Record |
| --- | --- |
| frozen data, demand preparation and simulator | commit `0723488` (9 Nov), "Implement David Block 1 frozen data, demand preparation and simulator"; merged `04a41ed` |
| designed the margin search | commit `57b4863` (11 Nov), interfaces v0.5 proposal, "always-feasible margin search"; adopted in D52 (docstring of `src/simulator.py`: "the margin search decided in D52 (D-M7, David's v0.5 proposal)") |
| LightGBM, neural-network and BurstGPT runs | commits `a4684ae`, `9051ed3`, `84f4417`, `165e820`, `7c0ef8c`, `dd0bf71` (18 Nov, Phase B `lgbm`/`nn` folds 2–4); `project/board.md` lines 98–99 (D4 80 chat runs, D3/D6 Azure coding forecasts and 54 re-simulations) and line 60 (BurstGPT D5/D7, 40 shaped runs) |

**Left out:**
- **The checking work:** checks of teammates' runs, the levels page and the talk material (`meetings/r9-check-david-2026-12-02.md`, `levels-check-david-2026-12-03.md`, `r1-check-david-2026-12-02.md`, `talk-models-check-david-2026-12-03.md`, `explanations-check-david-2026-12-03.md`). David removed it on 11 Dec.
- **Kept out for length in the first draft:** the R44 pre-test check (commits `8afe506`, `43f6034`, `b4886fb`), the energy-meter fix `02b02a8` (board line 65), the BurstGPT conversion (D2, board line 101) and the hourly-output module (AI-65).
