import sys
import os

sys.path.append(os.path.abspath("python"))

from db_connect import connection

cursor = connection.cursor()

print("\nMYSQL DUPLICATE VALIDATION")

tables = {
    "customers": "customer_id",
    "shipments": "shipment_id",
    "shipment_assignments": "assignment_id",
    "couriers": "courier_id",
    "delivery_costs": "cost_id",
    "feedback": "feedback_id"
}

for table, key in tables.items():

    cursor.execute(f"""
        SELECT COUNT(*) - COUNT(DISTINCT {key})
        FROM {table}
    """)

    duplicates = cursor.fetchone()[0]

    print(f"\n{table}")
    print("Duplicate IDs:", duplicates)

print("\nMYSQL DUPLICATE VALIDATION COMPLETED")

cursor.close()