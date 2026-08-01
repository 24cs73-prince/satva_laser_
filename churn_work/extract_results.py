import nbformat
nb = nbformat.read(r"D:\DOWNLOAD\Customer_Churn_Prediction.ipynb", as_version=4)

def full_out(i):
    print(f"\n===== CELL {i} SOURCE =====")
    print("".join(nb.cells[i].source))
    print(f"----- CELL {i} OUTPUT -----")
    for o in nb.cells[i].get("outputs",[]):
        ot=o.get("output_type")
        if ot=="stream":
            print("".join(o.get("text","")))
        elif ot in ("execute_result","display_data"):
            data=o.get("data",{})
            if "text/plain" in data: print("".join(data["text/plain"]))
            if "text/html" in data: print("[HTML TABLE present]")
            if "image/png" in data: print("[IMG]")
        elif ot=="error":
            print("ERROR:", o.get("ename"), o.get("evalue"))

for i in [88,91,94,95,98,100,105,106]:
    full_out(i)
