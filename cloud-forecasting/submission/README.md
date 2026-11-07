> **What this file is for:** how the three submission formats of the proposal are produced and which one is authoritative. **Current (v1.3, 6 Nov 2026):** the LaTeX source compiles to the submission PDF (two pages including references, 0.9-inch margins, 11 pt Times); the DOCX is built from `../proposal.md` and also fits two pages.

# Submission files

| File | What it is | How it is made |
| --- | --- | --- |
| `THE-CHILI-proposal.tex` | LaTeX source (authoritative layout) | Edited by hand; keep the text in sync with `../proposal.md` |
| `THE-CHILI-proposal.pdf` | PDF to submit | `tectonic THE-CHILI-proposal.tex` (or `pdflatex`) |
| `THE-CHILI-proposal.docx` | Editable Word / Google Docs version | `pandoc ../proposal.md -o THE-CHILI-proposal.docx --reference-doc=ref.docx`, then `python3 tighten_docx.py in.docx out.docx` (narrower list indents, 10 pt table text). The reference doc uses Letter, 0.9 in margins, Liberation Serif 11 pt, and a "References" style at 8.5 pt |

If the course requires a different format (font size, margins, template), change the LaTeX preamble first, then check the page count again.
