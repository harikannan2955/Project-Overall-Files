import pandas as pd
from retrieve_data import customers, shipments, assignments, couriers, costs, feedback

# -----Missing Values----- #

print("\nCUSTOMERS - MISSING VALUES")
print(customers.isnull().sum())

print("\nSHIPMENTS - MISSING VALUES")
print(shipments.isnull().sum())

print("\nASSIGNMENTS - MISSING VALUES")
print(assignments.isnull().sum())

print("\nCOURIERS - MISSING VALUES")
print(couriers.isnull().sum())

print("\nDELIVERY COSTS - MISSING VALUES")
print(costs.isnull().sum())

print("\nFEEDBACK - MISSING VALUES")
print(feedback.isnull().sum())


# -----Duplicate Records----- #

print("\nCUSTOMERS - DUPLICATES")
print("Duplicate Rows:", customers.duplicated().sum())

print("\nSHIPMENTS - DUPLICATES")
print("Duplicate Rows:", shipments.duplicated().sum())

print("\nASSIGNMENTS - DUPLICATES")
print("Duplicate Rows:", assignments.duplicated().sum())

print("\nCOURIERS - DUPLICATES")
print("Duplicate Rows:", couriers.duplicated().sum())

print("\nDELIVERY COSTS - DUPLICATES")
print("Duplicate Rows:", costs.duplicated().sum())

print("\nFEEDBACK - DUPLICATES")
print("Duplicate Rows:", feedback.duplicated().sum())


# -----Duplicate ID----- #

print("\nCUSTOMERS - DUPLICATE ID")
print("Duplicate Customer IDs:", customers["customer_id"].duplicated().sum())

print("\nSHIPMENTS - DUPLICATE ID")
print("Duplicate Shipment IDs:", shipments["shipment_id"].duplicated().sum())

print("\nASSIGNMENTS - DUPLICATE ID")
print("Duplicate Assignment IDs:", assignments["assignment_id"].duplicated().sum())

print("\nCOURIERS - DUPLICATE ID")
print("Duplicate Courier IDs:", couriers["courier_id"].duplicated().sum())

print("\nDELIVERY COSTS - DUPLICATE ID")
print("Duplicate Cost IDs:", costs["cost_id"].duplicated().sum())

print("\nFEEDBACK - DUPLICATE ID")
print("Duplicate Feedback IDs:", feedback["feedback_id"].duplicated().sum())


# -----Text Value Inspection----- #

print("\nCUSTOMERS TEXT VALUES")
print(customers[["customer_type", "city", "state"]].nunique())

print("\nSHIPMENTS TEXT VALUES")
print(shipments[["origin_city", "destination_city", "delivery_status", "shipping_mode"]].nunique())

print("\nCOURIERS TEXT VALUES")
print(couriers[["courier_name", "service_type"]].nunique())

print("\nFEEDBACK TEXT VALUES")
print(feedback[["complaint_type"]].nunique())


# -----Negative Value Validation----- #

print("\nDELIVERY COSTS - NEGATIVE VALUES")
print("Transport Cost:", (costs["transport_cost"] < 0).sum())
print("Fuel Cost:", (costs["fuel_cost"] < 0).sum())
print("Handling Cost:", (costs["handling_cost"] < 0).sum())
print("Total Cost:", (costs["total_cost"] < 0).sum())


# -----Delivery Cost Calculation Validation----- #

print("\nDELIVERY COST CALCULATION VALIDATION")
calculated_total = costs[["transport_cost", "fuel_cost", "handling_cost"]].sum(axis=1, min_count=3)
print("Incorrect Total Cost Records:", (costs["total_cost"] != calculated_total).sum())


# -----Feedback Rating Validation----- #

print("\nFEEDBACK RATING VALIDATION")
print("Ratings Below 1:", (feedback["rating"] < 1).sum())
print("Ratings Above 5:", (feedback["rating"] > 5).sum())


# -----Invalid Date Validation----- #

print("\nSHIPMENTS DATE VALIDATION")
pickup_date = pd.to_datetime(shipments["pickup_date"], errors="coerce")
print("Invalid Pickup Dates:", (shipments["pickup_date"].notna() & pickup_date.isna()).sum())

promised_date = pd.to_datetime(shipments["promised_delivery_date"], errors="coerce")
print("Invalid Promised Delivery Dates:", (shipments["promised_delivery_date"].notna() & promised_date.isna()).sum())

