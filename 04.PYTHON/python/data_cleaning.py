import pandas as pd
from retrieve_data import customers, shipments, assignments, couriers, costs, feedback

# 1. DATE COLUMN CONVERSION
print("\nDATE COLUMN CONVERSION")
shipments["pickup_date"] = pd.to_datetime(shipments["pickup_date"], errors="coerce")
shipments["promised_delivery_date"] = pd.to_datetime(shipments["promised_delivery_date"], errors="coerce")
shipments["actual_delivery_date"] = pd.to_datetime(shipments["actual_delivery_date"], errors="coerce")
assignments["assigned_date"] = pd.to_datetime(assignments["assigned_date"], errors="coerce")
assignments["dispatch_date"] = pd.to_datetime(assignments["dispatch_date"], errors="coerce")
feedback["feedback_date"] = pd.to_datetime(feedback["feedback_date"], errors="coerce")
print("Date columns converted successfully!")

# 2. NUMERIC COLUMN CONVERSION
print("\nNUMERIC COLUMN CONVERSION")
cost_columns = ["transport_cost", "fuel_cost", "handling_cost", "total_cost"]
for column in cost_columns:
    costs[column] = pd.to_numeric(costs[column], errors="coerce")
feedback["rating"] = pd.to_numeric(feedback["rating"], errors="coerce")
print("Numeric columns converted successfully!")

# 3. TEXT COLUMN CLEANING
print("\nTEXT COLUMN CLEANING")
for column in ["customer_type", "city", "state"]:
    customers[column] = customers[column].str.strip().str.title()
for column in ["origin_city", "destination_city", "delivery_status", "shipping_mode"]:
    shipments[column] = shipments[column].str.strip().str.title()
couriers["courier_name"] = couriers["courier_name"].str.strip()
couriers["service_type"] = couriers["service_type"].str.strip().str.title()
feedback["complaint_type"] = feedback["complaint_type"].str.strip().str.title()
print("Text columns cleaned successfully!")

# 4. MISSING VALUES HANDLING
print("\nMISSING VALUES HANDLING")
# Shipments - Keep actual delivery date NULL for undelivered shipments
print("Actual delivery date NULL values:", shipments["actual_delivery_date"].isna().sum())
# Feedback - Replace missing complaint type
feedback["complaint_type"] = feedback["complaint_type"].fillna("No Complaint")
print("Missing values handled successfully!")

# 5. MISSING VALUES CHECK
print("\nMISSING VALUES CHECK")
for name, df in {
    "CUSTOMERS": customers,
    "SHIPMENTS": shipments,
    "ASSIGNMENTS": assignments,
    "COURIERS": couriers,
    "DELIVERY COSTS": costs,
    "FEEDBACK": feedback
}.items():
    print("\n", name)
    print(df.isnull().sum())

# 6. DUPLICATE CHECK
print("\nDUPLICATE CHECK")
for name, df in {
    "CUSTOMERS": customers,
    "SHIPMENTS": shipments,
    "ASSIGNMENTS": assignments,
    "COURIERS": couriers,
    "DELIVERY COSTS": costs,
    "FEEDBACK": feedback
}.items():
    print(name, ":", df.duplicated().sum())

# 7. FINAL ROW COUNT
print("\nFINAL CLEANED DATA ROW COUNTS")

print("Customers:", len(customers))
print("Shipments:", len(shipments))
print("Assignments:", len(assignments))
print("Couriers:", len(couriers))
print("Delivery Costs:", len(costs))
print("Feedback:", len(feedback))

# 8. ORIGINAL ASSIGNMENT CHECK
print("\nORIGINAL ASSIGNMENT CHECK")
print(assignments[assignments["assignment_id"].isin(["AS000001", "AS000011"])])

print("\nORIGINAL ASSIGNMENT COUNT")
print(len(assignments))

# 9. DELIVERY STATUS ANALYSIS
print("\nDELIVERY STATUS ANALYSIS")
print(shipments["delivery_status"].value_counts(dropna=False))

