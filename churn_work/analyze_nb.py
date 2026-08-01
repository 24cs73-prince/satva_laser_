import nbformat, json

nb = nbformat.read(r"C:\Users\yashn\Customer Churn Prediction Intern Project\Customer_Churn_Prediction.ipynb", as_version=4)
print("TOTAL CELLS:", len(nb.cells))
print("="*80)
for i, c in enumerate(nb.cells):
    if c.cell_type == "markdown":
        txt = "".join(c.source).strip()
        print(f"\n[{i}] MARKDOWN:")
        print(txt[:600])
    elif c.cell_type == "code":
        src = "".join(c.source).strip()
        # summarize outputs
        otypes = []
        for o in c.get("outputs", []):
            ot = o.get("output_type")
            if ot == "stream":
                otypes.append("stream")
            elif ot in ("display_data","execute_result"):
                data = o.get("data", {})
                if "image/png" in data: otypes.append("IMG")
                elif "text/html" in data: otypes.append("html")
                elif "text/plain" in data: otypes.append("text")
            elif ot == "error":
                otypes.append("ERROR")
        print(f"\n[{i}] CODE  outputs={otypes}")
        print(src[:400])
