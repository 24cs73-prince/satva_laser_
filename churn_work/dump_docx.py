from docx import Document
doc = Document(r"D:\DOWNLOAD\semi.docx")
for i, p in enumerate(doc.paragraphs):
    txt = p.text.strip()
    st = p.style.name
    if txt or st.startswith("Heading"):
        marker = ""
        if st.startswith("Heading"): marker = f" <<{st}>>"
        print(f"[{i}]{marker} {txt[:130]}")
