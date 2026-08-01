from docx import Document
from docx.oxml.ns import qn
doc = Document(r"D:\DOWNLOAD\semi.docx")
# Headers/footers text
for si, sec in enumerate(doc.sections):
    for name, part in [("HEADER", sec.header), ("FOOTER", sec.footer)]:
        txts = [p.text for p in part.paragraphs if p.text.strip()]
        if txts:
            print(f"Sec{si} {name}: {txts}")
# Field codes
import re
xml = doc.element.body.xml
instr = re.findall(r'<w:instrText[^>]*>([^<]*)</w:instrText>', xml)
print("\nFIELD CODES in body:", instr[:20])
# search for old project text anywhere in package
print("\nSearch 'Placement' count in body xml:", xml.count("Placement"))
print("Search 'Sparks' count in body xml:", xml.count("Sparks"))
