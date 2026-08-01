from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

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

# ── CHAPTER 2 HEADING ────────────────────────────────────────────────────────
sr(pl[170], "CHAPTER 2  TOOLS AND TECHNOLOGIES")
sr(pl[171], (
    "The successful development of the Customer Churn Prediction Using Machine Learning project "
    "required the use of various programming languages, software tools, libraries, and hardware "
    "resources. During the internship, these technologies were used to perform data collection, "
    "preprocessing, visualization, machine learning model development, and evaluation. Each tool "
    "played an important role in different stages of the project development lifecycle."
))

# 2.1 PYTHON (replaces MySQL)
sr(pl[172], "2.1 INTRODUCTION TO PYTHON", bold=True, size_pt=14)
sr(pl[173], (
    "Python is a high-level, interpreted, object-oriented programming language developed by Guido "
    "van Rossum. It is one of the most popular languages for Data Science and Machine Learning due "
    "to its simplicity, readability, and extensive library ecosystem."
))
sr(pl[174], (
    "Throughout the internship, Python served as the primary programming language for implementing "
    "the complete machine learning workflow — from data loading and preprocessing to model training, "
    "evaluation, and prediction."
))
sr(pl[175], "Features of Python", bold=True)
sr(pl[176], "Easy to learn and understand.")
sr(pl[177], "Open-source and platform-independent.")
sr(pl[178], "Rich collection of libraries for Data Science and Machine Learning.")
sr(pl[179], "Supports Object-Oriented and Functional Programming.")
sr(pl[180], "Large community support and extensive documentation.")
sr(pl[181], "Rapid application development and prototyping.")
sr(pl[182], "Applications of Python", bold=True)
sr(pl[183], "Data Science and Machine Learning")
sr(pl[184], "Artificial Intelligence and Deep Learning")
sr(pl[185], "Web Development (Django, Flask)")
sr(pl[186], "Automation and Scripting")
sr(pl[187], "Scientific Computing and Research")
sr(pl[188], "Natural Language Processing")

# 2.2 JUPYTER NOTEBOOK (replaces Python section)
sr(pl[189], "2.2 INTRODUCTION TO JUPYTER NOTEBOOK", bold=True, size_pt=14)
sr(pl[190], (
    "Jupyter Notebook is an open-source, web-based interactive computing environment that allows "
    "users to create and share documents containing live code, equations, visualizations, and "
    "narrative text. It supports Python and many other programming languages."
))
sr(pl[191], (
    "During the internship, Jupyter Notebook was used as the primary development environment for "
    "writing and executing Python code, visualizing data, and documenting the complete machine "
    "learning workflow step by step."
))
sr(pl[192], "Features of Jupyter Notebook", bold=True)
sr(pl[193], "Interactive code execution in cells.")
sr(pl[194], "Inline visualization of charts and graphs.")
sr(pl[195], "Supports Markdown for documentation.")
sr(pl[196], "Easy sharing and export to PDF or HTML.")
sr(pl[197], "Supports multiple kernels including Python.")
sr(pl[198], "Ideal for exploratory data analysis and prototyping.")
sr(pl[199], "Applications of Jupyter Notebook", bold=True)
sr(pl[200], "Data Science and EDA workflows.")
sr(pl[201], "Machine Learning model development.")
sr(pl[202], "Academic research and reporting.")
sr(pl[203], "Teaching and learning programming.")
sr(pl[204], "Reproducible scientific computing.")
sr(pl[205], "Collaborative data analysis.")
sr(pl[206], "")
sr(pl[207], "")

# 2.2.1 → 2.3 PANDAS
sr(pl[208], "2.3 INTRODUCTION TO PANDAS", bold=True, size_pt=14)
sr(pl[209], (
    "Pandas is an open-source Python library that provides high-performance, easy-to-use data "
    "structures and data analysis tools. It is built on top of NumPy and is one of the most "
    "widely used libraries in Data Science."
))
sr(pl[210], (
    "During the internship, Pandas was used extensively for loading the telecom customer churn "
    "dataset, inspecting its structure, handling missing values, dropping unwanted columns, "
    "encoding categorical variables, and preparing the data for machine learning."
))
sr(pl[211], "Features of Pandas", bold=True)
sr(pl[212], "DataFrame and Series data structures.")
sr(pl[213], "Powerful data cleaning and transformation tools.")
sr(pl[214], "Support for reading CSV, Excel, and SQL data.")
sr(pl[215], "Groupby, merge, and pivot operations.")
sr(pl[216], "Handling of missing values.")
sr(pl[217], "Time series functionality.")
sr(pl[218], "Applications of Pandas", bold=True)
sr(pl[219], "Data Cleaning and Preprocessing")
sr(pl[220], "Exploratory Data Analysis")
sr(pl[221], "Feature Engineering")
sr(pl[222], "Statistical Analysis")
sr(pl[223], "Data Transformation and Aggregation")
sr(pl[224], "Machine Learning Data Preparation")

# 2.2.2 → 2.4 NUMPY
sr(pl[225], "2.4 INTRODUCTION TO NUMPY", bold=True, size_pt=14)
sr(pl[226], (
    "NumPy (Numerical Python) is one of the most important Python libraries for scientific "
    "computing. It provides powerful multidimensional array objects and a collection of routines "
    "for fast operations on arrays, including mathematical, logical, shape manipulation, sorting, "
    "and statistical operations."
))
sr(pl[227], (
    "During the internship, NumPy was used to manipulate numerical data, perform mathematical "
    "calculations, handle infinite and NaN values during data cleaning, and support preprocessing "
    "transformations applied to the telecom churn dataset."
))
sr(pl[228], "Features of NumPy", bold=True)
sr(pl[229], "High-performance multidimensional arrays.")
sr(pl[230], "Fast numerical computation.")
sr(pl[231], "Mathematical and statistical functions.")
sr(pl[232], "Memory-efficient data storage.")
sr(pl[233], "Applications of NumPy", bold=True)
sr(pl[234], "Matrix Operations")
sr(pl[235], "Linear Algebra")
sr(pl[236], "Statistical Analysis")
sr(pl[237], "Scientific Computing")
sr(pl[238], "Machine Learning")
sr(pl[239], "Data Preprocessing")

# 2.3 HARDWARE REQUIREMENTS heading
sr(pl[240], "2.5 HARDWARE REQUIREMENTS", bold=True, size_pt=14)

# Hardware table (table[3]) — already correct, just update caption
sr(pl[241], "Table 2.1   Hardware Requirements", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)

# 2.4 SOFTWARE REQUIREMENTS heading
sr(pl[242], "2.6 SOFTWARE REQUIREMENTS", bold=True, size_pt=14)

# Software table (table[4]) — update content
sw_table = doc.tables[4]
sw_rows_data = [
    ("Operating System", "Windows 10 / 11"),
    ("Programming Language", "Python 3.11"),
    ("IDE / Environment", "Jupyter Notebook"),
    ("Libraries", "NumPy, Pandas, Matplotlib, Seaborn, Scikit-learn, XGBoost, Plotly"),
    ("Dataset", "telecom_customer_churn.csv (7,043 customer records)"),
]
for i, (sw, det) in enumerate(sw_rows_data):
    row = sw_table.rows[i + 1]
    row.cells[0].text = sw
    row.cells[1].text = det

sr(pl[243], "Table 2.2   Software Requirements", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)

print("Chapter 2 done")
doc.save(r"E:\kashyap\SATVA\churn_work\wip.docx")
