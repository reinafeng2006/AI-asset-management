"""What this file is for: builds the report walkthrough page (article text page by page, with the evidence and
check status of each paragraph beside it) from main.pdf, the section sources and evidence.py, so Reina can check
the report section by section before submission. Run from cloud-forecasting/report/:
python walkthrough/build.py OUT.html   (Reina's AI, 11 Dec 2026)."""
import base64, html, json, re, subprocess, sys, tempfile, pathlib
sys.path.insert(0, "walkthrough")
from evidence import E

out = sys.argv[1]
commit = subprocess.run(["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()
blocks = json.loads(subprocess.run([sys.executable, "walkthrough/extract.py"], capture_output=True, text=True, check=True).stdout)
esc = html.escape
b64 = lambda p: base64.b64encode(pathlib.Path(p).read_bytes()).decode()

tmp = tempfile.mkdtemp()
subprocess.run(["pdftoppm", "-r", "80", "-jpeg", "-jpegopt", "quality=72", "main.pdf", f"{tmp}/pg"], check=True)
pages = sorted(pathlib.Path(tmp).glob("pg-*.jpg"), key=lambda p: int(p.stem.split("-")[1]))

def table_html(src_file, label):
    s = open(src_file).read()
    if label:
        i = s.find(f"\\label{{{label}}}")
        if i >= 0:
            s = s[i:]
    m = re.search(r"\\begin\{tabular\}\{(?:[^{}]|\{[^{}]*\})*\}\s*(.*?)\\end\{tabular\}", s, re.S)
    if not m:
        return ""
    body = re.sub(r"\\(?:toprule|midrule|bottomrule)|\\cmidrule(?:\(\w+\))?\{[^}]*\}", "", m.group(1))
    rows = [r for r in re.split(r"\\\\", body) if r.strip()]
    def cell(c, tag):
        span = 1
        mc = re.match(r"\s*\\multicolumn\{(\d+)\}\{(?:[^{}]|\{[^{}]*\})*\}\{((?:[^{}]|\{[^{}]*\})*)\}\s*$", c, re.S)
        if mc:
            span, c = int(mc.group(1)), mc.group(2)
        for a, b in [("\\%", "%"), ("$\\times$", "×"), ("$-$", "−"), ("$+$", "+"), ("\\,", " "), ("{,}", ","),
                     ("$^\\dagger$", "†"), ("--", "–"), ("~", " ")]:
            c = c.replace(a, b)
        c = re.sub(r"\\(?:textbf|emph|textit|mbox)\{([^{}]*)\}", r"\1", c)
        c = re.sub(r"\\cite\{[^}]*\}", "", c)
        c = c.replace("$", "").replace("{", "").replace("}", "").replace("\\", "")
        c = esc(re.sub(r"\s+", " ", c).strip())
        return f"<{tag}{' colspan=%d' % span if span > 1 else ''}>{c}</{tag}>"
    h = "<div class='tw'><table>"
    for r in rows:
        hdr = not re.search(r"\d", r.split("&")[-1]) or "multicolumn" in r
        tag = "th" if hdr else "td"
        h += "<tr>" + "".join(cell(c, tag) for c in r.split("&")) + "</tr>"
    return h + "</table></div>"

TABLE_SRC = {"tab:params": "sections/04-data.tex", "tab:azure": "sections/06-results.tex",
             "tab:burst": "tables/burstgpt.tex", "tab:shift": "tables/shift.tex", "tab:mech": "sections/08-implications.tex"}
FIG_SRC = {"fig:timing": "figures/fig_q3_timing.png", "fig:steady": "figures/fig1_steady.png", "fig:bursty": "figures/fig2_bursty.png", "fig:grid": "figures/fig3_grid.png", "fig:steps": "figures/fig_steps.png", "fig:shift": "figures/fig4_shift.png"}

def media(b):
    lab = b.get("label", "")
    if b["kind"] == "Table":
        src = TABLE_SRC.get(lab)
        if src is None:  # match by any table file holding the label
            for f in ["sections/04-data.tex", "sections/06-results.tex", "sections/08-implications.tex", "tables/burstgpt.tex", "tables/shift.tex"]:
                if f"\\label{{{lab}}}" in open(f).read():
                    src = f
                    break
        return (table_html(src, lab) if src else "") + (f"<p class='srcnote'>Source in the report: <code>{src}</code></p>" if src else "")
    if b["kind"] == "Figure":
        for f, p in FIG_SRC.items():
            if lab == f:
                return f"<img class='fig' alt='{esc(b['text'][:120])}' src='data:image/png;base64,{b64(p)}'><p class='srcnote'>Made by <code>{p.replace('.png', '.py')}</code></p>"
        if "workflow" in lab:
            return "<p class='srcnote'>TikZ diagram drawn in <code>sections/05-methods.tex</code>; open the PDF page image above to see it.</p>"
        return "<p class='placeholder'>Figure not in the report yet (David's part).</p>"
    return ""

# Who checks which PDF page (Reina chose this split, 11 Dec)
ASSIGN = {1: "Reina", 2: "David", 3: "David", 4: "Steven", 5: "Reina", 6: "Reina", 7: "Reina", 8: "Steven", 9: "David", 10: "Steven"}
# Section overrides: a section listed here goes to that checker on whatever pages it falls (Reina, 11 Dec:
# "give steven the implications and business model section").
SEC_ASSIGN = {"Implications and business model": "Steven"}
def who_of(b):
    for k, w in SEC_ASSIGN.items():
        if b["section"].startswith(k) or k in b["section"]:
            return w
    return ASSIGN.get(b["page"], "")
def who_chip(n, w=None):
    w = ASSIGN.get(n, "") if w is None else w
    return f"<span class='who' data-who='{w}'>Checker: <b>{w}</b></span>" if w else ""

LABEL = {"v": "Verified", "vf": "Fixed, fix verified", "nr": "Changed, not rechecked", "wait": "Waiting on teammate",
         "inf": "Interpretation or proposal", "me": "Your statement"}
ICON = {"v": "✓", "vf": "✓", "nr": "!", "wait": "…", "inf": "~", "me": "R"}
counts = {k: 0 for k in LABEL}
for v in E.values():
    for _, _, s in v:
        counts[s] += 1

def ev_html(bid):
    items = E.get(bid, [])
    if not items:
        return ""
    h = "<ul class='ev'>"
    for claim, src, st in items:
        src_h = re.sub(r"((?:[\w.\-*]+/)+[\w.\-*]+|\b[\w\-.]+\.(?:md|yaml|csv|tex|py)\b)(:[\d–, ]+)?", lambda m: f"<code>{m.group(0)}</code>", esc(src))
        h += (f"<li class='st-{st}'><span class='chip'><span aria-hidden='true'>{ICON[st]}</span> {LABEL[st]}</span>"
              f"<p class='claim'>{esc(claim)}</p><p class='src'>{src_h}</p></li>")
    return h + "</ul>"

def worst(bid):
    sts = [s for _, _, s in E.get(bid, [])]
    for s in ["wait", "nr", "me", "inf", "vf", "v"]:
        if s in sts:
            return s
    return ""

blocks = sorted(blocks, key=lambda b: (b["page"], int(b["id"][1:])))
body = []
cur_page = None
cur_sec = None
seen = set()
for b in blocks:
    new_page = b["page"] != cur_page
    if new_page:
        if cur_page is not None:
            body.append("</section>")
        cur_page = b["page"]
        img = pages[cur_page - 1]
        _ws = sorted({who_of(x) for x in blocks if x["page"] == cur_page} - {""})
        body.append(f"<section class='page' id='p{cur_page}' data-who='{' '.join(_ws)}'><header class='phead'><h2>Page {cur_page}</h2>{who_chip(cur_page, ' and '.join(_ws))}"
                    f"<details class='pimg'><summary>Show the PDF page</summary><img loading='lazy' alt='Page {cur_page} of the report PDF' "
                    f"src='data:image/jpeg;base64,{b64(img)}'></details></header>")
    if b["section"] != cur_sec or new_page:
        cont = " <span class='cont'>(continued)</span>" if b["section"] == cur_sec or b["section"] in seen else ""
        cur_sec = b["section"]
        seen.add(cur_sec)
        _w = who_of(b)
        _chip = f" <span class='who'>Checker: <b>{_w}</b></span>" if _w != ASSIGN.get(b["page"], "") else ""
        body.append(f"<h3 class='sec' data-who='{_w}'>{esc(cur_sec)}{cont}{_chip}</h3>")
    if b["kind"] == "heading":
        body.append(f"<h4 class='sub' data-who='{who_of(b)}'>{esc(b['text'])}</h4>")
        continue
    w = worst(b["id"])
    text = esc(b["text"])
    text = re.sub(r"\[To write: ([^\]]*)\]", r"<span class='placeholder'>[To write: \1]</span>", text)
    text = re.sub(r"⟦([^⟧]*)⟧", r"<strong>\1</strong>", text)
    cls = "cap" if b["kind"] in ("Table", "Figure") else ""
    body.append(
        f"<article class='blk' id='{b['id']}' data-st='{w}' data-who='{who_of(b)}'><div class='art'>"
        f"<label class='tick'><input type='checkbox' data-id='{b['id']}'> <span>Checked</span></label>"
        f"<p class='{cls} etext' data-eid='{b['id']}' data-page='{b['page']}' data-sec='{esc(b['section'])}'>{text}</p><div class='ebar' data-for='{b['id']}' hidden></div>{media(b)}<p class='where'>{b['file']}.tex · {b['id']}</p></div>"
        f"<aside class='side'>{ev_html(b['id'])}</aside></article>")
body.append("</section>")

# References: number from main.aux, title and link from references.bib, status of the entry
aux = open("main.aux").read()
num = dict(re.findall(r"\\bibcite\{([^}]*)\}\{\{(\d+)\}", aux))
bib = open("references.bib").read()
REF_WAIT = {"zheng2020joule", "radovanovic2023", "wiesner2021"}
PAGES = {"openaiflex", "openaibatch", "anthropicbatch", "azureptu"}
refs = []
for m in re.finditer(r"@(\w+)\{([^,]+),(.*?)\n\}", bib, re.S):
    key, rest = m.group(2).strip(), m.group(3)
    t = re.search(r"\btitle\s*=\s*\{((?:[^{}]|\{[^{}]*\})*)\}", rest)
    au = re.search(r"\bauthor\s*=\s*\{((?:[^{}]|\{[^{}]*\})*)\}", rest)
    link = re.search(r"\b(?:doi|url)\s*=\s*\{([^}]*)\}", rest)
    title = (t.group(1) if t else key).replace("{", "").replace("}", "")
    if au:
        au = re.match(r"(.*)", au.group(1).replace("\\'c", "ć").replace("{\\'c}", "ć"))
    who = (au.group(1).split(" and ")[0].replace("{", "").replace("}", "") + (" et al." if au and " and " in au.group(1) else "")) if au else ""
    if key == "smith2026lbnl":
        st, note = "nr", "Added 11 Dec. Metadata from OSTI; full text (PDF from osti.gov) read by Reina's AI: p.4, p.5, p.19. Not yet independently checked."
    elif key in REF_WAIT:
        st, note = "vf", "Full text read by Steven's AI (S1, 11 Dec, report/source-notes-steven.md): the citing sentence is accurate; optional more precise wordings there."
    elif key in ("trtllm", "mlenergy"):
        st, note = "nr", "Added 11 Dec from the source recorded in params.yaml (David's check D3); the page itself not re-read."
    elif key in PAGES:
        st, note = "v", "Provider page re-fetched on 11 Dec; the checker re-read it; saved in the session scratchpad."
    else:
        st, note = "v", "Metadata from the arXiv or Crossref API, or the publisher's page; the paper's use in the report was checked against repo notes."
    lk = link.group(1) if link else ""
    href = ("https://doi.org/" + lk) if lk and not lk.startswith("http") else lk
    refs.append((int(num.get(key, 99)), key, who, title, href, st, note))
refs.sort()
rh = "".join(
    f"<article class='blk' id='ref-{k}' data-st='{st}'><div class='art'><label class='tick'><input type='checkbox' data-id='ref-{k}'> <span>Checked</span></label>"
    f"<p>[{n}] {esc(who)}{', ' if who else ''}<em>{esc(t)}</em>{(' — <a href=' + chr(39) + esc(h) + chr(39) + '>' + esc(h) + '</a>') if h else ''}</p><p class='where'>references.bib · {k}</p></div>"
    f"<aside class='side'><ul class='ev'><li class='st-{st}'><span class='chip'><span aria-hidden='true'>{ICON[st]}</span> {LABEL[st]}</span><p class='src'>{esc(note)}</p></li></ul></aside></article>"
    for n, k, who, t, h, st, note in refs)
last = pages[-1]
body.append(f"<section class='page' id='p{len(pages)}' data-who='{ASSIGN.get(len(pages), '')}'><header class='phead'><h2>Page {len(pages)}</h2>{who_chip(len(pages))}"
            f"<details class='pimg'><summary>Show the PDF page</summary><img loading='lazy' alt='Page {len(pages)} of the report PDF' src='data:image/jpeg;base64,{b64(last)}'></details></header>"
            f"<h3 class='sec'>References</h3>{rh}</section>")

open_items = [(b, c, s) for b in blocks for c, src, s in E.get(b["id"], []) if s in ("wait", "nr", "me")]
todo = "".join(f"<li data-who='{who_of(b)}'><a href='#{b['id']}'>p{b['page']} · {esc(b['section'])}</a> — {esc(c)} <span class='mini st-{s}'>{LABEL[s]}</span></li>" for b, c, s in open_items)
n_blocks = sum(1 for b in blocks if b["kind"] != "heading") + len(refs)

tpl = open("walkthrough/template.html").read()
page = (tpl.replace("{{BODY}}", "\n".join(body)).replace("{{COMMIT}}", commit).replace("{{TODO}}", todo)
        .replace("{{ASSIGN}}", " · ".join(f"{w}: pages {', '.join(str(k) for k, v in ASSIGN.items() if v == w)}" + "".join(f" plus the section “{sec}”" for sec, sw in SEC_ASSIGN.items() if sw == w) for w in ["Reina", "David", "Steven"])).replace("{{NBLOCKS}}", str(n_blocks)).replace("{{NPAGES}}", str(len(pages)))
        .replace("{{COUNTS}}", "".join(f"<li class='st-{k}'><span class='chip'><span aria-hidden='true'>{ICON[k]}</span> {LABEL[k]}</span> <b>{v}</b></li>" for k, v in counts.items())))
open(out, "w").write(page)
print(out, len(page) // 1024, "KB;", n_blocks, "blocks;", counts)
