
import pandas as pd
import os

# 1. LOAD DATA
print("\nLOADING DATA")

project_folder = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
folder = os.path.join(project_folder, "cleaned_data")
# 
customers = pd.read_csv(os.path.join(folder, "cleaned_customers.csv"))
shipments = pd.read_csv(os.path.join(folder, "feature_engineered_shipments.csv"))
assignments = pd.read_csv(os.path.join(folder, "cleaned_assignments.csv"))
couriers = pd.read_csv(os.path.join(folder, "cleaned_couriers.csv"))
costs = pd.read_csv(os.path.join(folder, "feature_engineered_costs.csv"))
feedback = pd.read_csv(os.path.join(folder, "cleaned_feedback.csv"))

# Convert date columns
shipments["pickup_date"] = pd.to_datetime(shipments["pickup_date"])
shipments["promised_delivery_date"] = pd.to_datetime(shipments["promised_delivery_date"])
shipments["actual_delivery_date"] = pd.to_datetime(shipments["actual_delivery_date"])
print("All datasets loaded successfully!")

# 2. DATASET OVERVIEW
print("\nDATASET OVERVIEW")
print("Customers:", customers.shape)
print("Shipments:", shipments.shape)
print("Assignments:", assignments.shape)
print("Couriers:", couriers.shape)
print("Costs:", costs.shape)
print("Feedback:", feedback.shape)

# 3. DELIVERY PERFORMANCE ANALYSIS
print("\nDELIVERY PERFORMANCE ANALYSIS")
print(shipments["delivery_performance"].value_counts())
evaluated = shipments[shipments["delivery_performance"].isin(["Early", "On Time", "Late"])]

print("\nDELIVERY PERFORMANCE PERCENTAGE")
print(evaluated["delivery_performance"].value_counts(normalize=True) * 100)

print("\nAVERAGE DELIVERY DAYS")
print("Average:", round(shipments["delivery_days"].mean(), 2))
print("Missing:", shipments["delivery_days"].isna().sum())

print("\nAVERAGE DELAY DAYS")
print(shipments.loc[shipments["delivery_delay_days"] > 0,"delivery_delay_days"].mean())

# 4. DELIVERY STATUS ANALYSIS
print("\nDELIVERY STATUS ANALYSIS")
print(shipments["delivery_status"].value_counts())

# 5. SHIPPING MODE ANALYSIS
print("\nSHIPPING MODE ANALYSIS")

mode_analysis = shipments.groupby("shipping_mode").agg(
    total_shipments=("shipment_id", "nunique"),
    average_delivery_days=("delivery_days", "mean")
)
mode_counts = pd.crosstab(
    shipments["shipping_mode"],
    shipments["delivery_performance"]
)
mode_counts = mode_counts.reindex(
    columns=["Early", "On Time", "Late"],
    fill_value=0
)
mode_analysis["late_shipments"] = mode_counts["Late"]

mode_analysis["evaluated_shipments"] = (
    mode_counts["Early"] +
    mode_counts["On Time"] +
    mode_counts["Late"]
)
mode_analysis["late_percentage"] = (
    mode_analysis["late_shipments"] /
    mode_analysis["evaluated_shipments"] * 100
).round(2)
print(mode_analysis)

# 6. COURIER PERFORMANCE ANALYSIS
print("\nCOURIER PERFORMANCE ANALYSIS")
courier_data = assignments.merge(
    shipments[["shipment_id", "delivery_days", "delivery_performance"]],
    on="shipment_id"
)
courier_data = courier_data.merge(
    couriers[["courier_id", "courier_name"]],
    on="courier_id"
)
courier_analysis = courier_data.groupby("courier_name").agg(
    total_shipments=("shipment_id", "nunique"),
    average_delivery_days=("delivery_days", "mean")
)
courier_counts = pd.crosstab(
    courier_data["courier_name"],
    courier_data["delivery_performance"]
)
courier_counts = courier_counts.reindex(
    columns=["Early", "On Time", "Late"],
    fill_value=0
)
courier_analysis["late_shipments"] = courier_counts["Late"]
courier_analysis["evaluated_shipments"] = (
    courier_counts["Early"] +
    courier_counts["On Time"] +
    courier_counts["Late"]
)
courier_analysis["on_time_shipments"] = courier_counts["On Time"]
courier_analysis["on_time_percentage"] = (
    courier_analysis["on_time_shipments"] /
    courier_analysis["evaluated_shipments"] * 100
).round(2)
courier_analysis["late_percentage"] = (
    courier_analysis["late_shipments"] /
    courier_analysis["evaluated_shipments"] * 100
).round(2)
print(courier_analysis)

# 7. DELIVERY COST ANALYSIS
print("\nDELIVERY COST ANALYSIS")
cost_data = shipments[["shipment_id", "shipping_mode"]].merge(costs,on="shipment_id")
cost_analysis = cost_data.groupby("shipping_mode").agg(
    total_shipments=("shipment_id", "nunique"),
    average_transport_cost=("transport_cost", "mean"),
    average_fuel_cost=("fuel_cost", "mean"),
    average_handling_cost=("handling_cost", "mean"),
    average_total_cost=("total_cost", "mean"),
    total_delivery_cost=("total_cost", "sum")
)
print(cost_analysis)

# 8. CUSTOMER FEEDBACK ANALYSIS
print("\nCUSTOMER FEEDBACK ANALYSIS")

print("\nRATING DISTRIBUTION")
print(feedback["rating"].value_counts().sort_index())

print("\nAVERAGE RATING")
print(feedback["rating"].mean())

print("\nFEEDBACK BY COMPLAINT TYPE")
complaint_analysis = feedback.groupby("complaint_type").agg(
    total_feedback=("feedback_id", "count"),
    average_rating=("rating", "mean")
)
print(complaint_analysis)

# 9. DATA VALIDATION
print("\nDELIVERY DATE VALIDATION")
print(pd.crosstab(shipments["delivery_performance"],
shipments["delivery_date_validation"],margins=True))
print("\nCHECK INVALID DELIVERY DATES")
invalid_data = shipments[shipments["delivery_performance"] == "Invalid Date"]
print(invalid_data[["shipment_id","pickup_date","promised_delivery_date","actual_delivery_date"
]].to_string(index=False))
print("\nTOTAL INVALID RECORDS:", len(invalid_data))

# 10. BUSINESS SUMMARY
print("\nBUSINESS SUMMARY")
print("Total Customers:", len(customers))
print("Total Shipments:", len(shipments))
print("Total Couriers:", len(couriers))
print("Total Assignments:", len(assignments))
print("Total Feedback:", len(feedback))

print("Average Delivery Days:", round(shipments["delivery_days"].mean(), 2))
print("Total Delivery Cost:", round(costs["total_cost"].sum(), 2))
print("Average Delivery Cost:", round(costs["total_cost"].mean(), 2))
print("Average Customer Rating:", round(feedback["rating"].mean(), 2))

# 11. SAVE EDA FILES
print("\nSAVING EDA FILES")
shipments.to_csv(os.path.join(folder, "eda_shipments.csv"), index=False)
mode_analysis.to_csv(os.path.join(folder, "eda_shipping_mode.csv"))
courier_analysis.to_csv(os.path.join(folder, "eda_courier_performance.csv"))
cost_analysis.to_csv(os.path.join(folder, "eda_shipping_cost.csv"))
complaint_analysis.to_csv(os.path.join(folder, "eda_customer_feedback.csv"))
print("EDA files saved successfully!")
