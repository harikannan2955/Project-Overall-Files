
import os
import pandas as pd

folder = "cleaned_data"

print("\nSAVED DATA QUALITY VALIDATION")

# Load cleaned datasets
customers = pd.read_csv(os.path.join(folder, "cleaned_customers.csv"))
shipments = pd.read_csv(os.path.join(folder, "cleaned_shipments.csv"))
assignments = pd.read_csv(os.path.join(folder, "cleaned_assignments.csv"))
couriers = pd.read_csv(os.path.join(folder, "cleaned_couriers.csv"))
costs = pd.read_csv(os.path.join(folder, "cleaned_costs.csv"))
feedback = pd.read_csv(os.path.join(folder, "cleaned_feedback.csv"))

# Primary Key Validation
print("\nPRIMARY KEY VALIDATION")

primary_keys = {
    "Customers": (customers, "customer_id"),
    "Shipments": (shipments, "shipment_id"),
    "Assignments": (assignments, "assignment_id"),
    "Couriers": (couriers, "courier_id"),
    "Delivery Costs": (costs, "cost_id"),
    "Feedback": (feedback, "feedback_id")
}

for name, (df, column) in primary_keys.items():
    print(f"\n{name}")
    print("Missing IDs:", df[column].isna().sum())
    print("Duplicate IDs:", df[column].duplicated().sum())

# Foreign Key Validation
print("\nFOREIGN KEY VALIDATION")

relationships = [
    ("Shipments -> Customers", shipments, "customer_id", customers, "customer_id"),
    ("Assignments -> Shipments", assignments, "shipment_id", shipments, "shipment_id"),
    ("Assignments -> Couriers", assignments, "courier_id", couriers, "courier_id"),
    ("Costs -> Shipments", costs, "shipment_id", shipments, "shipment_id"),
    ("Feedback -> Shipments", feedback, "shipment_id", shipments, "shipment_id")
]

for name, child, child_col, parent, parent_col in relationships:
    invalid = (
        child[child_col].notna()
        & ~child[child_col].isin(parent[parent_col])
    ).sum()

    print(name, "| Invalid References:", invalid)

print("\nDATA QUALITY VALIDATION COMPLETED")
