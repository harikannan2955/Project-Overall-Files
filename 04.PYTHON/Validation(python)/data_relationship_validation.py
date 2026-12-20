import pandas as pd

print("\nREFERENTIAL INTEGRITY VALIDATION")

customers = pd.read_csv("cleaned_data/cleaned_customers.csv")
shipments = pd.read_csv("cleaned_data/feature_engineered_shipments.csv")
assignments = pd.read_csv("cleaned_data/cleaned_assignments.csv")
couriers = pd.read_csv("cleaned_data/cleaned_couriers.csv")
costs = pd.read_csv("cleaned_data/feature_engineered_costs.csv")
feedback = pd.read_csv("cleaned_data/cleaned_feedback.csv")

checks = {
    "Shipments - Customers": (shipments, "customer_id", customers, "customer_id"),
    "Assignments - Shipments": (assignments, "shipment_id", shipments, "shipment_id"),
    "Assignments - Couriers": (assignments, "courier_id", couriers, "courier_id"),
    "Delivery Costs - Shipments": (costs, "shipment_id", shipments, "shipment_id"),
    "Feedback - Shipments": (feedback, "shipment_id", shipments, "shipment_id")
}

for name, (child, child_col, parent, parent_col) in checks.items():

    unmatched = child.loc[
        ~child[child_col].isin(parent[parent_col]),
        child_col
    ].nunique()

    print(f"\n{name}")
    print("Unmatched IDs:", unmatched)

print("\nREFERENTIAL INTEGRITY VALIDATION COMPLETED")