actual_date = pd.to_datetime(shipments["actual_delivery_date"], errors="coerce")
print("Invalid Actual Delivery Dates:", (shipments["actual_delivery_date"].notna() & actual_date.isna()).sum())


print("\nPROMISED DELIVERY DATE VALIDATION")
print("Invalid Date Sequence:", (promised_date < pickup_date).sum())

print("\nACTUAL DELIVERY DATE VALIDATION")
print("Invalid Delivery Date Sequence:",(actual_date < pickup_date).sum())

print("\nASSIGNMENTS DATE VALIDATION")
assigned_date = pd.to_datetime(assignments["assigned_date"], errors="coerce")
print("Invalid Assigned Dates:", (assignments["assigned_date"].notna() & assigned_date.isna()).sum())
dispatch_date = pd.to_datetime(assignments["dispatch_date"], errors="coerce")
print("Invalid Dispatch Dates:", (assignments["dispatch_date"].notna() & dispatch_date.isna()).sum())

print("\nASSIGNMENTS DATE SEQUENCE VALIDATION")
print("Dispatch Before Assigned:", (dispatch_date < assigned_date).sum())

print("\nFEEDBACK DATE VALIDATION")
feedback_date = pd.to_datetime(feedback["feedback_date"], errors="coerce")
print("Invalid Feedback Dates:", (feedback["feedback_date"].notna() & feedback_date.isna()).sum())

print("\nSHIPMENTS MISSING DATE VALIDATION")
print("Missing Pickup Dates:", pickup_date.isna().sum())
print("Missing Promised Dates:", promised_date.isna().sum())
print("Missing Actual Delivery Dates:", actual_date.isna().sum())

print("\nASSIGNMENTS MISSING DATE VALIDATION")
print("Missing Assigned Dates:", assigned_date.isna().sum())
print("Missing Dispatch Dates:", dispatch_date.isna().sum())

print("\nFEEDBACK MISSING DATE VALIDATION")
print("Missing Feedback Dates:", feedback_date.isna().sum())


print("\nMISSING DATE VALIDATION COMPLETED")
print("1. Shipments Missing Dates - Checked")
print("2. Assignments Missing Dates - Checked")
print("3. Feedback Missing Dates - Checked")


print("\nSHIPMENTS DATE RANGE VALIDATION")
print("Earliest Pickup Date:", pickup_date.min())
print("Latest Pickup Date:", pickup_date.max())
print("Earliest Promised Date:", promised_date.min())
print("Latest Promised Date:", promised_date.max())

print("\nASSIGNMENTS DATE RANGE VALIDATION")
print("Earliest Assigned Date:", assigned_date.min())
print("Latest Assigned Date:", assigned_date.max())
print("Earliest Dispatch Date:", dispatch_date.min())
print("Latest Dispatch Date:", dispatch_date.max())

print("\nFEEDBACK DATE RANGE VALIDATION")
print("Earliest Feedback Date:", feedback_date.min())
print("Latest Feedback Date:", feedback_date.max())

print("\nSHIPMENT WEIGHT VALIDATION")
print("Negative Weight Records:", (shipments["weight"] < 0).sum())
print("Zero Weight Records:", (shipments["weight"] == 0).sum())

print("\nSHIPMENT QUANTITY VALIDATION")
print("Negative Quantity Records:", (shipments["quantity"] < 0).sum())
print("Zero Quantity Records:", (shipments["quantity"] == 0).sum())

# -----Data Type Inspection----- #

print("\nCUSTOMERS DATA TYPES")
print(customers.dtypes)

print("\nSHIPMENTS DATA TYPES")
print(shipments.dtypes)

print("\nASSIGNMENTS DATA TYPES")
print(assignments.dtypes)

print("\nCOURIERS DATA TYPES")
print(couriers.dtypes)

print("\nDELIVERY COSTS DATA TYPES")
print(costs.dtypes)

print("\nFEEDBACK DATA TYPES")
print(feedback.dtypes)


# -----Data Quality Validation Summary----- #

print("\nDATA QUALITY VALIDATION COMPLETED")
print("1. Missing Values - Checked")
print("2. Duplicate Records - Checked")
print("3. Duplicate IDs - Checked")
print("4. Text Values - Inspected")
print("5. Negative Values - Checked")
print("6. Cost Calculation - Checked")
print("7. Feedback Ratings - Checked")
print("8. Invalid Dates - Checked")
print("9. Data Types - Inspected")
