import sys
import os

sys.path.append(os.path.abspath("python"))

from db_connect import connection

cursor = connection.cursor()

print("\nMYSQL REFERENTIAL INTEGRITY VALIDATION")

checks = {
    "Shipments - Customers": """
        SELECT COUNT(*) FROM shipments s
        LEFT JOIN customers c ON s.customer_id = c.customer_id
        WHERE c.customer_id IS NULL
    """,

    "Assignments - Shipments": """
        SELECT COUNT(*) FROM shipment_assignments a
        LEFT JOIN shipments s ON a.shipment_id = s.shipment_id
        WHERE s.shipment_id IS NULL
    """,

    "Assignments - Couriers": """
        SELECT COUNT(*) FROM shipment_assignments a
        LEFT JOIN couriers c ON a.courier_id = c.courier_id
        WHERE c.courier_id IS NULL
    """,

    "Delivery Costs - Shipments": """
        SELECT COUNT(*) FROM delivery_costs d
        LEFT JOIN shipments s ON d.shipment_id = s.shipment_id
        WHERE s.shipment_id IS NULL
    """,

    "Feedback - Shipments": """
        SELECT COUNT(*) FROM feedback f
        LEFT JOIN shipments s ON f.shipment_id = s.shipment_id
        WHERE s.shipment_id IS NULL
    """
}

for name, query in checks.items():
    cursor.execute(query)
    unmatched = cursor.fetchone()[0]

    print(f"\n{name}")
    print("Unmatched Records:", unmatched)

print("\nMYSQL REFERENTIAL INTEGRITY COMPLETED")

cursor.close()