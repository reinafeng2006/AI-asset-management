"""What this file is for: splits the report's LaTeX into readable paragraphs (text, figures, tables), resolves
citations and cross-references from main.aux, and finds the PDF page of each block, for the walkthrough page.
Run from cloud-forecasting/report/: python walkthrough/extract.py > out.json  (Reina's AI, 11 Dec 2026)."""
import json, re, subprocess, sys
ORDER = ["01-context", "02-introduction", "03-related", "04-data", "05-methods", "06-results", "07-shift",
         "08-implications", "09-lessons", "10-contributions"]
aux = open("main.aux").read()
labels = dict(re.findall(r"\\newlabel\{([^}]*)\}\{\{([^}]*)\}", aux))
cites = dict(re.findall(r"\\bibcite\{([^}]*)\}\{([^}]*)\}", aux))
SUB = [(r"\\%", "%"), (r"---", "—"), (r"--", "–"), (r"\\,", " "), (r"~", " "), (r"``", "“"), (r"''", "”"),
       (r"\$\\times\$", "×"), (r"\\times", "×"), (r"CO\$_2\$", "CO₂"), (r"\$\^\\dagger\$", "†"),
       (r"\\rightarrow", "→"), (r"\\to", "→"), (r"\\lceil", "⌈"), (r"\\rceil", "⌉"), (r"\\S", "§"), (r"\\&", "&")]
def clean(t):
    t = t.replace("\\%", "\x00")
    t = re.sub(r"(?m)(?<!\\)%.*$", "", t)
    t = t.replace("\x00", "\\%")
    t = re.sub(r"\\cite\{([^}]*)\}", lambda m: "[" + ", ".join(cites.get(k.strip(), k) for k in m.group(1).split(",")) + "]", t)
    t = re.sub(r"\\(?:ref|label)\{([^}]*)\}", lambda m: labels.get(m.group(1), "") if "ref" in m.group(0) else "", t)
    for a, b in SUB: t = re.sub(a, b, t)
    t = re.sub(r"\\paragraph\{([^{}]*)\}", r"⟦\1⟧", t)
    t = re.sub(r"\\(?:emph|textbf|textit|subsection|section)\*?\{([^{}]*)\}", r"\1", t)
    t = re.sub(r"\\placeholder\{([^}]*)\}", r"[To write: \1]", t)
    t = re.sub(r"\\(?:noindent|centering|small|par)(?![a-z])\s*", "", t)
    t = t.replace("$", "").replace("{", "").replace("}", "").replace("\\", "")
    return re.sub(r"\s+", " ", t).strip()
pages = subprocess.run(["pdftotext", "main.pdf", "-"], capture_output=True, text=True).stdout.split("\f")
norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
npages = [norm(p) for p in pages]
blocks = []
abstract = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", open("main.tex").read(), re.S).group(1)
src = [("main", abstract)] + [(f, open(f"sections/{f}.tex").read()) for f in ORDER]
secname = "Abstract"
for f, text in src:
    text = re.sub(r"(?m)^%.*\n", "", text)
    # A file may hold no \section (it continues the previous one) or several (11 Dec restructure).
    segs = re.split(r"(\\section\{[^}]*\}(?:\\label\{[^}]*\})*)", text)
    parts = []
    for seg in segs:
        m = re.match(r"\\section\{([^}]*)\}", seg)
        if m:
            parts.append(("SEC", clean(m.group(1))))
        else:
            parts += re.split(r"(\\begin\{(?:figure\*?|table\*?)\}.*?\\end\{(?:figure\*?|table\*?)\})", seg, flags=re.S)
    for part in parts:
        if isinstance(part, tuple):
            secname = part[1]
            continue
        if part.startswith("\\begin{"):
            cap = re.search(r"\\caption\{(.*?)\}\\label\{([^}]*)\}", part, re.S)
            kind = "Table" if part.startswith("\\begin{table") else "Figure"
            num = labels.get(cap.group(2), "?") if cap else "?"
            blocks.append({"file": f, "section": secname, "kind": kind, "label": cap.group(2) if cap else "",
                           "text": f"{kind} {num}: " + clean(cap.group(1) if cap else "")})
            continue
        part = re.sub(r"\\section\{[^}]*\}(\\label\{[^}]*\})?", "", part)
        for para in re.split(r"\n\s*\n", part):
            sub = re.match(r"\s*\\subsection\{([^}]*)\}", para)
            if sub:
                blocks.append({"file": f, "section": secname, "kind": "heading", "text": clean(sub.group(1))})
                para = para[sub.end():]
            if "\\begin{enumerate}" in para:
                n = iter(range(1, 20))
                para = re.sub(r"\\item\s*", lambda m: f"({next(n)}) ", para)
                para = re.sub(r"\\(?:begin|end)\{enumerate\}", "", para)
            c = clean(para)
            if len(c) > 2:
                blocks.append({"file": f, "section": secname, "kind": "text", "text": c})
last = 1
for b in blocks:
    key = norm(b["text"].split(":", 1)[-1] if b["kind"] in ("Figure", "Table") else b["text"])[:40]
    hit = [i + 1 for i, p in enumerate(npages) if key and key[:30] in p]
    hit = [h for h in hit if h >= last] or hit
    b["page"] = hit[0] if hit else last
    last = b["page"]
for i, b in enumerate(blocks): b["id"] = f"b{i:02d}"
json.dump(blocks, sys.stdout, ensure_ascii=False, indent=0)
