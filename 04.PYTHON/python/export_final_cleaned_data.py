
import pandas as pd
import os
from db_connect import connection

output_folder = "final_cleaned_data"
os.makedirs(output_folder, exist_ok=True)

cursor = connection.cursor(dictionary=True)

tables = [
    "cleaned_customers",
    "cleaned_shipments",
    "cleaned_assignments",
    "cleaned_couriers",
    "cleaned_delivery_costs",
    "cleaned_feedback"
]

for table in tables:
    print(f"\nExporting {table}")

    cursor.execute(f"SELECT * FROM {table}")
    data = cursor.fetchall()

    df = pd.DataFrame(data)

    file_path = os.path.join(output_folder, f"{table}.csv")
    df.to_csv(file_path, index=False, encoding="utf-8-sig")

    print("Rows:", len(df))
    print("Saved:", file_path)

cursor.close()
connection.close()

print("\nFINAL CLEANED DATA EXPORT COMPLETED")
