from docx import Document
doc = Document(r"D:\DOWNLOAD\semi.docx")
for i in [3,4,31,32,58,59,60,61,72,73,74,77,78,79,80,81,82,83,128,129,130,131,144,145,146,147,148,165,171,246,330,339,345,381,437,438,441,467,502,505,507,509,511,518,530]:
    print(f"\n===[{i}]===")
    print(repr(doc.paragraphs[i].text))
