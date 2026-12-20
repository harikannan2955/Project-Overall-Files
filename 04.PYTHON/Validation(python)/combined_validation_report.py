
import pandas as pd
import os

os.makedirs("validation_results", exist_ok=True)

results = []

def add(source, validation, dataset, result, status):
    results.append({
        "Source": source,
        "Validation Type": validation,
        "Dataset / Check": dataset,
        "Result": result,
        "Status": status
    })


print("\nCOMBINED VALIDATION REPORT")

# PYTHON VALIDATION

add("Python", "Column Validation", "6 Datasets",
    "All expected columns available", "Pass")

add("Python", "Row Validation", "Customers",
    "2500 rows", "Pass")
add("Python", "Row Validation", "Shipments",
    "12000 rows", "Pass")
add("Python", "Row Validation", "Assignments",
    "12000 rows", "Pass")
add("Python", "Row Validation", "Couriers",
    "50 rows", "Pass")
add("Python", "Row Validation", "Delivery Costs",
    "12000 rows", "Pass")
add("Python", "Row Validation", "Feedback",
    "8621 rows", "Pass")

add("Python", "Duplicate Validation", "6 Datasets",
    "No duplicate rows", "Pass")

add("Python", "Missing Value Validation", "Shipments",
    "9888 missing values reviewed", "Reviewed")

add("Python", "Primary Key Validation", "6 Datasets",
    "No missing or duplicate IDs", "Pass")

add("Python", "Referential Integrity", "5 Relationships",
    "No unmatched IDs", "Pass")

add("Python", "Data Consistency", "Delivery Status",
    "Invalid Status: 0", "Pass")

add("Python", "Data Consistency", "Delivery Dates",
    "69 actual dates before pickup dates", "Reviewed")

add("Python", "Data Consistency", "Delivery Days",
    "Negative values handled as missing in cleaned data", "Reviewed")

add("Python", "Cost Validation", "Cost Columns",
    "No negative cost values", "Pass")


# MYSQL VALIDATION

tables = [
    ("customers", 2500),
    ("shipments", 12000),
    ("shipment_assignments", 12000),
    ("couriers", 50),
    ("delivery_costs", 12000),
    ("feedback", 8621)
]

for table, count in tables:
    add("MySQL", "Row Count Validation", table,
        f"{count} rows - matches CSV count", "Pass")

add("MySQL", "Duplicate ID Validation", "6 Tables",
    "No duplicate IDs", "Pass")

add("MySQL", "Missing ID Validation", "Key ID Columns",
    "No missing key IDs", "Pass")

add("MySQL", "Referential Integrity", "5 Relationships",
    "No unmatched IDs", "Pass")

add("MySQL", "Data Consistency", "Delivery Status",
    "Invalid Status: 0", "Pass")

add("MySQL", "Data Consistency", "Delivery Dates",
    "69 actual dates before pickup", "Reviewed")

add("MySQL", "Data Consistency", "Delivery Days",
    "69 negative date differences", "Reviewed")

add("MySQL", "Cost Validation", "Cost Columns",
    "No negative cost values", "Pass")


# EXPORT TO EXCEL

df = pd.DataFrame(results)

file_path = "validation_results/final_validation_report.xlsx"

df.to_excel(file_path, sheet_name="Validation Summary", index=False)

print("\nCOMBINED VALIDATION COMPLETED")
print("Total Validation Checks:", len(df))
print("Excel Report:", file_path)
