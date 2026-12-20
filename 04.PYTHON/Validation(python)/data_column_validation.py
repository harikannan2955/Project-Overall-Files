import os
import pandas as pd
folder = "cleaned_data"

print("\nSAVED DATA COLUMN VALIDATION")

expected_columns = {
    "cleaned_customers.csv": [
        "customer_id", "customer_type", "city", "state"
    ],
    "feature_engineered_shipments.csv": [
        "shipment_id", "order_id", "customer_id",
        "pickup_date", "promised_delivery_date",
        "actual_delivery_date", "origin_city",
        "destination_city", "delivery_status",
        "shipping_mode", "delivery_days",
        "delivery_delay_days", "delivery_performance",
        "delivery_date_validation"
    ],
    "cleaned_assignments.csv": [
        "assignment_id", "shipment_id", "courier_id",
        "assigned_date", "dispatch_date"
    ],
    "cleaned_couriers.csv": [
        "courier_id", "courier_name", "service_type"
    ],
    "feature_engineered_costs.csv": [
        "cost_id", "shipment_id", "transport_cost",
        "fuel_cost", "handling_cost", "total_cost",
        "cost_components_missing", "calculated_total_cost",
        "transport_cost_percentage", "fuel_cost_percentage",
        "handling_cost_percentage", "cost_difference"
    ],
    "cleaned_feedback.csv": [
        "feedback_id", "shipment_id", "rating",
        "feedback_date", "complaint_type"
    ]
}

for filename, columns in expected_columns.items():

    filepath = os.path.join(folder, filename)
    df = pd.read_csv(filepath)

    missing_columns = [
        col for col in columns if col not in df.columns
    ]

    print(f"\n{filename}")

    if missing_columns:
        print("Missing Columns:", missing_columns)
    else:
        print("All Expected Columns Available")

print("\nCOLUMN VALIDATION COMPLETED")
