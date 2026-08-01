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

# 3.5 TASK 5 – MODEL DEVELOPMENT
sr(pl[385], "3.5 TASK 5 – MACHINE LEARNING MODEL DEVELOPMENT", bold=True, size_pt=14)
sr(pl[386], (
    "The fifth task involved building and comparing multiple machine learning classification models "
    "to predict customer churn status. The dataset was split into training (80%) and testing (20%) "
    "sets using train_test_split with random_state=5, yielding 4,836 training samples and 967 test samples."
))
sr(pl[387], (
    "Five classification algorithms were implemented and compared using GridSearchCV with "
    "ShuffleSplit cross-validation (5 splits, 20% test size). The models and their best "
    "cross-validation scores are shown in Table 3.2."
))
sr(pl[388], (
    "XGBoost Classifier achieved the highest cross-validation score of 0.8273, outperforming "
    "all other models. It was therefore selected as the final model for customer churn prediction."
))
sr(pl[389], "Models Implemented:", bold=True)
sr(pl[390], "Random Forest Classifier — Best CV Score: 0.7812")
sr(pl[391], "Logistic Regression — Best CV Score: 0.7828")
sr(pl[392], "Gaussian Naive Bayes — Best CV Score: 0.3677")
sr(pl[393], "Decision Tree Classifier — Best CV Score: 0.7729")
sr(pl[394], "XGBoost Classifier — Best CV Score: 0.8273 (BEST)")
sr(pl[395], "Outcome:", bold=True)
sr(pl[396], "XGBoost Classifier was selected as the best model based on GridSearchCV cross-validation performance.")

# Model comparison image
replace_img(pl[397], r"E:\kashyap\SATVA\churn_work\final_images\fig_model_comparison.png", width_in=5.5)
sr(pl[398], "Figure 3.8   Model Accuracy Comparison (GridSearchCV)", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)

# Model comparison table — rebuild table[6] (was empty)
# Insert model comparison as a new table after pl[398]
# We'll repurpose the empty table[6]
mc_table = doc.tables[6]
mc_rows = [
    ("Random Forest", "n_estimators=10", "0.7812"),
    ("Logistic Regression", "C=5", "0.7828"),
    ("Naive Bayes (Gaussian)", "—", "0.3677"),
    ("Decision Tree", "criterion=gini", "0.7729"),
    ("XGBoost Classifier", "base_score=0.5", "0.8273"),
]
while len(mc_table.rows) < len(mc_rows) + 1:
    mc_table.add_row()
hdr = mc_table.rows[0]
hdr.cells[0].text = "Model"
if len(hdr.cells) > 1: hdr.cells[1].text = "Best Parameters"
if len(hdr.cells) > 2: hdr.cells[2].text = "Best CV Score"
for i, (m, p2, s) in enumerate(mc_rows):
    row = mc_table.rows[i + 1]
    row.cells[0].text = m
    if len(row.cells) > 1: row.cells[1].text = p2
    if len(row.cells) > 2: row.cells[2].text = s

# paragraphs 399-401 (spacers between figs)
for i in range(399, 402): sr(pl[i], "")
sr(pl[399], "Table 3.2   Model Comparison – GridSearchCV Best Scores", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)

# Confusion matrix image
replace_img(pl[402], r"E:\kashyap\SATVA\churn_work\final_images\fig_confusion.png", width_in=4.5)
sr(pl[403], "Figure 3.9   Confusion Matrix – XGBoost Classifier", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)

# paragraphs 404-408 (spacers)
for i in range(404, 409): sr(pl[i], "")

