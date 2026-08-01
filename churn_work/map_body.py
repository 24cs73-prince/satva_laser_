from docx import Document
from docx.oxml.ns import qn
doc = Document(r"D:\DOWNLOAD\semi.docx")
body = doc.element.body
pi = 0  # paragraph index
ti = 0  # table index
para_list = doc.paragraphs
tbl_list = doc.tables
for child in body.iterchildren():
    tag = child.tag.split('}')[-1]
    if tag == "p":
        p = para_list[pi]
        # detect image
        blips = child.findall('.//'+qn('a:blip'))
        drawings = child.findall('.//'+qn('w:drawing'))
        txt = p.text.strip()[:60]
        info = ""
        if drawings: info = f"  <IMG x{len(drawings)}>"
        if txt or info:
            print(f"P[{pi}] {p.style.name[:12]:12}{info} {txt}")
        pi += 1
    elif tag == "tbl":
        print(f"    >>> TABLE[{ti}]")
        ti += 1
    elif tag == "sectPr":
        print("    --- SECTION BREAK ---")
