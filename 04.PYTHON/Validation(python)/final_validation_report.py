import pandas as pd
import os

print("\nFINAL DATA VALIDATION REPORT")

data = [
    ["Column Validation", "6 Datasets", "All Expected Columns Available", "Pass"],
    ["Row Validation", "6 Datasets", "12,000 Shipments; No Duplicate Rows", "Pass"],
    ["Missing Value Validation", "Shipments", "Expected Missing Values: 9,888", "Reviewed"],
    ["Primary Key Validation", "6 Datasets", "No Missing or Duplicate IDs", "Pass"],
    ["Referential Integrity", "5 Relationships", "No Unmatched IDs", "Pass"],
    ["Data Consistency", "Shipments and Costs", "69 Invalid Dates Identified", "Reviewed"]
]

df = pd.DataFrame(data, columns=[
    "Validation Type",
    "Dataset",
    "Validation Result",
    "Status"
])

os.makedirs("validation_results", exist_ok=True)

df.to_excel(
    "validation_results/final_validation_report.xlsx",
    index=False
)

print(df)
print("\nFINAL VALIDATION REPORT SAVED")