import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd, numpy as np

# ---- Model comparison bar chart (EXACT values from notebook cell 91) ----
models = ['Random Forest','Logistic Regression','Naive Bayes\n(Gaussian)','Decision Tree','XGBoost']
scores = [0.781179, 0.782834, 0.367735, 0.772906, 0.827301]
colors = ['#5B9BD5','#70AD47','#FFC000','#ED7D31','#C00000']
fig, ax = plt.subplots(figsize=(8.5,5))
bars = ax.bar(models, scores, color=colors, edgecolor='black', linewidth=0.8)
ax.set_ylabel('Best Cross-Validation Score', fontsize=11)
ax.set_title('Model Comparison — GridSearchCV Best Scores', fontsize=13, weight='bold')
ax.set_ylim(0,1)
for b,s in zip(bars,scores):
    ax.text(b.get_x()+b.get_width()/2, s+0.015, f'{s:.3f}', ha='center', fontsize=10, weight='bold')
plt.xticks(fontsize=9)
plt.tight_layout()
plt.savefig("final_images/fig_model_comparison.png", dpi=170, bbox_inches='tight')
plt.close()
print("model comparison saved")

# ---- Customer Status distribution (real counts) ----
df = pd.read_csv(r"C:\Users\yashn\Customer Churn Prediction Intern Project\telecom_customer_churn.csv")
vc = df['Customer Status'].value_counts()
fig, ax = plt.subplots(figsize=(7,5))
bars = ax.bar(vc.index, vc.values, color=['#4472C4','#C00000','#70AD47'], edgecolor='black')
ax.set_xlabel('Customer Status'); ax.set_ylabel('Number of Customers')
ax.set_title('Distribution of Customer Status', fontsize=13, weight='bold')
for b,v in zip(bars, vc.values):
    ax.text(b.get_x()+b.get_width()/2, v+40, str(v), ha='center', weight='bold')
plt.tight_layout()
plt.savefig("final_images/fig_status_dist.png", dpi=170, bbox_inches='tight')
plt.close()
print("status dist saved")

# ---- Prediction output vs actual (exact from notebook cells 98 & 100) ----
pred = [2,2,0,2,2]
actual = [2,2,0,2,2]
label_map = {0:'Churned',1:'Joined',2:'Stayed'}
rows = []
for i,(p,a) in enumerate(zip(pred,actual)):
    rows.append([i+1, a, label_map[a], p, label_map[p], 'Correct' if p==a else 'Wrong'])
prev = pd.DataFrame(rows, columns=['#','Actual\n(encoded)','Actual\n(label)','Predicted\n(encoded)','Predicted\n(label)','Result'])
fig, ax = plt.subplots(figsize=(9,2.2))
ax.axis('off')
tbl = ax.table(cellText=prev.values, colLabels=prev.columns, loc='center', cellLoc='center')
tbl.auto_set_font_size(False); tbl.set_fontsize(9); tbl.scale(1,1.9)
for (r,c), cell in tbl.get_celld().items():
    if r==0:
        cell.set_facecolor('#4472C4'); cell.set_text_props(color='white', weight='bold')
    elif r%2==0:
        cell.set_facecolor('#F2F2F2')
    cell.set_edgecolor('#BFBFBF')
plt.tight_layout()
plt.savefig("final_images/fig_prediction_output.png", dpi=170, bbox_inches='tight')
plt.close()
print("prediction output saved")
