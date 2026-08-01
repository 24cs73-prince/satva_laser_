import nbformat, base64, os
nb = nbformat.read(r"C:\Users\yashn\Customer Churn Prediction Intern Project\Customer_Churn_Prediction.ipynb", as_version=4)
os.makedirs("nb_images_c", exist_ok=True)
for i, c in enumerate(nb.cells):
    if c.cell_type!="code": continue
    for j,o in enumerate(c.get("outputs",[])):
        data = o.get("data",{})
        if "image/png" in data:
            b = base64.b64decode(data["image/png"])
            fn = f"nb_images_c/cell{i}_{j}.png"
            with open(fn,"wb") as f: f.write(b)
            print(i, fn, len(b), "".join(c.source)[:60].replace("\n"," "))
