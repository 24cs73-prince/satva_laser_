from docx import Document
from docx.shared import Pt
doc = Document(r"D:\DOWNLOAD\semi.docx")
from docx.enum.text import WD_ALIGN_PARAGRAPH
def descr(st):
    f = st.font
    pf = st.paragraph_format
    print(f"STYLE {st.name}: font={f.name}, size={f.size}, bold={f.bold}, align={pf.alignment}, "
          f"space_before={pf.space_before}, space_after={pf.space_after}, line={pf.line_spacing}")
for name in ["Normal","Heading 1","Heading 2","Heading 3","List Paragraph"]:
    try: descr(doc.styles[name])
    except Exception as e: print(name, "ERR", e)

# check alignment/run font of some paragraphs
print("\nPARA DETAILS:")
for i in [3,72,127,132,164,172,189,270,441]:
    p = doc.paragraphs[i]
    runs = p.runs
    rf = runs[0].font if runs else None
    print(f"[{i}] style={p.style.name} align={p.alignment} bold={rf.bold if rf else None} size={rf.size if rf else None} name={rf.name if rf else None} txt='{p.text[:30]}'")
