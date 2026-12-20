import pandas as pd
import os

bq_folder = "BQ_Results"
excel_file = "SwiftShip_Logistics_Final_Analysis.xlsx"

bq_files = {
    "BQ1 Delivery Status": "BQ1_Delivery_Status.csv",
    "BQ2 Late Delivery": "BQ2_Late_Delivery.csv",
    "BQ3 Destination Analysis": "BQ3_Destination_Analysis.csv",
    "BQ4 Courier Performance": "BQ4_Courier_Performance.csv",
    "BQ5 Shipping Mode": "BQ5_Shipping_Mode.csv",
    "BQ6 Route Cost": "BQ6_Route_Cost.csv",
    "BQ7 Customer Complaints": "BQ7_Customer_Complaints.csv",
    "BQ8 Customer Ratings": "BQ8_Customer_Ratings.csv"
}
with pd.ExcelWriter(
    excel_file,
    engine="openpyxl",
    mode="a",
    if_sheet_exists="replace"
) as writer:
    for sheet_name, file_name in bq_files.items():
        file_path = os.path.join(bq_folder, file_name)
        df = pd.read_csv(file_path)
        df.to_excel(writer, sheet_name=sheet_name, index=False)
        print(sheet_name, "-", len(df), "rows")
print("\nALL BQ RESULTS ADDED TO SAME EXCEL FILE!")
