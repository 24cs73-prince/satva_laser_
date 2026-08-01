import nbformat, base64, os
nb = nbformat.read(r"D:\DOWNLOAD\Customer_Churn_Prediction.ipynb", as_version=4)
os.makedirs("nb_images", exist_ok=True)
mapping = []
for i, c in enumerate(nb.cells):
    if c.cell_type!="code": continue
    for j,o in enumerate(c.get("outputs",[])):
        data = o.get("data",{})
        if "image/png" in data:
            raw = data["image/png"]
            b = base64.b64decode(raw)
            fn = f"nb_images/cell{i}_{j}.png"
            with open(fn,"wb") as f: f.write(b)
            src = "".join(c.source)[:70].replace("\n"," ")
            mapping.append((i, fn, len(b), src))
for m in mapping:
    print(m)
