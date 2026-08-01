import nbformat
crit = [4,9,18,20,29,32,35,39,42,44,47,48,54,57,64,78,84,91,94,95,98,100,102,105,106]
for label, path in [("C", r"C:\Users\yashn\Customer Churn Prediction Intern Project\Customer_Churn_Prediction.ipynb"),
                    ("D", r"D:\DOWNLOAD\Customer_Churn_Prediction.ipynb")]:
    nb = nbformat.read(path, as_version=4)
    print("="*60, label)
    for i in crit:
        c = nb.cells[i]
        outs = c.get("outputs", [])
        desc = []
        for o in outs:
            ot = o.get("output_type")
            if ot=="stream":
                desc.append("stream:"+ "".join(o.get("text",""))[:60].replace("\n"," "))
            elif ot=="error":
                desc.append("ERROR:"+o.get("ename",""))
            else:
                data=o.get("data",{})
                if "image/png" in data: desc.append("IMG")
                elif "text/html" in data: desc.append("HTML")
                elif "text/plain" in data: desc.append("txt:"+"".join(data["text/plain"])[:60].replace("\n"," "))
        print(f"  [{i}] {desc}")