# 10. FEEDBACK COUNT BY DELIVERY STATUS
print("\nFEEDBACK COUNT BY DELIVERY STATUS")
feedback_analysis = feedback.merge(
    shipments[["shipment_id", "delivery_status"]],
    on="shipment_id",
    how="left"
)
print(feedback_analysis["delivery_status"].value_counts(dropna=False))

# 11. AVERAGE RATING BY DELIVERY STATUS
print("\nAVERAGE RATING BY DELIVERY STATUS")
print(feedback_analysis.groupby("delivery_status")["rating"].mean().round(2))

print("\nDATA CLEANING COMPLETED SUCCESSFULLY!")

print("\nSHIPMENTS COLUMN NAMES")
print(shipments.columns.tolist())

print("\nCOMPLAINT TYPE ANALYSIS")
print(feedback["complaint_type"].value_counts(dropna=False))

# Missing Complaint Type
feedback["complaint_type"] = feedback["complaint_type"].fillna("No Complaint")

print("\nCOMPLAINT TYPE AFTER CLEANING")
print(feedback["complaint_type"].value_counts(dropna=False))

# FINAL MISSING VALUES CHECK
print("\nFINAL MISSING VALUES CHECK")

for name, df in {
    "CUSTOMERS": customers,
    "SHIPMENTS": shipments,
    "ASSIGNMENTS": assignments,
    "COURIERS": couriers,
    "DELIVERY COSTS": costs,
    "FEEDBACK": feedback
}.items():
    print("\n", name)
    print(df.isnull().sum())

# 7. DUPLICATE ID VALIDATION
print("\nDUPLICATE ID VALIDATION")

id_columns = {
    "CUSTOMERS": (customers, "customer_id"),
    "SHIPMENTS": (shipments, "shipment_id"),
    "ASSIGNMENTS": (assignments, "assignment_id"),
    "COURIERS": (couriers, "courier_id"),
    "DELIVERY COSTS": (costs, "cost_id"),
    "FEEDBACK": (feedback, "feedback_id")
}
for name, (df, column) in id_columns.items():
    print(name, ":", df[column].duplicated().sum())


# 8. DATA VALIDATION
print("\nDATA VALIDATION")

# 1. Invalid Customer IDs
print("Invalid Customer IDs:",
      (~shipments["customer_id"].isin(customers["customer_id"])).sum())

# 2. Invalid Assignment Shipment IDs
print("Invalid Assignment Shipment IDs:",
      (~assignments["shipment_id"].isin(shipments["shipment_id"])).sum())

# 3. Invalid Assignment Courier IDs
print("Invalid Assignment Courier IDs:",
      (~assignments["courier_id"].isin(couriers["courier_id"])).sum())

# 4. Invalid Cost Shipment IDs
print("Invalid Cost Shipment IDs:",
      (~costs["shipment_id"].isin(shipments["shipment_id"])).sum())

# 5. Invalid Feedback Shipment IDs
print("Invalid Feedback Shipment IDs:",
      (~feedback["shipment_id"].isin(shipments["shipment_id"])).sum())

# 6. Delivery Cost Validation
cost_check = (
    costs["transport_cost"]
    + costs["fuel_cost"]
    + costs["handling_cost"]
)

print("Incorrect Total Cost:",
      ((cost_check - costs["total_cost"]).abs() > 0.01).sum())

print("Data validation completed!")

# # 12. EXPORT CLEANED DATA
# print("\nEXPORTING CLEANED DATA")
# import os
# folder = "cleaned_data"
# os.makedirs(folder, exist_ok=True)
# customers.to_csv(folder + "/cleaned_customers.csv", index=False)
# shipments.to_csv(folder + "/cleaned_shipments.csv", index=False)
# assignments.to_csv(folder + "/cleaned_assignments.csv", index=False)
# couriers.to_csv(folder + "/cleaned_couriers.csv", index=False)
# costs.to_csv(folder + "/cleaned_delivery_costs.csv", index=False)
# feedback.to_csv(folder + "/cleaned_feedback.csv", index=False)
# print("All 6 cleaned CSV files exported successfully!")
