from docx import Document
doc = Document(r"D:\DOWNLOAD\semi.docx")
for rid, part in doc.part.related_parts.items():
    pn = str(part.partname)
    if "media" in pn:
        ext = pn.split(".")[-1]
        name = pn.split("/")[-1]
        with open(f"embedded/{name}","wb") as f:
            f.write(part.blob)
print("done")
