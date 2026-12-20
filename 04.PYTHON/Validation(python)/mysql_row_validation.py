import sys
import os
sys.path.append(os.path.abspath("python"))
from db_connect import connection
cursor = connection.cursor()

print("\nMYSQL DATA ROW VALIDATION")

tables = [
    "customers",
    "shipments",
    "shipment_assignments",
    "couriers",
    "delivery_costs",
    "feedback"
]

for table in tables:
    cursor.execute(f"SELECT COUNT(*) FROM {table}")
    count = cursor.fetchone()[0]

    print(f"{table}: {count}")

print("\nMYSQL ROW VALIDATION COMPLETED")

cursor.close()