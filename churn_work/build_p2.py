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

# ── CHAPTER 1 ────────────────────────────────────────────────────────────────
# [127] heading already correct style
sr(pl[127], "CHAPTER 1  INTRODUCTION")

# intro paragraphs [128-131]
sr(pl[128], (
    "Summer Internship-I is an integral part of the Bachelor of Technology curriculum that enables "
    "students to bridge the gap between academic learning and industrial practices. It provides an "
    "opportunity to gain practical exposure to real-world technologies, understand professional work "
    "culture, and apply theoretical concepts to solve industry-oriented problems."
))
sr(pl[129], (
    "During this internship at Sparks To Ideas, Ahmedabad, the primary focus was on the field of "
    "Data Science and Machine Learning. The internship provided practical training in Python programming, "
    "data preprocessing, exploratory data analysis (EDA), feature engineering, machine learning algorithms, "
    "model evaluation, and project development using real-world datasets."
))
sr(pl[130], (
    'As part of the internship, the project "Customer Churn Prediction Using Machine Learning" was '
    "developed. The objective was to analyze a telecom customer dataset and predict whether a customer "
    "will churn, stay, or join, based on their demographic, service, and billing attributes. The project "
    "involved data collection, preprocessing, visualization, model development, performance evaluation, "
    "and prediction using machine learning techniques."
))
sr(pl[131], (
    "The internship also helped in developing professional competencies such as analytical thinking, "
    "problem solving, teamwork, technical documentation, communication, and time management. It provided "
    "valuable exposure to industry practices and enhanced the understanding of how data-driven solutions "
    "are developed to address real-world business problems."
))

# INTERNSHIP OBJECTIVES [132-141]
sr(pl[132], "INTERNSHIP OBJECTIVES", bold=True)
sr(pl[133], "The major objectives of the internship are as follows:")
sr(pl[134], "To understand the practical implementation of Data Science and Machine Learning concepts in an industrial environment.")
sr(pl[135], "To strengthen programming skills using Python and its data science libraries.")
sr(pl[136], "To learn the complete machine learning workflow, including data collection, preprocessing, visualization, model building, evaluation, and prediction.")
sr(pl[137], "To analyze a real-world telecom customer churn dataset and identify the factors affecting customer retention.")
sr(pl[138], "To build and compare multiple machine learning classification models for churn prediction.")
sr(pl[139], "To evaluate the performance of different models using standard evaluation metrics such as Accuracy, Precision, Recall, F1-Score, and Confusion Matrix.")
sr(pl[140], "To improve professional skills including teamwork, communication, documentation, presentation, and project management.")
sr(pl[141], "To understand industrial software development practices and project execution methodologies.")

# OVERVIEW OF INTERNSHIP ACTIVITIES [143-148]
sr(pl[143], "OVERVIEW OF INTERNSHIP ACTIVITIES", bold=True)
sr(pl[144], (
    "The internship was conducted at Sparks To Ideas, Ahmedabad, from 11 May 2026 to 12 June 2026. "
    "During this period, various technical sessions and practical assignments were completed to develop "
    "a strong foundation in Data Science and Machine Learning."
))
sr(pl[145], (
    "The internship began with an introduction to the company, internship guidelines, and the overall "
    "project roadmap. The initial phase focused on revising Python programming concepts and learning "
    "essential libraries such as NumPy, Pandas, Matplotlib, Seaborn, and Scikit-learn. These libraries "
    "were extensively used for numerical computation, data manipulation, and visualization."
))
sr(pl[146], (
    "After gaining familiarity with the required tools, the telecom customer churn dataset was studied "
    "in detail. The dataset was cleaned by handling missing values, removing unwanted columns, and "
    "transforming categorical variables into numerical formats suitable for machine learning algorithms. "
    "Exploratory Data Analysis (EDA) was then performed to identify trends, distributions, correlations, "
    "and significant features affecting customer churn."
))
sr(pl[147], (
    "The next stage involved developing machine learning models using Scikit-learn and XGBoost. "
    "Logistic Regression, Decision Tree, Random Forest, Gaussian Naive Bayes, and XGBoost classifiers "
    "were implemented and trained using the processed dataset. Their performances were evaluated using "
    "GridSearchCV cross-validation, and the best-performing model was selected based on prediction "
    "accuracy and overall reliability."
))
sr(pl[148], (
    "The internship concluded with testing the prediction model using unseen customer records, "
    "documenting the complete project, preparing the internship report, and presenting the project "
    "outcomes to the mentors. Throughout the internship, practical exposure to real-world data analysis "
    "and machine learning development significantly enhanced both technical knowledge and professional skills."
))

# WORKFLOW section [162-165]
sr(pl[162], "INTERNSHIP WORKFLOW :-", bold=True)
replace_img(pl[163], r"E:\kashyap\SATVA\churn_work\final_images\fig_workflow.png", width_in=5.5)
sr(pl[164], "Fig. 1.1   Workflow of the Proposed System", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
sr(pl[165], (
    "Explanation: The workflow illustrates the complete process followed during the project, starting "
    "with data collection from the telecom customer churn dataset, followed by data preprocessing, "
    "exploratory data analysis, feature engineering and encoding, train/test split, machine learning "
    "model building and comparison using GridSearchCV, model evaluation, and final customer churn prediction."
))

print("Chapter 1 done")
doc.save(r"E:\kashyap\SATVA\churn_work\wip.docx")
