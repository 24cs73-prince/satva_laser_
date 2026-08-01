import copy
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = Document(r"D:\DOWNLOAD\semi.docx")
pl = doc.paragraphs

def set_run(p, text, bold=None, size_pt=None, align=None):
    for r in p.runs:
        r.text = ""
    if not p.runs:
        p.add_run()
    r = p.runs[0]
    r.text = text
    if bold is not None:
        r.bold = bold
    if size_pt is not None:
        r.font.size = Pt(size_pt)
    if align is not None:
        p.alignment = align

# COVER
set_run(pl[3], "“Customer Churn Prediction Using Machine Learning”", bold=True, size_pt=16, align=WD_ALIGN_PARAGRAPH.CENTER)
set_run(pl[4], "(CSE306 – Summer Internship-I)")

# CERTIFICATE
set_run(pl[31], (
    'This is to certify that the report entitled “Customer Churn Prediction Using Machine Learning” '
    'is a bonafied work carried out by Patel Princekumar (24CS073) under the guidance and supervision of '
    'Prof. Hemang Thakar and Mr. Sumit Jadav for the subject Summer Internship-I (CSE306) of 5th Semester '
    'of Bachelor of Technology in Computer Science & Engineering at Chandubhai S. Patel Institute of '
    'Technology (CSPIT), Faculty of Technology & Engineering (FTE) – CHARUSAT, Gujarat.'
))

# ACKNOWLEDGEMENT
set_run(pl[59], (
    'First of all, I am thankful to Sparks To Ideas, Ahmedabad, for giving me the opportunity to undergo '
    'my summer internship in the field of Data Science and Machine Learning. I am especially grateful to '
    'my external guide, Mr. Sumit Jadav (AI/ML Developer, Sparks To Ideas), for the continuous guidance, '
    'valuable suggestions and practical knowledge which helped me to complete this project successfully.'
))

# ABSTRACT
set_run(pl[72], (
    'Customer churn is a critical business challenge for telecommunications companies, as retaining existing '
    'customers is significantly more cost-effective than acquiring new ones. The project “Customer Churn '
    'Prediction Using Machine Learning” aims to predict whether a telecom customer will churn, stay, or '
    'join based on their demographic, service, and billing attributes, using machine learning classification techniques.'
))
set_run(pl[73], (
    'During the summer internship at Sparks To Ideas, Ahmedabad, a complete data science workflow was carried '
    'out on the Telecom Customer Churn dataset containing 7,043 customer records from California (Q2 2022). '
    'The work included data collection, data cleaning, exploratory data analysis (EDA), feature engineering, '
    'label encoding, one-hot encoding, MinMax scaling, and training of five classification models: Logistic '
    'Regression, Decision Tree, Random Forest, Gaussian Naive Bayes, and XGBoost. Model performance was '
    'compared using GridSearchCV cross-validation scores.'
))
set_run(pl[74], (
    'The best performing model, XGBoost Classifier, achieved an accuracy of 80.87% on the test dataset. '
    'The analysis highlighted key factors influencing churn such as contract type, tenure, monthly charges, '
    'and internet service type. The final model can help telecom companies proactively identify at-risk '
    'customers and take targeted retention actions.'
))

# COMPANY
set_run(pl[81], 'Technology / Domain: Data Science (Machine Learning Based Classification Project)')
set_run(pl[82], (
    'Sparks To Ideas is an IT training and software development company located in Ahmedabad, Gujarat. '
    'The company provides industrial training, summer internships and professional development programs '
    'for engineering students in the latest technologies such as Data Science, Machine Learning, Artificial '
    'Intelligence, Python, Web Development and Mobile Application Development.'
))

