from docx import Document
from docx.oxml.ns import qn
doc = Document(r"D:\DOWNLOAD\semi.docx")
pl = doc.paragraphs
for i in range(308, 425):
    p = pl[i]
    d = p._element.findall('.//'+qn('w:drawing'))
    blips = p._element.findall('.//'+qn('a:blip'))
    rids = [b.get(qn('r:embed')) for b in blips]
    txt = p.text.strip()
    if txt or d:
        print(f"[{i}] style={p.style.name[:10]:10} draw={len(d)} rids={rids} '{txt[:55]}'")
