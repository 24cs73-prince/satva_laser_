from docx import Document
from docx.oxml.ns import qn
doc = Document(r"D:\DOWNLOAD\semi.docx")
body = doc.element.body
para_list = doc.paragraphs
pi = 0
seq = 0
for child in body.iterchildren():
    tag = child.tag.split('}')[-1]
    if tag == "p":
        p = para_list[pi]
        blips = child.findall('.//'+qn('a:blip'))
        for b in blips:
            rid = b.get(qn('r:embed'))
            part = doc.part.related_parts.get(rid)
            sz = len(part.blob) if part else 0
            fn = part.partname if part else "?"
            print(f"seq{seq} P[{pi}] rId={rid} size={sz} part={fn}  near='{para_list[pi].text.strip()[:35]}'")
            seq += 1
        pi += 1
