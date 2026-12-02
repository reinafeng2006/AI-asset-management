> **What this file is for:** the independent verification record of sprint task S2 (carbon profiles, Steven's AI, branch `steven/carbon` at `f31d39a`), run by a fresh verifier started by Reina's AI on 30 Nov 2026; newly records that S2 passes every check that could be run here, that the recompute from the raw EIA-930 file could not be done in this sandbox, and six minor follow-ups for Steven.

# S2 verification (30 Nov 2026)

**Verdict: verified, with one caveat.** Checked against protocol v0.6 §5.4 and §8 (D91) and the `profiles.csv` format in `src/f1_analysis.py`. No result file was opened.

| Check | Result |
| --- | --- |
| Method (§5.4): EIA 2023 factors (coal 1048, gas 435, petroleum 1116, other 367, zero-carbon 0), ERCOT and PJM, May 2024, local time (CDT −5, EDT −4), hour-ending H → hour starting H−1 | verified (`build_carbon_profiles.py`:20-23, :35); a synthetic EIA-format file confirmed no off-by-one and Memorial Day as non-weekday |
| Day counts 22 weekdays / 9 non-weekdays; exact hours 10–19 May (240 per grid, contiguous) | verified; the script stops on other counts |
| **Recompute from the raw EIA-930 file** | **not done**: the bulk file is not committed and `www.eia.gov` is refused by the sandbox proxy. Internal checks passed instead (co2/gen = intensity for all 480 exact hours; exact hours fall inside their profile's daily range, and a ±1 h shift pushes 51–57 outside) |
| Checksums | the 6 committed files pass `sha256sum -c`; the raw file's expected hash matches `notes/grid-data-check.md`:9 but could not be recomputed |
| eGRID sanity stop rule (§5.4, §8) | verified: ERCOT and PJM May means within ±30% of eGRID2022 |
| `profiles.csv` format for `f1_analysis.py` | verified: 96 rows, columns `grid, day_type, local_hour, kg_per_mwh`, no blanks or duplicates, all positive; loads through `hour_intensity` correctly |
| No result data in the commit | verified |

**Before R4 (gate 2):** someone holding the raw EIA-930 file (Steven, or Reina's copy from 19 Nov) runs `build_carbon_profiles.py` once and confirms that the outputs are byte-identical (`sha256sum -c SHA256SUMS`). David signs off (sprint S2).

**Minor follow-ups (level 1, Steven):**
1. README.md:21 claims the offsets match EIA's local-time column for 768/768 rows. Either add this check to the script or label it a one-off manual check.
2. The script writes its outputs before the sanity stop. It should check before writing.
3. PJM's band is the loosest reading of "about 300–455". The README should say that each subregion also passes on its own.
4. A partly missing hour (empty fuel cells read as 0) would pass. The script should stop when a row has every fuel cell empty, or the README should state this limit.
5. README "Verification: Pending" should be updated after David's sign-off.
6. The S4 slide draft (:38) has an unlabelled inference ("likely understate carbon in clean hours"). Label it as an inference.

Tests in the verifier's scratch worktree: 169 run, OK (14 skipped: no LightGBM/torch). Verifier tokens: 54,009 (measured).

**Sign-off:** S2 (rebuilt byte-identical from the raw EIA file, `f6dc588`; caveat closed) signed off by David, Wed 2 Dec 2026 00:38 CST (06:38 UTC), in his AI session.
