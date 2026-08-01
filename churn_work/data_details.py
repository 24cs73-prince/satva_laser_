import pandas as pd
df = pd.read_csv(r"C:\Users\yashn\Customer Churn Prediction Intern Project\telecom_customer_churn.csv")
print("SHAPE:", df.shape)
print("\nCOLUMNS:")
for c in df.columns: print(" -", c)
print("\nCUSTOMER STATUS COUNTS:")
print(df['Customer Status'].value_counts())
print("\nDTYPES:")
print(df.dtypes)
