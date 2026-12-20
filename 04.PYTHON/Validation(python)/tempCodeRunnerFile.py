import pandas as pd

df = pd.read_csv("cleaned_data/feature_engineered_shipments.csv")

print("\nMISSING VALUES BY COLUMN")
print(df.isnull().sum())