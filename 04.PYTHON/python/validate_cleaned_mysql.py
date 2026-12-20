
from db_connect import connection

cursor = connection.cursor()

print("\nCLEANED MYSQL VALIDATION")

tables = {
    "cleaned_shipments": 12000,
    "cleaned_assignments": 12000,
    "cleaned_couriers": 50,
    "cleaned_customers": 2500,
    "cleaned_delivery_costs": 12000,
    "cleaned_feedback": 8621
}

# 1. ROW COUNT VALIDATION
print("\n1. ROW COUNT VALIDATION")

for table, expected in tables.items():
    cursor.execute(f"SELECT COUNT(*) FROM {table}")
    actual = cursor.fetchone()[0]

    status = "PASS" if actual == expected else "CHECK"

    print(f"{table}: {actual} | {status}")


# 2. DUPLICATE ID VALIDATION
print("\n2. DUPLICATE ID VALIDATION")

primary_keys = {
    "cleaned_shipments": "shipment_id",
    "cleaned_assignments": "assignment_id",
    "cleaned_couriers": "courier_id",
    "cleaned_customers": "customer_id",
    "cleaned_delivery_costs": "cost_id",
    "cleaned_feedback": "feedback_id"
}

for table, key in primary_keys.items():
    cursor.execute(f"""
        SELECT COUNT(*) - COUNT(DISTINCT {key})
        FROM {table}
    """)

    duplicates = cursor.fetchone()[0]

    print(f"{table}: {duplicates} duplicates")


# 3. MISSING ID VALIDATION
print("\n3. MISSING ID VALIDATION")

for table, key in primary_keys.items():
    cursor.execute(f"""
        SELECT COUNT(*)
        FROM {table}
        WHERE {key} IS NULL
    """)

    missing = cursor.fetchone()[0]

    print(f"{table}: {missing} missing IDs")


# 4. REFERENTIAL INTEGRITY
print("\n4. REFERENTIAL INTEGRITY")

checks = [
    ("Shipments - Customers", """
        SELECT COUNT(*)
        FROM cleaned_shipments s
        LEFT JOIN cleaned_customers c
        ON s.customer_id = c.customer_id
        WHERE c.customer_id IS NULL
    """),

    ("Assignments - Shipments", """
        SELECT COUNT(*)
        FROM cleaned_assignments a
        LEFT JOIN cleaned_shipments s
        ON a.shipment_id = s.shipment_id
        WHERE s.shipment_id IS NULL
    """),

    ("Assignments - Couriers", """
        SELECT COUNT(*)
        FROM cleaned_assignments a
        LEFT JOIN cleaned_couriers c
        ON a.courier_id = c.courier_id
        WHERE c.courier_id IS NULL
    """),

    ("Costs - Shipments", """
        SELECT COUNT(*)
        FROM cleaned_delivery_costs d
        LEFT JOIN cleaned_shipments s
        ON d.shipment_id = s.shipment_id
        WHERE s.shipment_id IS NULL
    """),

    ("Feedback - Shipments", """
        SELECT COUNT(*)
        FROM cleaned_feedback f
        LEFT JOIN cleaned_shipments s
        ON f.shipment_id = s.shipment_id
        WHERE s.shipment_id IS NULL
    """)
]

for name, query in checks:
    cursor.execute(query)
    unmatched = cursor.fetchone()[0]

    print(f"{name}: {unmatched} unmatched records")


print("\nCLEANED MYSQL VALIDATION COMPLETED")

cursor.close()
