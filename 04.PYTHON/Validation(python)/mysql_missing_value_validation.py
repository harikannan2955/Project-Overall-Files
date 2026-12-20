import sys
import os

sys.path.append(os.path.abspath("python"))

from db_connect import connection

cursor = connection.cursor()

print("\nMYSQL MISSING VALUE VALIDATION")

columns = {
    "customers": ["customer_id"],
    "shipments": ["shipment_id", "customer_id", "pickup_date"],
    "shipment_assignments": ["assignment_id", "shipment_id", "courier_id"],
    "couriers": ["courier_id"],
    "delivery_costs": ["cost_id", "shipment_id"],
    "feedback": ["feedback_id", "shipment_id"]
}

for table, fields in columns.items():

    print(f"\n{table}")

    for col in fields:
        cursor.execute(
            f"SELECT COUNT(*) FROM {table} WHERE {col} IS NULL"
        )

        missing = cursor.fetchone()[0]
        print(f"{col}: {missing}")

print("\nMYSQL MISSING VALUE VALIDATION COMPLETED")

cursor.close()