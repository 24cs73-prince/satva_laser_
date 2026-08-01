import nbformat, hashlib

for label, path in [("C-drive", r"C:\Users\yashn\Customer Churn Prediction Intern Project\Customer_Churn_Prediction.ipynb"),
                    ("D-drive", r"D:\DOWNLOAD\Customer_Churn_Prediction.ipynb")]:
    nb = nbformat.read(path, as_version=4)
    n_img = 0
    n_out = 0
    for c in nb.cells:
        if c.cell_type=="code":
            for o in c.get("outputs", []):
                n_out += 1
                data = o.get("data", {})
                if "image/png" in data: n_img += 1
    print(f"{label}: cells={len(nb.cells)} total_outputs={n_out} png_images={n_img}")
