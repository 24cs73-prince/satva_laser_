import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

df = pd.read_csv(r"C:\Users\yashn\Customer Churn Prediction Intern Project\telecom_customer_churn.csv")

# ---- A) Dataset preview (real df.head, representative columns) ----
cols = ['Customer ID','Gender','Age','Married','Number of Dependents','City',
        'Tenure in Months','Phone Service','Internet Service','Contract',
        'Monthly Charge','Total Charges','Customer Status']
prev = df[cols].head(6).copy()
# shorten Customer ID display
prev['City'] = prev['City'].astype(str).str.slice(0,12)
fig, ax = plt.subplots(figsize=(14, 2.3))
ax.axis('off')
tbl = ax.table(cellText=prev.values, colLabels=prev.columns, loc='center', cellLoc='center')
tbl.auto_set_font_size(False)
tbl.set_fontsize(8)
tbl.scale(1, 1.6)
for (r,c), cell in tbl.get_celld().items():
    if r == 0:
        cell.set_facecolor('#4472C4'); cell.set_text_props(color='white', weight='bold')
    elif r % 2 == 0:
        cell.set_facecolor('#F2F2F2')
    cell.set_edgecolor('#BFBFBF')
plt.tight_layout()
plt.savefig("final_images/fig_dataset_preview.png", dpi=170, bbox_inches='tight')
plt.close()
print("dataset preview saved")

# ---- B) Workflow flowchart (actual notebook pipeline) ----
steps = [
    "Data Collection\n(telecom_customer_churn.csv - 7,043 records)",
    "Data Preprocessing\n(drop unwanted columns, interpolate, handle nulls)",
    "Exploratory Data Analysis\n(histograms, box plots, correlation heatmap)",
    "Feature Engineering & Encoding\n(Label Encoding, One-Hot Encoding, MinMax Scaling)",
    "Train / Test Split\n(80% training  |  20% testing)",
    "Model Building & Comparison\n(RF, Logistic Regression, GaussianNB, Decision Tree, XGBoost)",
    "Model Evaluation\n(Accuracy, Confusion Matrix, Classification Report)",
    "Prediction of Customer Churn Status\n(Best Model: XGBoost - 80.86% Accuracy)"
]
fig, ax = plt.subplots(figsize=(7.2, 11))
ax.set_xlim(0, 10); ax.set_ylim(0, len(steps)*2)
ax.axis('off')
colors = ['#4472C4','#5B9BD5','#70AD47','#FFC000','#ED7D31','#C55A11','#7030A0','#C00000']
n = len(steps)
box_h = 1.15
for i, (txt, col) in enumerate(zip(steps, colors)):
    y = (n - 1 - i) * 2 + 0.5
    box = plt.Rectangle((1.2, y), 7.6, box_h, facecolor=col, edgecolor='black',
                        alpha=0.9, zorder=2, linewidth=1.2, joinstyle='round')
    ax.add_patch(box)
    ax.text(5, y + box_h/2, txt, ha='center', va='center', color='white',
            fontsize=9.5, weight='bold', zorder=3, wrap=True)
    if i < n-1:
        ax.annotate("", xy=(5, y-0.85), xytext=(5, y-0.05),
                    arrowprops=dict(arrowstyle="-|>", color='#404040', lw=2))
plt.tight_layout()
plt.savefig("final_images/fig_workflow.png", dpi=170, bbox_inches='tight')
plt.close()
print("workflow saved")
