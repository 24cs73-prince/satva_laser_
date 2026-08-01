from docx import Document
from docx.oxml.ns import qn
doc = Document(r"D:\DOWNLOAD\semi.docx")
pl = doc.paragraphs
for i in [163,269,286,293,311,337,341,352,382,397,402,422]:
    xml = pl[i]._element.xml
    has_pic = 'pic:pic' in xml or '<pic:' in xml
    has_wps = 'wps:' in xml or 'wpg:' in xml  # shapes/groups
    has_txbx = 'txbxContent' in xml
    print(f"[{i}] pic={has_pic} shapes={has_wps} textbox={has_txbx} len={len(xml)}")
