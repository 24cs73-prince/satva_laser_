from docx import Document
doc = Document(r"D:\DOWNLOAD\semi.docx")
for ti, t in enumerate(doc.tables):
    print(f"\n===== TABLE {ti}  rows={len(t.rows)} cols={len(t.columns)} =====")
    for r in t.rows:
        cells = [c.text.strip()[:35] for c in r.cells]
        print(" | ".join(cells))
