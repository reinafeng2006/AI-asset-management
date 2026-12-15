> **What this file is for:** the final report, "The Carbon Cost of Reliability" (ACM conference format, 11 pages, submitted 11 Dec 2026 and graded 200/200): how to build it, which file holds which section, and the writing rules the team used. **New (15 Dec 2026):** updated from the drafting-stage version for outside readers; the drafting workflow below is kept as a record.

# Final report

Build from this folder (needs TeX Live with `texlive-publishers`, `texlive-latex-extra`, `texlive-fonts-extra`):

    pdflatex main && bibtex main && pdflatex main && pdflatex main

**Read it:** [main.pdf](main.pdf).

| File | Content |
| --- | --- |
| `main.tex` | Title, authors, abstract, section order |
| `sections/01-context.tex`, `02-introduction.tex` | §1 Introduction |
| `sections/03-related.tex` | §2 Related work |
| `sections/04-data.tex`, `05-methods.tex` | §3 Data and setup, §4 Methods |
| `sections/06-results.tex` | §5 Results: the cost of reliability |
| `sections/07-shift.tex` | §6 Extension: moving demand to clean hours |
| `sections/08-implications.tex` | §7 Discussion: what the results mean, implications, pricing clean hours |
| `sections/09-lessons.tex` | §7.4 Limitations, §8 Conclusion, §9 What we learned |
| `sections/10-contributions.tex` | §10 Team contributions |
| `references.bib` | References (only sources the team read in full) |
| `figures/` | Each figure as PDF and PNG, with the script that draws it from the results and data files |
| `tables/` | Table sources |
| `walkthrough/` | The evidence walkthrough: every paragraph of the report linked to the results file and check behind it |
| `writing-proposals.md` | What Reina proposed while the report was written, and what each proposal changed; distilled into the skill `.claude/skills/research-report-writing/` |

## How it was written (record)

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
