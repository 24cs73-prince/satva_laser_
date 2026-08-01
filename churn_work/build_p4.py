from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn

doc = Document(r"E:\kashyap\SATVA\churn_work\wip.docx")
pl = doc.paragraphs

def sr(p, text, bold=None, size_pt=None, align=None):
    for r in p.runs: r.text = ""
    if not p.runs: p.add_run()
    r = p.runs[0]
    r.text = text
    if bold is not None: r.bold = bold
    if size_pt is not None: r.font.size = Pt(size_pt)
    if align is not None: p.alignment = align

def replace_img(p, img_path, width_in=5.5):
    for d in p._element.findall('.//' + qn('w:drawing')): d.getparent().remove(d)
    for d in p._element.findall('.//' + qn('w:pict')): d.getparent().remove(d)
    for r in p.runs: r.text = ""
    run = p.add_run()
    run.add_picture(img_path, width=Inches(width_in))
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER

# ── CHAPTER 3 HEADING ────────────────────────────────────────────────────────
sr(pl[245], "CHAPTER 3  TASK DESCRIPTION")
sr(pl[246], (
    "During the internship at Sparks To Ideas, Ahmedabad, several practical tasks were assigned "
    "to understand the complete Data Science workflow. The tasks were designed to provide hands-on "
    "experience in solving real-world problems using Python and Machine Learning. Each task "
    'contributed to the successful development of the project "Customer Churn Prediction Using Machine Learning."'
))

# 3.1 TASK 1
sr(pl[248], "3.1 TASK 1 – UNDERSTANDING THE PROBLEM STATEMENT AND DATASET", bold=True, size_pt=14)
sr(pl[249], (
    "The first task involved understanding the project requirements and studying the telecom customer "
    "churn dataset. The objective was to identify the input features, the target variable, and the "
    "business problem being solved — predicting whether a customer will Churn, Stay, or Join."
))
sr(pl[250], (
    "The dataset contained information on 7,043 customers from a telecommunications company in "
    "California (Q2 2022). It included 38 columns covering demographics, location, tenure, "
    "subscription services, and customer status. The target variable was Customer Status with "
    "three classes: Stayed (4,720), Churned (1,869), and Joined (454)."
))
sr(pl[251], "Outcome:", bold=True)
sr(pl[252], "Understood the project objectives and business context.")
sr(pl[253], "Identified input features and the target variable (Customer Status).")
sr(pl[254], "Studied dataset structure: 7,043 rows and 38 columns.")
sr(pl[255], "Determined this as a multi-class classification problem.")

# 3.2 TASK 2
sr(pl[257], "3.2 TASK 2 – DATA COLLECTION AND PREPROCESSING", bold=True, size_pt=14)
sr(pl[258], (
    "The second task focused on preparing the dataset for machine learning. The dataset was imported "
    "into Python using the Pandas library and a working copy was created to preserve the original data. "
    "Unwanted columns were dropped: Customer ID, Total Refunds, Zip Code, Latitude, Longitude, "
    "Churn Category, and Churn Reason — reducing the dataset from 38 to 31 columns."
))
sr(pl[259], (
    "Missing values were checked using isnull().sum(). Interpolation was applied to fill numeric "
    "gaps, and rows with remaining nulls were dropped. The cleaned dataset was verified for shape "
    "and data types before proceeding to analysis."
))
sr(pl[260], "Activities Performed:", bold=True)
sr(pl[261], "Imported dataset using Pandas (pd.read_csv).")
sr(pl[262], "Created a working copy (df1 = df.copy()).")
sr(pl[263], "Dropped 7 irrelevant columns.")
sr(pl[264], "Checked missing values using isnull().sum().")
sr(pl[265], "Applied interpolation and dropna() for data cleaning.")
sr(pl[266], "Verified dataset shape and data types.")
sr(pl[267], "Outcome:", bold=True)
sr(pl[268], "A clean and structured dataset with 31 columns was obtained for further analysis and model training.")

# Image: dataset preview
replace_img(pl[269], r"E:\kashyap\SATVA\churn_work\final_images\fig_dataset_preview.png", width_in=6.0)
sr(pl[270], "Figure 3.1   Dataset Preview (df.head)", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)

# 3.2.1 DATA DICTIONARY
sr(pl[272], "3.2.1 DATA DICTIONARY", bold=True, size_pt=13)

# Rebuild data dictionary table (table[5])
dd_table = doc.tables[5]
dd_cols = [
    ("Customer ID", "Object", "Unique identifier for each customer"),
    ("Gender", "Object", "Customer gender: Male / Female"),
    ("Age", "Integer", "Age of the customer"),
    ("Married", "Object", "Marital status: Yes / No"),
    ("Number of Dependents", "Integer", "Number of dependents in household"),
    ("City", "Object", "City of residence"),
    ("Tenure in Months", "Integer", "Number of months as a customer"),
    ("Offer", "Object", "Promotional offer applied to the customer"),
    ("Phone Service", "Object", "Whether phone service is subscribed"),
    ("Internet Service", "Object", "Whether internet service is subscribed"),
    ("Internet Type", "Object", "Type of internet: Fiber Optic / Cable / DSL"),
    ("Contract", "Object", "Contract type: Month-to-Month / One Year / Two Year"),
    ("Paperless Billing", "Object", "Whether paperless billing is enabled"),
    ("Payment Method", "Object", "Payment method used by customer"),
    ("Monthly Charge", "Float", "Monthly charge amount in USD"),
    ("Total Charges", "Float", "Total charges billed to the customer"),
    ("Total Revenue", "Float", "Total revenue generated from the customer"),
    ("Customer Status", "Object", "Target variable: Stayed / Churned / Joined"),
]
# ensure enough rows
while len(dd_table.rows) < len(dd_cols) + 1:
    dd_table.add_row()
# set header
hdr = dd_table.rows[0]
hdr.cells[0].text = "Field Name"
hdr.cells[1].text = "Data Type"
hdr.cells[2].text = "Description"
for i, (fn, dt, desc) in enumerate(dd_cols):
    row = dd_table.rows[i + 1]
    row.cells[0].text = fn
    row.cells[1].text = dt
    row.cells[2].text = desc
# clear extra rows
for i in range(len(dd_cols) + 1, len(dd_table.rows)):
    for c in dd_table.rows[i].cells: c.text = ""

sr(pl[273], "Table 3.1   Data Dictionary of Telecom Churn Dataset", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)

print("Chapter 3 Task 1-2 done")
doc.save(r"E:\kashyap\SATVA\churn_work\wip.docx")
