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
