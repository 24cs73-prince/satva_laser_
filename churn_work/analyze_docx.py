from docx import Document
from docx.shared import Pt
doc = Document(r"D:\DOWNLOAD\semi.docx")
print("TOTAL PARAGRAPHS:", len(doc.paragraphs))
print("TOTAL TABLES:", len(doc.tables))
print("SECTIONS:", len(doc.sections))
print("INLINE SHAPES (images):", len(doc.inline_shapes))
print("="*70)
# Styles used
print("\nPARAGRAPH STYLES IN USE:")
from collections import Counter
sc = Counter(p.style.name for p in doc.paragraphs)
for s,n in sc.most_common(): print(f"  {s}: {n}")
