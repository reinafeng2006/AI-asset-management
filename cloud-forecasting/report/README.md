> **What this file is for:** the final report (ACM conference format, due Fri 11 Dec 2026, 23:59), built here in the repo instead of Overleaf (Reina, 11 Dec); how to build it and which file holds which section. New: skeleton only; text follows `../meetings/report-plan-2026-12-11.md`.

# Final report

Build from this folder (needs TeX Live with `texlive-publishers`, `texlive-latex-extra`, `texlive-fonts-extra`):

    pdflatex main && bibtex main && pdflatex main && pdflatex main

| File | Content | Writer |
| --- | --- | --- |
| `main.tex` | Title, authors, abstract, section order | Reina's AI |
| `sections/01-context.tex` … `08-lessons.tex` | §1a–§8 | Reina's AI |
| `sections/09-contributions.tex` | §9, from `contrib-david.md`, `contrib-steven.md`, Reina's paragraph | each person |
| `references.bib` | Only sources read in full | Reina's AI, Steven's notes |
| `figures/` | Figures 1–2 (David), 3–4 (Reina's AI) | as named |

**Walkthrough page (Reina, 11 Dec).** After every change to the article, rebuild the evidence walkthrough and republish it at https://claude.ai/artifact/P7ZdgYA1kHeX5VRC7bDggd: update `walkthrough/evidence.py` for any changed claim (mark it `nr` until rechecked), rebuild the PDF, then run `python walkthrough/build.py <page.html>` and republish that page to the same link. Paragraphs on that page are editable (11 Dec): Reina's edits are saved in the page's database, collection `edits`, one document per paragraph id (`text`, `original`, `page`, `section`, `savedAt`). To apply them, read `edits` with the artifact data tool, change the matching `.tex` text, rebuild, mark changed claims `nr` in `walkthrough/evidence.py`, delete each applied document, and republish (without changing the page's declared capabilities).

To upload to Overleaf instead: zip this folder (without build files) and use New Project → Upload Project.

## Writing rules for the submitted text (Reina, 11 Dec)

The report is read by the course staff, not by the team. Everything printed in the PDF follows these rules; `%` comments in the `.tex` files and the walkthrough may still point to internal records.

1. **No internal records in the text.** No decision IDs (D72, D90 …), no board rows, relay, ledger, scheduled tasks, talk-slide fixes, repository history or counts of decisions or review findings. Say what was done and why, in the reader's terms.
2. **No AI wording.** No "fixed before results were viewed", "declared", "pre-registered", "holds", "verdict", "robustly", "labelled as such", "explicit setting", "sourced", "could not be read", "scenario-levels", "where the cost is decided". Plain sentences a student would write.
3. **"Added after seeing the main results" appears at most twice**: the §7 opening and the §6 side test.
4. **Every number must be traceable to a results file** and checked by someone who did not write it. When a check finds an error, fix the sentence and keep the wording plain.
5. **Who is responsible.** Each person is responsible for the paragraphs assigned to them in the walkthrough, whatever their earlier role in the project. Lessons are the team's, not one member's (the earlier split of lessons by person was for the talk only). The one exception is §10: each person's contribution sentence is written or approved by that person (Reina, 11 Dec).
6. **Audience and aim.** The report is a course assignment for Sustainability and Computing. Write for the course staff and Prof. Andrew A. Chien: lead with results, show why they matter for sustainable computing, and be honest and critical about limits. Keep the project's history to §9 (lessons), not the introduction.

**Walkthrough publishing step (11 Dec).** After each republish of the walkthrough, write the build id that `walkthrough/build.py` prints (also saved next to the output as `<file>.build`) to the page store: `ArtifactData set`, collection `meta`, doc `build`, data `{"id": "<build id>"}` (pass `if_version`). Open copies of the page then reload themselves, or show a "newer version" notice if someone is typing.
