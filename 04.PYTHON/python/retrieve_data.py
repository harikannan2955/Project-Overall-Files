import pandas as pd
from db_connect import connection

# 1. Create cursor
cursor = connection.cursor(dictionary=True)

# 2. Retrieve six tables

cursor.execute("SELECT * FROM customers")
customers = pd.DataFrame(cursor.fetchall())

cursor.execute("SELECT * FROM shipments")
shipments = pd.DataFrame(cursor.fetchall())

cursor.execute("SELECT * FROM shipment_assignments")
assignments = pd.DataFrame(cursor.fetchall())

cursor.execute("SELECT * FROM couriers")
couriers = pd.DataFrame(cursor.fetchall())

cursor.execute("SELECT * FROM delivery_costs")
costs = pd.DataFrame(cursor.fetchall())

cursor.execute("SELECT * FROM feedback")
feedback = pd.DataFrame(cursor.fetchall())

# 3. Display record counts
print("\nTABLE RECORD COUNTS")
print("Customers:", len(customers))
print("Couriers:", len(couriers))
print("Shipments:", len(shipments))
print("Assignments:", len(assignments))
print("Delivery Costs:", len(costs))
print("Feedback:", len(feedback))

# 4. Close cursor and connection
cursor.close()
print("\nData retrieval completed!")
