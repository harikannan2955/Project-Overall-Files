import pandas as pd

shipments = pd.read_csv("cleaned_data/feature_engineered_shipments.csv")
costs = pd.read_csv("cleaned_data/feature_engineered_costs.csv")

print("\nDATA CONSISTENCY VALIDATION")

# 1. DELIVERY STATUS
print("\n1. DELIVERY STATUS VALIDATION")
valid_status = [
    "Delivered", "In Transit", "Delayed",
    "Out For Delivery", "Cancelled"
]
print("Invalid Status:", (~shipments["delivery_status"].isin(valid_status)).sum())

# 2. DATE VALIDATION
print("\n2. DATE VALIDATION")
shipments["pickup_date"] = pd.to_datetime(shipments["pickup_date"], errors="coerce")
shipments["actual_delivery_date"] = pd.to_datetime(shipments["actual_delivery_date"], errors="coerce")

print("Invalid Pickup Dates:", shipments["pickup_date"].isna().sum())
print("Actual Before Pickup:", (
    shipments["actual_delivery_date"] < shipments["pickup_date"]
).sum())

# 3. NEGATIVE DELIVERY DAYS
print("\n3. DELIVERY DAYS VALIDATION")
print("Negative Delivery Days:", (shipments["delivery_days"] < 0).sum())

# 4. COST VALIDATION
print("\n4. COST VALIDATION")
cost_columns = ["total_cost", "transport_cost", "fuel_cost", "handling_cost"]

for col in cost_columns:
    print(f"Negative {col}:", (costs[col] < 0).sum())

print("\nDATA CONSISTENCY VALIDATION COMPLETED")

print("\nINVALID DATE RECORDS")

invalid_dates = shipments[
    shipments["actual_delivery_date"] < shipments["pickup_date"]
]

print("Total Invalid Dates:", len(invalid_dates))
print(invalid_dates[[
    "shipment_id",
    "pickup_date",
    "actual_delivery_date",
    "delivery_date_validation"
]].head(10))