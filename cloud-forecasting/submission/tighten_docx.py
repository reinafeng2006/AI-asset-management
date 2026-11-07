import sys, docx
from docx.oxml.ns import qn
d=docx.Document(sys.argv[1])
num=d.part.numbering_part.element
for lvl in num.iter(qn('w:lvl')):
    ilvl=int(lvl.get(qn('w:ilvl')))
    for ind in lvl.iter(qn('w:ind')):
        ind.set(qn('w:left'),str(300+300*ilvl)); ind.set(qn('w:hanging'),'220')
# table cell margins small, table font 10pt
for t in d.tables:
    for row in t.rows:
        for c in row.cells:
            for p in c.paragraphs:
                for r in p.runs: r.font.size=docx.shared.Pt(10)
d.save(sys.argv[2])
