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

# 3.3 TASK 3 – EDA
sr(pl[275], "3.3 TASK 3 – EXPLORATORY DATA ANALYSIS (EDA)", bold=True, size_pt=14)
sr(pl[276], (
    "The third task involved analyzing the dataset to discover useful insights and identify "
    "relationships among different features. Various statistical and visual techniques were "
    "applied to understand the distribution of data, detect outliers, and identify correlations "
    "between features and the target variable Customer Status."
))
sr(pl[277], (
    "Charts such as histograms, box plots, correlation heatmaps, and bar graphs were generated "
    "using Matplotlib and Seaborn. The distribution of customer status (Stayed: 4,720 / "
    "Churned: 1,869 / Joined: 454) was visualized to understand class imbalance."
))
sr(pl[278], "Activities Performed:", bold=True)
sr(pl[279], "Generated histograms for all numerical features.")
sr(pl[280], "Visualized customer behavior by age and status.")
sr(pl[281], "Created correlation heatmap for numerical columns.")
sr(pl[282], "Analyzed outliers using box plots grouped by Customer Status.")
sr(pl[283], "Examined Customer Status distribution by Gender and Marital Status.")
sr(pl[284], "Outcome:", bold=True)
sr(pl[285], (
    "The analysis revealed that tenure, contract type, monthly charges, and internet service "
    "type are strongly correlated with customer churn. Churned customers tend to have higher "
    "monthly charges and shorter tenure."
))

# Image: customer status distribution
replace_img(pl[286], r"E:\kashyap\SATVA\churn_work\final_images\fig_status_dist.png", width_in=5.0)

# clear tables 6 and 7 (empty tables in original)
for ti in [6, 7]:
    t = doc.tables[ti]
    for row in t.rows:
        for cell in row.cells:
            cell.text = ""

sr(pl[289], "Figure 3.11   Distribution of Customer Status", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)

# Image: correlation heatmap
replace_img(pl[293], r"E:\kashyap\SATVA\churn_work\final_images\fig_corr_heatmap.png", width_in=6.0)
sr(pl[294], "Figure 3.4   Correlation Heatmap of Numerical Features", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)

# 3.4 TASK 4 – FEATURE ENGINEERING (replaces ML model development)
sr(pl[296], "3.4 TASK 4 – FEATURE ENGINEERING AND ENCODING", bold=True, size_pt=14)
sr(pl[297], (
    "After completing EDA, the dataset was prepared for machine learning through feature "
    "engineering and encoding. Categorical variables were converted to numerical format "
    "using Label Encoding and One-Hot Encoding. Numerical features were scaled using MinMaxScaler."
))
sr(pl[298], (
    "Gender was label-encoded (Female=0, Male=1). Binary Yes/No columns (Paperless Billing, "
    "Unlimited Data, Streaming Movies, Streaming Music, Streaming TV, Premium Tech Support, "
    "Device Protection Plan, Online Backup, Online Security, Multiple Lines, Married) were "
    "encoded as 0/1. Payment Method, Contract, Internet Type, Offer, and City were one-hot encoded."
))
sr(pl[299], "Numerical columns scaled with MinMaxScaler:", bold=True)
sr(pl[300], "Age, Number of Dependents, Number of Referrals, Tenure in Months")
sr(pl[301], "Avg Monthly Long Distance Charges, Avg Monthly GB Download")
sr(pl[302], "Monthly Charge, Total Charges, Total Extra Data Charges, Total Long Distance Charges, Total Revenue")
sr(pl[303], "Activities Performed:", bold=True)
sr(pl[304], "Applied Label Encoding to Gender and binary columns.")
sr(pl[305], "Applied LabelEncoder to Customer_Status (target variable).")
sr(pl[306], "Applied pd.get_dummies() for multi-class categorical columns.")
sr(pl[307], "Applied MinMaxScaler to 11 numerical columns.")
sr(pl[308], "Outcome:", bold=True)
sr(pl[309], "A fully numerical, scaled dataset was prepared for model training.")

# 3.4.1 → now shows all_hist image (replaces class diagram)
sr(pl[311], "3.4.1 NUMERICAL FEATURE DISTRIBUTIONS", bold=True, size_pt=13)
replace_img(pl[311], r"E:\kashyap\SATVA\churn_work\final_images\fig_all_hist.png", width_in=6.0)

# clear spacer paragraphs 312-327
for i in range(312, 328):
    sr(pl[i], "")

sr(pl[328], "Figure 3.2   Distribution of All Numerical Features", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
sr(pl[329], "")
sr(pl[330], (
    "Explanation: The histogram grid shows the distribution of all 11 numerical features in the "
    "telecom churn dataset. Most features such as Age and Tenure in Months show relatively uniform "
    "distributions, while Total Charges and Total Revenue are right-skewed, indicating a concentration "
    "of lower-value customers with a long tail of high-value customers."
))

# 3.4.2 → customer behavior by age (replaces ER diagram)
sr(pl[331], "")
for i in range(332, 336): sr(pl[i], "")
sr(pl[336], "3.4.2 CUSTOMER BEHAVIOR BY AGE", bold=True, size_pt=13)
replace_img(pl[336], r"E:\kashyap\SATVA\churn_work\final_images\fig_customer_behavior.png", width_in=5.5)

# clear ER diagram paragraph (337 had 3 drawings)
for d in pl[337]._element.findall('.//' + qn('w:drawing')): d.getparent().remove(d)
for d in pl[337]._element.findall('.//' + qn('w:pict')): d.getparent().remove(d)
sr(pl[337], "")

sr(pl[338], "Figure 3.3   Customer Behavior by Age and Status", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
sr(pl[339], (
    "Explanation: The histogram compares the age distribution of customers who Stayed (black), "
    "Churned (red), and Joined (blue). Churned customers are distributed across all age groups "
    "with a slight concentration in middle-age ranges, while Joined customers tend to be younger."
))
sr(pl[340], "")

# 3.4.3 → box plots (replaces activity diagram)
replace_img(pl[341], r"E:\kashyap\SATVA\churn_work\final_images\fig_boxplots.png", width_in=6.0)
sr(pl[342], "")
sr(pl[343], "Figure 3.5   Box Plots – Outlier Analysis by Customer Status", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
sr(pl[344], "")
sr(pl[345], (
    "Explanation: The box plot grid shows the distribution of 11 numerical features grouped by "
    "Customer Status (Churned, Joined, Stayed). Churned customers show notably higher Monthly "
    "Charge and Total Revenue values, while Joined customers have shorter Tenure in Months, "
    "confirming these as key churn indicators."
))

# clear spacer paragraphs 346-377
for i in range(346, 378): sr(pl[i], "")

# 3.4.4 → married/gender bar charts (replaces use case diagram)
sr(pl[378], "Figure 3.6   Customer Status vs Married", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
sr(pl[379], "")
sr(pl[380], "")
sr(pl[381], (
    "Explanation: The bar chart shows the count of customers by marital status across the three "
    "Customer Status categories. Married customers are more likely to Stay, while unmarried "
    "customers show a higher proportion of Churn, suggesting marital status is a relevant predictor."
))

# replace image at 382 with married bar chart
replace_img(pl[382], r"E:\kashyap\SATVA\churn_work\final_images\fig_married.png", width_in=5.0)
sr(pl[383], "Figure 3.7   Customer Status vs Gender", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)

print("Chapter 3 EDA/feature done")
doc.save(r"E:\kashyap\SATVA\churn_work\wip.docx")