# 3.6 TASK 6 – MODEL EVALUATION
sr(pl[409], "3.6 TASK 6 – MODEL EVALUATION AND RESULTS", bold=True, size_pt=14)
sr(pl[410], (
    "The sixth task involved evaluating the performance of the selected XGBoost Classifier using "
    "standard classification metrics. The model was trained on the training set and evaluated on "
    "the 967-sample test set."
))
sr(pl[411], (
    "The classification report shows per-class precision, recall, and F1-score for the three "
    "customer status classes: 0=Churned, 1=Joined, 2=Stayed. The overall test accuracy was "
    "80.87% (0.8087)."
))
sr(pl[412], (
    "Class 2 (Stayed) achieved the highest F1-score of 0.87, reflecting the model's strong "
    "performance on the majority class. Class 0 (Churned) achieved F1=0.71 and Class 1 (Joined) "
    "achieved F1=0.57, indicating room for improvement on minority classes."
))
sr(pl[413], "Evaluation Metrics:", bold=True)
sr(pl[414], "Accuracy: 80.87%")
sr(pl[415], "Class 0 (Churned) — Precision: 0.77, Recall: 0.66, F1: 0.71, Support: 348")
sr(pl[416], "Class 1 (Joined) — Precision: 0.81, Recall: 0.44, F1: 0.57, Support: 50")
sr(pl[417], "Class 2 (Stayed) — Precision: 0.82, Recall: 0.93, F1: 0.87, Support: 569")
sr(pl[418], "Outcome:", bold=True)
sr(pl[419], (
    "XGBoost Classifier with 80.87% accuracy was confirmed as the best model. "
    "The confusion matrix and classification report validated its reliability for "
    "predicting customer churn status."
))

# Classification report table — repurpose table[7]
cr_table = doc.tables[7]
cr_rows = [
    ("0 (Churned)", "0.77", "0.66", "0.71", "348"),
    ("1 (Joined)", "0.81", "0.44", "0.57", "50"),
    ("2 (Stayed)", "0.82", "0.93", "0.87", "569"),
    ("Accuracy", "", "", "0.81", "967"),
    ("Macro Avg", "0.80", "0.68", "0.72", "967"),
    ("Weighted Avg", "0.81", "0.81", "0.80", "967"),
]
while len(cr_table.rows) < len(cr_rows) + 1:
    cr_table.add_row()
hdr = cr_table.rows[0]
hdr.cells[0].text = "Class"
if len(hdr.cells) > 1: hdr.cells[1].text = "Precision"
if len(hdr.cells) > 2: hdr.cells[2].text = "Recall"
if len(hdr.cells) > 3: hdr.cells[3].text = "F1-Score"
if len(hdr.cells) > 4: hdr.cells[4].text = "Support"
for i, row_data in enumerate(cr_rows):
    row = cr_table.rows[i + 1]
    for j, val in enumerate(row_data):
        if j < len(row.cells): row.cells[j].text = val

# paragraphs 420-421 (spacers)
for i in range(420, 422): sr(pl[i], "")
sr(pl[420], "Table 3.3   Classification Report – XGBoost Classifier", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)

# 3.7 TASK 7 – PREDICTION
replace_img(pl[422], r"E:\kashyap\SATVA\churn_work\final_images\fig_prediction_output.png", width_in=6.0)
sr(pl[423], "Figure 3.10   Prediction Output vs Actual Values", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)

# 3.7 heading and content
sr(pl[425], "3.7 TASK 7 – PREDICTION AND RESULT ANALYSIS", bold=True, size_pt=14)
sr(pl[426], (
    "Once the XGBoost Classifier was selected as the best-performing model, it was used to predict "
    "the customer status of new records from the test set. The model encodes predictions as: "
    "0=Churned, 1=Joined, 2=Stayed."
))
sr(pl[427], (
    "The first five predictions from the test set matched the actual values exactly: "
    "[2, 2, 0, 2, 2] vs actual [2, 2, 0, 2, 2], demonstrating the model's reliability "
    "on unseen data."
))
sr(pl[428], "Activities Performed:", bold=True)
sr(pl[429], "Trained XGBoost Classifier on X_train, y_train.")
sr(pl[430], "Generated predictions using reg.predict(X_test).")
sr(pl[431], "Compared predicted values with actual y_test values.")
sr(pl[432], "Verified accuracy using accuracy_score: 0.8087.")
sr(pl[433], "Outcome:", bold=True)
sr(pl[434], (
    "A reliable prediction model was successfully developed to assist telecom companies in "
    "identifying customers likely to churn, enabling proactive retention strategies."
))
sr(pl[435], (
    "3.8 TASK 8 – DOCUMENTATION AND PROJECT PRESENTATION\n"
    "The final task involved preparing the complete internship documentation and presenting "
    "the project to the mentors. All project phases including problem identification, dataset "
    "analysis, preprocessing, visualization, machine learning implementation, and evaluation "
    "were documented systematically. The internship report was compiled and the project findings "
    "were presented professionally."
))

print("Chapter 3 model/eval/prediction done")
doc.save(r"E:\kashyap\SATVA\churn_work\wip.docx")