# TABLE OF CONTENTS
toc_map = {
    91: 'Chapter 1 Introduction\t\t\t\t\t\t\t\t\t\t\t11',
    92: '1.1 Internship Objectives\t\t\t\t\t\t\t\t\t\t11',
    93: '1.2 Overview of Internship Activities\t\t\t\t\t\t\t12',
    94: 'Chapter 2 Tools and Technologies\t\t\t\t\t\t\t\t15',
    95: '2.1 Introduction to Python\t\t\t\t\t\t\t\t\t\t15',
    96: '2.2 Introduction to Jupyter Notebook\t\t\t\t\t\t\t16',
    97: '2.3 Introduction to Pandas\t\t\t\t\t\t\t\t\t\t17',
    98: '2.4 Introduction to NumPy\t\t\t\t\t\t\t\t\t\t18',
    99: '2.5 Hardware Requirements\t\t\t\t\t\t\t\t\t\t19',
    100: '2.6 Software Requirements\t\t\t\t\t\t\t\t\t\t19',
    101: 'Chapter 3 Task Description\t\t\t\t\t\t\t\t\t\t20',
    102: '3.1 Task 1 – Problem Statement & Dataset Understanding\t\t\t20',
    103: '3.2 Task 2 – Data Collection and Preprocessing\t\t\t\t\t21',
    104: '3.3 Task 3 – Exploratory Data Analysis (EDA)\t\t\t\t\t23',
    105: '3.4 Task 4 – Feature Engineering and Encoding\t\t\t\t\t26',
    106: '3.5 Task 5 – Machine Learning Model Development\t\t\t\t27',
    107: '3.6 Task 6 – Model Evaluation and Results\t\t\t\t\t\t29',
    108: '3.7 Task 7 – Prediction and Result Analysis\t\t\t\t\t30',
    109: '3.8 Task 8 – Documentation and Presentation\t\t\t\t\t31',
    110: 'Chapter 4 Learning Experiences\t\t\t\t\t\t\t\t\t32',
    111: '4.1 Knowledge Acquired / Skills Learnt\t\t\t\t\t\t\t32',
    112: '4.2 Industry Practices Adapted\t\t\t\t\t\t\t\t\t33',
    113: '4.3 Real-Time Applicability of Technologies Learnt\t\t\t\t34',
    114: 'Chapter 5 Conclusion\t\t\t\t\t\t\t\t\t\t\t36',
    115: '5.1 Future Scope\t\t\t\t\t\t\t\t\t\t\t\t37',
    116: '5.2 Limitations\t\t\t\t\t\t\t\t\t\t\t\t37',
    117: 'References\t\t\t\t\t\t\t\t\t\t\t\t\t38',
}
for idx, txt in toc_map.items():
    set_run(pl[idx], txt)
for idx in [118, 119, 120, 121]:
    set_run(pl[idx], "")

# LIST OF FIGURES
lof_table = doc.tables[1]
lof_rows = [
    ("Fig 1.1  Workflow of the Proposed System", "14"),
    ("Fig 3.1  Dataset Preview (df.head)", "21"),
    ("Fig 3.2  Distribution of All Numerical Features", "23"),
    ("Fig 3.3  Customer Behavior by Age and Status", "24"),
    ("Fig 3.4  Correlation Heatmap of Numerical Features", "25"),
    ("Fig 3.5  Box Plots – Outlier Analysis by Customer Status", "26"),
    ("Fig 3.6  Customer Status vs Married", "27"),
    ("Fig 3.7  Customer Status vs Gender", "27"),
    ("Fig 3.8  Model Accuracy Comparison (GridSearchCV)", "29"),
    ("Fig 3.9  Confusion Matrix – XGBoost Classifier", "30"),
    ("Fig 3.10 Prediction Output vs Actual Values", "31"),
    ("Fig 3.11 Distribution of Customer Status", "22"),
]
while len(lof_table.rows) < len(lof_rows) + 1:
    lof_table.add_row()
for i, (name, pg) in enumerate(lof_rows):
    row = lof_table.rows[i + 1]
    row.cells[0].text = name
    row.cells[1].text = pg
for i in range(len(lof_rows) + 1, len(lof_table.rows)):
    for c in lof_table.rows[i].cells:
        c.text = ""

# LIST OF TABLES
lot_table = doc.tables[2]
lot_rows = [
    ("Table 2.1  Hardware Requirements", "19"),
    ("Table 2.2  Software Requirements", "19"),
    ("Table 3.1  Data Dictionary of Telecom Churn Dataset", "21"),
    ("Table 3.2  Model Comparison – GridSearchCV Best Scores", "28"),
    ("Table 3.3  Classification Report – XGBoost Classifier", "30"),
]
while len(lot_table.rows) < len(lot_rows) + 1:
    lot_table.add_row()
for i, (name, pg) in enumerate(lot_rows):
    row = lot_table.rows[i + 1]
    row.cells[0].text = name
    row.cells[1].text = pg
for i in range(len(lot_rows) + 1, len(lot_table.rows)):
    for c in lot_table.rows[i].cells:
        c.text = ""

doc.save(r"E:\kashyap\SATVA\churn_work\wip.docx")
print("Part 1 done")
