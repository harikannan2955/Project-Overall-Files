import pandas as pd
import os

# LOAD CLEANED DATA
folder = "final_cleaned_data"

customers = pd.read_csv(os.path.join(folder, "cleaned_customers.csv"))
shipments = pd.read_csv(os.path.join(folder, "cleaned_shipments.csv"))
assignments = pd.read_csv(os.path.join(folder, "cleaned_assignments.csv"))
couriers = pd.read_csv(os.path.join(folder, "cleaned_couriers.csv"))
costs = pd.read_csv(os.path.join(folder, "cleaned_delivery_costs.csv"))
feedback = pd.read_csv(os.path.join(folder, "cleaned_feedback.csv"))

# DATE CONVERSION
shipments["pickup_date"] = pd.to_datetime(shipments["pickup_date"], errors="coerce")
shipments["promised_delivery_date"] = pd.to_datetime(
shipments["promised_delivery_date"], errors="coerce")
shipments["actual_delivery_date"] = pd.to_datetime(
shipments["actual_delivery_date"], errors="coerce")

# OUTPUT FOLDER
os.makedirs("Business_Analysis_Results", exist_ok=True)

# 1. DELIVERY STATUS ANALYSIS
print("\n1. DELIVERY STATUS ANALYSIS")
df_q1 = shipments.groupby("delivery_status").agg(
    total_shipments=("shipment_id", "nunique")
).reset_index()
print(df_q1)

# 2. LATE DELIVERY ANALYSIS
print("\n2. LATE DELIVERY ANALYSIS")
delivered = shipments[
    (shipments["delivery_status"] == "Delivered") &
    (shipments["actual_delivery_date"].notna()) &
    (shipments["promised_delivery_date"].notna())
].drop_duplicates("shipment_id")
late = delivered[
    delivered["actual_delivery_date"] >
    delivered["promised_delivery_date"]
]
total_delivered = delivered["shipment_id"].nunique()
late_shipments = late["shipment_id"].nunique()
late_percentage = round(late_shipments / total_delivered * 100, 2) if total_delivered else 0
df_q2 = pd.DataFrame({
    "total_valid_delivered": [total_delivered],
    "late_shipments": [late_shipments],
    "late_percentage": [late_percentage]})
print(df_q2)

# 3. TOP 5 DESTINATION CITIES
print("\n3. DESTINATION CITY ANALYSIS")
df_q3 = shipments.groupby("destination_city").agg(
    total_shipments=("shipment_id", "nunique")).reset_index()
df_q3 = df_q3.sort_values(
    "total_shipments", ascending=False).head(5)
print(df_q3)

# 4. COURIER PERFORMANCE
print("\n4. COURIER PERFORMANCE")
data = assignments.merge(couriers[["courier_id", "courier_name"]],on="courier_id")
data = data.merge(shipments[["shipment_id", "delivery_performance"]],on="shipment_id")
data = data.drop_duplicates(["courier_id", "shipment_id"])
data = data[data["delivery_performance"].isin(["Late", "On Time", "Early"])].copy()
data["on_time"] = (data["delivery_performance"] == "On Time").astype(int)
df_q4 = data.groupby("courier_name").agg(
    total_shipments=("shipment_id", "nunique"),
    on_time_shipments=("on_time", "sum")).reset_index()
df_q4["on_time_percentage"] = (df_q4["on_time_shipments"] /df_q4["total_shipments"] * 100).round(2)
df_q4 = df_q4.sort_values("on_time_percentage", ascending=False)
print(df_q4)

# 5. SHIPPING MODE ANALYSIS
print("\n5. SHIPPING MODE ANALYSIS")
shipments["delivery_days"] = (
    shipments["actual_delivery_date"] -
    shipments["pickup_date"]
).dt.days
valid = shipments[
    (shipments["delivery_status"] == "Delivered") &
    (shipments["delivery_days"].notna()) &
    (shipments["delivery_days"] >= 0)
].drop_duplicates("shipment_id")
df_q5 = valid.groupby("shipping_mode").agg(average_delivery_days=("delivery_days", "mean")).reset_index()
df_q5["average_delivery_days"] = (df_q5["average_delivery_days"].round(2))
df_q5 = df_q5.sort_values("average_delivery_days")
print(df_q5)

# 6. ROUTE COST ANALYSIS
print("\n6. ROUTE COST ANALYSIS")
cost_data = costs.drop_duplicates("shipment_id")
data = shipments.merge(
    cost_data[["shipment_id", "total_cost"]],
    on="shipment_id"
)
df_q6 = data.groupby(
    ["origin_city", "destination_city"]
).agg(
    average_cost=("total_cost", "mean")
).reset_index()
df_q6["average_cost"] = df_q6["average_cost"].round(2)
df_q6 = df_q6.sort_values(
    "average_cost", ascending=False
).head(5)
print(df_q6)

# 7. CUSTOMER COMPLAINT ANALYSIS
print("\n7. CUSTOMER COMPLAINT ANALYSIS")
complaints = feedback[
    feedback["complaint_type"].notna() &
    (feedback["complaint_type"] != "No Complaint")
]
df_q7 = complaints["complaint_type"].value_counts().reset_index()
df_q7.columns = [
    "complaint_type",
    "total_complaints"
]
print(df_q7)
print(
    "Total Actual Complaints:",
    df_q7["total_complaints"].sum()
)
# 8. CUSTOMER RATING ANALYSIS
print("\n8. CUSTOMER RATING ANALYSIS")
rating_column = (
    "rating" if "rating" in feedback.columns
    else "average_rating"
)
rating_data = delivered.merge(
    feedback[["shipment_id", rating_column]],
    on="shipment_id"
)
rating_data["delivery_performance"] = "On-Time"
rating_data.loc[
    rating_data["actual_delivery_date"] >
    rating_data["promised_delivery_date"],
    "delivery_performance"
] = "Delayed"
df_q8 = rating_data.groupby(
    "delivery_performance"
).agg(
    total_feedback=(rating_column, "count"),
    average_rating=(rating_column, "mean")
).reset_index()
df_q8["average_rating"] = (
    df_q8["average_rating"].round(2)
)
print(df_q8)


# SAVE RESULTS
print("\nSAVING BUSINESS ANALYSIS RESULTS")
results = [df_q1, df_q2, df_q3, df_q4,
    df_q5, df_q6, df_q7, df_q8]
names = [
    "delivery_status",
    "late_delivery",
    "destination_analysis",
    "courier_performance",
    "shipping_mode",
    "route_cost",
    "complaints",
    "customer_ratings"
]
for df, name in zip(results, names):
    df.to_csv(f"Business_Analysis_Results/{name}.csv", index=False)
print("\nALL 8 BUSINESS ANALYSIS COMPLETED")
print("ALL RESULTS SAVED SUCCESSFULLY")
