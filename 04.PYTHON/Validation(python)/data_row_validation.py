import pandas as pd
import os

print("\nSAVED DATA ROW VALIDATION")

files = {
    "cleaned_customers.csv": "cleaned_customers.csv",
    "feature_engineered_shipments.csv": "feature_engineered_shipments.csv",
    "cleaned_assignments.csv": "cleaned_assignments.csv",
    "cleaned_couriers.csv": "cleaned_couriers.csv",
    "feature_engineered_costs.csv": "feature_engineered_costs.csv",
    "cleaned_feedback.csv": "cleaned_feedback.csv"
}

for name, filename in files.items():

    filepath = os.path.join("cleaned_data", filename)

    df = pd.read_csv(filepath)

    print(f"\n{name}")
    print("Total Rows:", len(df))
    print("Total Columns:", len(df.columns))
    print("Duplicate Rows:", df.duplicated().sum())
    print("Missing Values:", df.isnull().sum().sum())

print("\nDATA ROW VALIDATION COMPLETED")

import pandas as pd

df = pd.read_csv("cleaned_data/feature_engineered_shipments.csv")

print("\nMISSING VALUES BY COLUMN")
print(df.isnull().sum())