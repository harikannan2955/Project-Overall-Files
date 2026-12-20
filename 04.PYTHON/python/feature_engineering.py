import pandas as pd
import numpy as np
import os
from data_cleaning import shipments, costs

# 1. DELIVERY DURATION
print("\nDELIVERY DURATION")
shipments["delivery_days"] = (shipments["actual_delivery_date"] - shipments["pickup_date"]).dt.days
shipments.loc[shipments["delivery_days"] < 0, "delivery_days"] = np.nan
print(shipments[["shipment_id", "delivery_days"]].head(10))

# 2. DELIVERY DELAY
print("\nDELIVERY DELAY")
shipments["delivery_delay_days"] = (shipments["actual_delivery_date"] - shipments["promised_delivery_date"]).dt.days
print(shipments[["shipment_id", "delivery_delay_days"]].head(10))


# DELIVERY PERFORMANCE
print("\nDELIVERY PERFORMANCE")

shipments.loc[shipments["delivery_days"] < 0, "delivery_days"] = float("nan")

shipments["delivery_delay_days"] = (
    shipments["actual_delivery_date"] - shipments["promised_delivery_date"]
).dt.days

shipments["delivery_performance"] = "Not Delivered"

valid_delivery = (
    (shipments["delivery_status"] == "Delivered")
    & shipments["actual_delivery_date"].notna()
    & shipments["pickup_date"].notna()
    & shipments["promised_delivery_date"].notna()
    & (shipments["actual_delivery_date"] >= shipments["pickup_date"])
)

invalid_delivery = (
    (shipments["delivery_status"] == "Delivered")
    & shipments["actual_delivery_date"].notna()
    & ~valid_delivery
)

shipments.loc[invalid_delivery, "delivery_performance"] = "Invalid Date"

shipments.loc[
    valid_delivery & (shipments["delivery_delay_days"] < 0),
    "delivery_performance"
] = "Early"

shipments.loc[
    valid_delivery & (shipments["delivery_delay_days"] == 0),
    "delivery_performance"
] = "On Time"

shipments.loc[
    valid_delivery & (shipments["delivery_delay_days"] > 0),
    "delivery_performance"
] = "Late"


# DELIVERY DATE VALIDATION
print("\nDELIVERY DATE VALIDATION")

shipments["delivery_date_validation"] = "Not Available"

shipments.loc[valid_delivery, "delivery_date_validation"] = "Valid"

shipments.loc[
    invalid_delivery,
    "delivery_date_validation"
] = "Invalid - Check Source Date"

print(shipments["delivery_performance"].value_counts())
print(shipments["delivery_date_validation"].value_counts())


# 5. COST FEATURE ENGINEERING
print("\nCOST FEATURE ENGINEERING")
cost_columns = ["transport_cost", "fuel_cost", "handling_cost"]

# Check missing cost components
costs["cost_components_missing"] = costs[cost_columns].isnull().any(axis=1)

# Calculate total cost
costs["calculated_total_cost"] = costs[cost_columns].sum(axis=1, min_count=3)

# Check valid total cost
valid_total = (costs["total_cost"].notna() & (costs["total_cost"] > 0) & ~costs["cost_components_missing"])

# Calculate cost percentages
costs["transport_cost_percentage"] = (costs["transport_cost"] / costs["total_cost"] * 100
).where(valid_total)

costs["fuel_cost_percentage"] = (costs["fuel_cost"] / costs["total_cost"] * 100
).where(valid_total)

costs["handling_cost_percentage"] = (costs["handling_cost"] / costs["total_cost"] * 100
).where(valid_total)

# Calculate cost difference
costs["cost_difference"] = (costs["total_cost"] - costs["calculated_total_cost"])

print(costs[
    ["shipment_id", "transport_cost_percentage",
     "fuel_cost_percentage", "handling_cost_percentage",
     "calculated_total_cost", "cost_difference"]
].head(10).round(2))

# 6. FINAL FEATURE VALIDATION
print("\nFINAL FEATURE VALIDATION")

print("\nDELIVERY PERFORMANCE")
print(shipments["delivery_performance"].value_counts())

print("\nPERFORMANCE AND DATE VALIDATION CHECK")
print(pd.crosstab(
    shipments["delivery_performance"],
    shipments["delivery_date_validation"],
    margins=True
))

print("\nMISSING DELIVERY DAYS:")
print(shipments["delivery_days"].isnull().sum())

print("\nMISSING DELIVERY DELAY:")
print(shipments["delivery_delay_days"].isnull().sum())

print("\nINVALID DELIVERY DATES:")
print(invalid_delivery.sum())

print("\nMISSING COST COMPONENTS:")
print(costs["cost_components_missing"].sum())

print("\nCOST MISMATCHES:")
mismatch = (costs["cost_difference"].abs() > 0.01) & costs["calculated_total_cost"].notna()
print("Total Mismatches:", mismatch.sum())

# 7. FINAL ROW COUNTS
print("\nFINAL ROW COUNTS")
print("Shipments:", len(shipments))
print("Delivery Costs:", len(costs))

# # 8. SAVE FEATURE ENGINEERED DATA
# print("\nSAVING FEATURE ENGINEERED DATA")
# folder = "cleaned_data"
# shipments.to_csv(os.path.join(folder, "feature_engineered_shipments.csv"),index=False)
# costs.to_csv(os.path.join(folder, "feature_engineered_costs.csv"),index=False)
# print("Feature engineered files saved successfully!")
# print("\nFEATURE ENGINEERING COMPLETED")

