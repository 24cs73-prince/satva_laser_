from docx import Document
from docx.oxml.ns import qn
doc = Document(r"D:\DOWNLOAD\semi.docx")
pl = doc.paragraphs
for i in range(310, 384):
    p = pl[i]
    xml = p._element.xml
    d = len(p._element.findall('.//'+qn('w:drawing')))
    shapes = xml.count('<wps:') + xml.count('<wpg:') + xml.count('<v:')
    pict = xml.count('<w:pict')
    txt = p.text.strip()
    if d or shapes or pict or txt or len(xml)>400:
        print(f"[{i}] draw={d} shapes={shapes} pict={pict} xmllen={len(xml)} '{txt[:40]}'")
