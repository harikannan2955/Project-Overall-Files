import pandas as pd
import os

print("\nPRIMARY KEY VALIDATION")

files = {
    "cleaned_customers.csv": ("cleaned_customers.csv", "customer_id"),
    "feature_engineered_shipments.csv": ("feature_engineered_shipments.csv", "shipment_id"),
    "cleaned_assignments.csv": ("cleaned_assignments.csv", "assignment_id"),
    "cleaned_couriers.csv": ("cleaned_couriers.csv", "courier_id"),
    "feature_engineered_costs.csv": ("feature_engineered_costs.csv", "cost_id"),
    "cleaned_feedback.csv": ("cleaned_feedback.csv", "feedback_id")
}

for name, (filename, key) in files.items():

    filepath = os.path.join("cleaned_data", filename)
    df = pd.read_csv(filepath)

    print(f"\n{name}")
    print("Missing IDs:", df[key].isnull().sum())
    print("Duplicate IDs:", df[key].duplicated().sum())

print("\nPRIMARY KEY VALIDATION COMPLETED")