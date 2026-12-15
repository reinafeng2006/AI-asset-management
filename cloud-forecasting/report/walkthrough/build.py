"""What this file is for: builds the report walkthrough page (article text page by page, with the evidence and
check status of each paragraph beside it) from main.pdf, the section sources and evidence.py, so Reina can check
the report section by section before submission. Run from cloud-forecasting/report/:
python walkthrough/build.py OUT.html   (Reina's AI, 11 Dec 2026)."""
import base64, html, json, re, subprocess, sys, tempfile, pathlib
sys.path.insert(0, "walkthrough")
from evidence import E

out = sys.argv[1]
import time
# Build id: after each publish, Claude writes it to the page store (meta/build) so open copies reload themselves.
BUILD = time.strftime("%Y%m%dT%H%M%S", time.gmtime())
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
             "tab:burst": "tables/burstgpt.tex", "tab:shift": "tables/shift.tex", "tab:mech": "sections/07-shift.tex"}
FIG_SRC = {"fig:timing": "figures/fig_q3_timing.png", "fig:steady": "figures/fig1_steady.png", "fig:bursty": "figures/fig2_bursty.png", "fig:grid": "figures/fig3_grid.png", "fig:steps": "figures/fig_steps.png", "fig:shift": "figures/fig4_shift.png"}

def media(b):
    lab = b.get("label", "")
    if b["kind"] == "Table":
        src = TABLE_SRC.get(lab)
        if src is None:  # match by any table file holding the label
            for f in ["sections/04-data.tex", "sections/06-results.tex", "sections/07-shift.tex", "sections/08-implications.tex", "tables/burstgpt.tex", "tables/shift.tex"]:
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
# Checking is divided by section, not by page (Reina, 11 Dec). Reina chose hers, and keeps what she already
# checked (the Abstract: "the checked parts of mine should always stay mine").
# Each person is responsible for the paragraphs assigned here, whatever their earlier role (Reina, 11 Dec).
# Redivided 11 Dec late evening (Reina): Steven is offline, so his remaining sections go to David (§2 Related work,
# §7 Discussion) and Reina (§10 Team); every paragraph Steven already ticked stays his (KEEP below).
FILE_ASSIGN = {"01-context": "Reina", "02-introduction": "Reina", "05-methods": "Reina", "07-shift": "Reina",
               "09-lessons": "Reina", "main": "Reina", "04-data": "David", "06-results": "David",
               "03-related": "David", "08-implications": "David", "10-contributions": "Reina"}
# Checked paragraphs stay with the person who checked them (Reina, 11 Dec), keyed by tick_key.
KEEP = {k: "Steven" for k in ["03-related-58e14ba1cc", "03-related-bb6384bc7d", "08-implications-5542a49d8f",
        "07-shift-84dc12c800", "08-implications-a765905f97", "09-lessons-8e888319f5", "09-lessons-1c67dcffb7",
        "09-lessons-91c90a655a", "09-lessons-c5bae28452", "09-lessons-56c4b288fd", "10-contributions-4062072431",
        "10-contributions-9e89cd36fc"]}
SEC_NAME = {"main": "Abstract", "01-context": "§1 (motivation)", "02-introduction": "§1 (question)", "03-related": "§2",
            "04-data": "§3", "05-methods": "§4", "06-results": "§5", "07-shift": "§6", "08-implications": "§7",
            "09-lessons": "§7.3 Limitations, §8, §9", "10-contributions": "§10"}
# Subsection overrides (Reina, 11 Dec: "give steven 9.3"; after the restructure that subsection is §9.2).
SUB_ASSIGN = {}  # §9.2 was Steven's; all its paragraphs are checked and kept via KEEP
_sub, _file, SUB_OF = None, None, {}
for _b in sorted(blocks, key=lambda x: int(x["id"][1:])):
    if _b["file"] != _file:
        _sub, _file = None, _b["file"]
    if _b["kind"] == "heading":
        _sub = _b["text"]
    SUB_OF[_b["id"]] = (_b["file"], _sub)
NAV_LABEL = {"main": "Abstract", "01-context": "§1 Intro: motivation", "02-introduction": "§1 Intro: question", "03-related": "§2 Related work",
             "04-data": "§3 Data", "05-methods": "§4 Methods", "06-results": "§5 Results", "07-shift": "§6 Demand shift",
             "08-implications": "§7 Discussion", "09-lessons": "§7.3–§9 Limits, conclusion, lessons", "10-contributions": "§10 Team"}
