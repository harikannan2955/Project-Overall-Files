import sys
import os

sys.path.append(os.path.abspath("python"))

from db_connect import connection

cursor = connection.cursor()

print("\nMYSQL DATA CONSISTENCY VALIDATION")

# 1. Invalid Delivery Status
print("\n1. DELIVERY STATUS VALIDATION")

cursor.execute("""
    SELECT COUNT(*)
    FROM shipments
    WHERE delivery_status NOT IN (
        'Delivered', 'In Transit', 'Delayed',
        'Out For Delivery', 'Cancelled'
    )
""")

print("Invalid Status:", cursor.fetchone()[0])

# 2. Actual Delivery Before Pickup
print("\n2. DATE VALIDATION")

cursor.execute("""
    SELECT COUNT(*)
    FROM shipments
    WHERE actual_delivery_date < pickup_date
""")

print("Actual Before Pickup:", cursor.fetchone()[0])

# 3. Negative Delivery Days
print("\n3. DELIVERY DAYS VALIDATION")

cursor.execute("""
    SELECT COUNT(*)
    FROM shipments
    WHERE DATEDIFF(actual_delivery_date, pickup_date) < 0
""")

print("Negative Delivery Days:", cursor.fetchone()[0])

# 4. Negative Cost Values
print("\n4. COST VALIDATION")

for col in ["total_cost", "transport_cost", "fuel_cost", "handling_cost"]:

    cursor.execute(f"""
        SELECT COUNT(*)
        FROM delivery_costs
        WHERE {col} < 0
    """)

    print(f"Negative {col}:", cursor.fetchone()[0])

print("\nMYSQL DATA CONSISTENCY VALIDATION COMPLETED")

cursor.close()