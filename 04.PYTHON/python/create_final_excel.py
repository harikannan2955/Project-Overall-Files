
import pandas as pd
import os

folder = "final_cleaned_data"

output_file = "SwiftShip_Logistics_Final_Analysis.xlsx"

files = {
    "Customers": "cleaned_customers.csv",
    "Shipments": "cleaned_shipments.csv",
    "Assignments": "cleaned_assignments.csv",
    "Couriers": "cleaned_couriers.csv",
    "Delivery Costs": "cleaned_delivery_costs.csv",
    "Feedback": "cleaned_feedback.csv"
}

with pd.ExcelWriter(output_file, engine="openpyxl") as writer:

    for sheet_name, file_name in files.items():

        path = os.path.join(folder, file_name)
        df = pd.read_csv(path)

        df.to_excel(
            writer,
            sheet_name=sheet_name,
            index=False
        )

        print(sheet_name, ":", len(df), "rows exported")

print("\nFINAL EXCEL FILE CREATED SUCCESSFULLY")