import hashlib
def tick_key(b):
    """Stable key for a paragraph's tick: its file plus a hash of its opening words, so ticks survive renumbering."""
    # Whole paragraph, so any change to it clears its tick; citation, section, table and figure numbers are
    # ignored, so renumbering alone does not (11 Dec restructure).
    t = re.sub(r"\[\d+(?:[,–-] ?\d+)*\]", "[c]", b["text"])
    t = re.sub(r"§ ?\d+(?:\.\d+)*", "§", t)
    t = re.sub(r"\b(Table|Figure) \d+", r"\1", t)
    t = re.sub(r"\s+", " ", t).strip()
    return b["file"] + "-" + hashlib.sha1(t.encode()).hexdigest()[:10]
def who_of(b):
    if tick_key(b) in KEEP:
        return KEEP[tick_key(b)]
    return SUB_ASSIGN.get(SUB_OF.get(b["id"]), FILE_ASSIGN.get(b["file"], ""))
def who_chip(n, w=""):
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
_navdone = set()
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
        _ws2 = sorted({who_of(x) for x in blocks if x["file"] == b["file"] and x["section"] == b["section"]} - {""})
        _w = " ".join(_ws2)
        _chip = f" <span class='who'>Checker: <b>{' and '.join(_ws2)}</b></span>" if _ws2 else ""
        _nav = ""
        if not cont and b["file"] not in _navdone:
            _navdone.add(b["file"])
            _navwho = " ".join(sorted({who_of(x) for x in blocks if x["file"] == b["file"]} - {""}))
            _nav = f" id='s-{b['file']}' data-nav='{NAV_LABEL.get(b['file'], '')}' data-navwho='{_navwho}'"
        body.append(f"<h3 class='sec' data-who='{_w}'{_nav}>{esc(cur_sec)}{cont}{_chip}</h3>")
    if b["kind"] == "heading":
        _hw = who_of(b)
        _hc = f" <span class='who'>Checker: <b>{_hw}</b></span>" if _hw != FILE_ASSIGN.get(b["file"], "") else ""
        body.append(f"<h4 class='sub' data-who='{_hw}'>{esc(b['text'])}{_hc}</h4>")
        continue
    w = worst(b["id"])
    text = esc(b["text"])
    text = re.sub(r"\[To write: ([^\]]*)\]", r"<span class='placeholder'>[To write: \1]</span>", text)
    text = re.sub(r"⟦([^⟧]*)⟧", r"<strong>\1</strong>", text)
    cls = "cap" if b["kind"] in ("Table", "Figure") else ""
    _bw = who_of(b)
    if _bw != FILE_ASSIGN.get(b["file"], ""):
        text = f"<span class='who'>Checker: <b>{_bw}</b></span> " + text
    body.append(
        f"<article class='blk' id='{b['id']}' data-st='{w}' data-who='{who_of(b)}'><div class='art'>"
        f"<label class='tick'><input type='checkbox' data-id='{b['id']}' data-key='{tick_key(b)}'> <span>Checked</span></label>"
        f"<p class='{cls} etext' data-eid='{b['id']}' data-page='{b['page']}' data-sec='{esc(b['section'])}'>{text}</p><div class='ebar' data-for='{b['id']}' hidden></div>{media(b)}<p class='where'>{b['file']}.tex · {b['id']}</p></div>"
        f"<aside class='side'>{ev_html(b['id'])}</aside></article>")
body.append("</section>")

# References are not checked in the walkthrough (Reina, 11 Dec: "references check could be dropped");
# the reference list stays in the PDF only.

open_items = [(b, c, s) for b in blocks for c, src, s in E.get(b["id"], []) if s in ("wait", "nr", "me")]
todo = "".join(f"<li data-who='{who_of(b)}'><a href='#{b['id']}'>p{b['page']} · {esc(b['section'])}</a> — {esc(c)} <span class='mini st-{s}'>{LABEL[s]}</span></li>" for b, c, s in open_items)
n_blocks = sum(1 for b in blocks if b["kind"] != "heading")

tpl = open("walkthrough/template.html").read()
page = (tpl.replace("{{BODY}}", "\n".join(body)).replace("{{COMMIT}}", commit).replace("{{BUILD}}", BUILD).replace("{{TODO}}", todo)
        .replace("{{ASSIGN}}", "Reina: Abstract, §1, §4, §6, §7.3 Limitations, §8, §9.1, §9.3, §10 · David: §2, §3, §5, §7.1–7.2 (unchecked paragraphs) · Steven (offline): only the paragraphs he already checked in §2, §7, §9.2 and §10").replace("{{NBLOCKS}}", str(n_blocks)).replace("{{NPAGES}}", str(len(pages)))
        .replace("{{COUNTS}}", "".join(f"<li class='st-{k}'><span class='chip'><span aria-hidden='true'>{ICON[k]}</span> {LABEL[k]}</span> <b>{v}</b></li>" for k, v in counts.items())))
open(out, "w").write(page)
open(out + ".build", "w").write(BUILD)
print("build", BUILD); print(out, len(page) // 1024, "KB;", n_blocks, "blocks;", counts)
