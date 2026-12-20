import pandas as pd

df = pd.read_csv("cleaned_data/cleaned_feedback.csv")

print("\nFEEDBACK COLUMNS")
print(df.columns.tolist())

print("\nDATA TYPES")
print(df.dtypes)