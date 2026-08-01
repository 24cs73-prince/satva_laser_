from docx import Document
from docx.oxml.ns import qn
doc = Document(r"D:\DOWNLOAD\semi.docx")
body = doc.element.body
pi = 0
para_list = doc.paragraphs
for child in body.iterchildren():
    tag = child.tag.split('}')[-1]
    if tag == "p":
        # check for sectPr inside pPr
        ppr = child.find(qn('w:pPr'))
        if ppr is not None and ppr.find(qn('w:sectPr')) is not None:
            print(f"SECTION BREAK at paragraph index {pi}: '{para_list[pi].text.strip()[:40]}'")
        pi += 1
    elif tag == "sectPr":
        print(">>> FINAL body-level sectPr")
# headers/footers
print("\nHEADER/FOOTER parts:")
for s_i, sec in enumerate(doc.sections):
    print(f" Section {s_i}: header linked={sec.header.is_linked_to_previous}, footer linked={sec.footer.is_linked_to_previous}")
    print(f"   top={sec.top_margin}, left={sec.left_margin}, page_w={sec.page_width}")
