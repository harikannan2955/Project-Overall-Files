import os
from data_cleaning import customers, assignments, couriers, feedback
from feature_engineering import shipments, costs

# 1. CREATE OUTPUT FOLDER
print("\nCREATE CLEANED DATA FOLDER")
folder = "cleaned_data"
os.makedirs(folder, exist_ok=True)
print("Folder created successfully!")

# 2. SAVE CUSTOMERS
print("\nSAVING CUSTOMERS")
customers.to_csv(
    os.path.join(folder, "cleaned_customers.csv"),
    index=False
)
print("Customers saved successfully!")

# 3. SAVE SHIPMENTS
print("\nSAVING SHIPMENTS")
shipments.to_csv(
    os.path.join(folder, "cleaned_shipments.csv"),
    index=False
)
print("Shipments saved successfully!")

# 4. SAVE ASSIGNMENTS
print("\nSAVING ASSIGNMENTS")
assignments.to_csv(
    os.path.join(folder, "cleaned_assignments.csv"),
    index=False
)
print("Assignments saved successfully!")

# 5. SAVE COURIERS
print("\nSAVING COURIERS")
couriers.to_csv(
    os.path.join(folder, "cleaned_couriers.csv"),
    index=False
)
print("Couriers saved successfully!")

# 6. SAVE DELIVERY COSTS
print("\nSAVING DELIVERY COSTS")
costs.to_csv(
    os.path.join(folder, "cleaned_delivery_costs.csv"),
    index=False
)
print("Delivery costs saved successfully!")

# 7. SAVE FEEDBACK
print("\nSAVING FEEDBACK")
feedback.to_csv(
    os.path.join(folder, "cleaned_feedback.csv"),
    index=False
)
print("Feedback saved successfully!")

# 8. FINAL SAVED DATA VALIDATION
print("\nFINAL SAVED DATA VALIDATION")
import pandas as pd
saved_files = {
    "Customers": "cleaned_customers.csv",
    "Shipments": "cleaned_shipments.csv",
    "Assignments": "cleaned_assignments.csv",
    "Couriers": "cleaned_couriers.csv",
    "Delivery Costs": "cleaned_delivery_costs.csv",
    "Feedback": "cleaned_feedback.csv"
}
datasets = {
    "Customers": customers,
    "Shipments": shipments,
    "Assignments": assignments,
    "Couriers": couriers,
    "Delivery Costs": costs,
    "Feedback": feedback
}
for name, df in datasets.items():
    filepath = os.path.join(folder, saved_files[name])
    saved_data = pd.read_csv(filepath)
    print(
        name,
        "| Original:", len(df),
        "| Saved:", len(saved_data)
    )
print("\nALL CLEANED DATA SAVED SUCCESSFULLY!")
