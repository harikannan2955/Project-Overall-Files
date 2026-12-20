import pandas as pd
from db_connect import connection

print("\nCLEANED SHIPMENTS IMPORT")

# 1. READ CLEANED CSV
df = pd.read_csv("cleaned_data/feature_engineered_shipments.csv")

# 2. CONVERT DATE COLUMNS
date_columns = [
    "pickup_date",
    "promised_delivery_date",
    "actual_delivery_date"
]

for col in date_columns:
    df[col] = pd.to_datetime(
        df[col], errors="coerce"
    ).dt.strftime("%Y-%m-%d")

# 3. CREATE MYSQL TABLE
cursor = connection.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS cleaned_shipments (
        shipment_id VARCHAR(50) PRIMARY KEY,
        order_id VARCHAR(50),
        customer_id VARCHAR(50),
        pickup_date DATE,
        promised_delivery_date DATE,
        actual_delivery_date DATE,
        origin_city VARCHAR(100),
        destination_city VARCHAR(100),
        delivery_status VARCHAR(50),
        shipping_mode VARCHAR(50),
        delivery_days FLOAT,
        delivery_delay_days FLOAT,
        delivery_performance VARCHAR(50),
        delivery_date_validation VARCHAR(100)
    )
""")

# 4. PREPARE DATA
df = df.astype(object).where(pd.notna(df), None)

columns = list(df.columns)

placeholders = ", ".join(["%s"] * len(columns))
column_names = ", ".join(columns)

query = f"""
    INSERT INTO cleaned_shipments ({column_names})
    VALUES ({placeholders})
    ON DUPLICATE KEY UPDATE
    {", ".join([f"{col}=VALUES({col})"
                for col in columns if col != "shipment_id"])}
"""

# 5. INSERT DATA
data = list(df.itertuples(index=False, name=None))

cursor.executemany(query, data)
connection.commit()

# 6. VERIFY ROW COUNT
cursor.execute("SELECT COUNT(*) FROM cleaned_shipments")
count = cursor.fetchone()[0]

print("CSV Rows:", len(df))
print("MySQL Rows:", count)

print("\nCLEANED SHIPMENTS IMPORT COMPLETED")

cursor.close()


import pandas as pd
from db_connect import connection

print("\nCLEANED ASSIGNMENTS IMPORT")

df = pd.read_csv("cleaned_data/cleaned_assignments.csv")

date_columns = ["assigned_date", "dispatch_date"]

for col in date_columns:
    df[col] = pd.to_datetime(
        df[col], errors="coerce"
    ).dt.strftime("%Y-%m-%d")

cursor = connection.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS cleaned_assignments (
        assignment_id VARCHAR(50) PRIMARY KEY,
        shipment_id VARCHAR(50),
        courier_id VARCHAR(50),
        assigned_date DATE,
        dispatch_date DATE
    )
""")

df = df.astype(object).where(pd.notna(df), None)

query = """
    INSERT INTO cleaned_assignments
    (assignment_id, shipment_id, courier_id,
     assigned_date, dispatch_date)
    VALUES (%s, %s, %s, %s, %s)
    ON DUPLICATE KEY UPDATE
    shipment_id=VALUES(shipment_id),
    courier_id=VALUES(courier_id),
    assigned_date=VALUES(assigned_date),
    dispatch_date=VALUES(dispatch_date)
"""

data = list(df.itertuples(index=False, name=None))

cursor.executemany(query, data)
connection.commit()

cursor.execute("SELECT COUNT(*) FROM cleaned_assignments")
count = cursor.fetchone()[0]

print("CSV Rows:", len(df))
print("MySQL Rows:", count)
print("\nCLEANED ASSIGNMENTS IMPORT COMPLETED")

cursor.close()


import pandas as pd
from db_connect import connection

print("\nCLEANED COURIERS IMPORT")

df = pd.read_csv("cleaned_data/cleaned_couriers.csv")

cursor = connection.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS cleaned_couriers (
        courier_id VARCHAR(50) PRIMARY KEY,
        courier_name VARCHAR(100),
        service_type VARCHAR(100)
    )
""")

df = df.astype(object).where(pd.notna(df), None)

query = """
    INSERT INTO cleaned_couriers
    (courier_id, courier_name, service_type)
    VALUES (%s, %s, %s)
    ON DUPLICATE KEY UPDATE
    courier_name=VALUES(courier_name),
    service_type=VALUES(service_type)
"""

data = list(df.itertuples(index=False, name=None))

cursor.executemany(query, data)
connection.commit()

cursor.execute("SELECT COUNT(*) FROM cleaned_couriers")
count = cursor.fetchone()[0]

print("CSV Rows:", len(df))
print("MySQL Rows:", count)
print("\nCLEANED COURIERS IMPORT COMPLETED")

cursor.close()


import pandas as pd
from db_connect import connection

print("\nCLEANED CUSTOMERS IMPORT")

df = pd.read_csv("cleaned_data/cleaned_customers.csv")

cursor = connection.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS cleaned_customers (
        customer_id VARCHAR(50) PRIMARY KEY,
        customer_type VARCHAR(50),
        city VARCHAR(100),
        state VARCHAR(100)
    )
""")

df = df.astype(object).where(pd.notna(df), None)

query = """
    INSERT INTO cleaned_customers
    (customer_id, customer_type, city, state)
    VALUES (%s, %s, %s, %s)
    ON DUPLICATE KEY UPDATE
    customer_type=VALUES(customer_type),
    city=VALUES(city),
    state=VALUES(state)
"""

data = list(df.itertuples(index=False, name=None))

cursor.executemany(query, data)
connection.commit()

cursor.execute("SELECT COUNT(*) FROM cleaned_customers")
count = cursor.fetchone()[0]

print("CSV Rows:", len(df))
print("MySQL Rows:", count)
print("\nCLEANED CUSTOMERS IMPORT COMPLETED")

cursor.close()


import pandas as pd
from db_connect import connection

print("\nCLEANED DELIVERY COSTS IMPORT")

df = pd.read_csv("cleaned_data/feature_engineered_costs.csv")

cursor = connection.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS cleaned_delivery_costs (
        cost_id VARCHAR(50) PRIMARY KEY,
        shipment_id VARCHAR(50),
        transport_cost FLOAT,
        fuel_cost FLOAT,
        handling_cost FLOAT,
        total_cost FLOAT,
        cost_components_missing BOOLEAN,
        calculated_total_cost FLOAT,
        transport_cost_percentage FLOAT,
        fuel_cost_percentage FLOAT,
        handling_cost_percentage FLOAT,
        cost_difference FLOAT
    )
""")

df = df.astype(object).where(pd.notna(df), None)

columns = list(df.columns)
placeholders = ", ".join(["%s"] * len(columns))
column_names = ", ".join(columns)

query = f"""
    INSERT INTO cleaned_delivery_costs ({column_names})
    VALUES ({placeholders})
    ON DUPLICATE KEY UPDATE
    {", ".join([f"{col}=VALUES({col})"
                for col in columns if col != "cost_id"])}
"""

data = list(df.itertuples(index=False, name=None))

cursor.executemany(query, data)
connection.commit()

cursor.execute("SELECT COUNT(*) FROM cleaned_delivery_costs")
count = cursor.fetchone()[0]

print("CSV Rows:", len(df))
print("MySQL Rows:", count)
print("\nCLEANED DELIVERY COSTS IMPORT COMPLETED")

cursor.close()


import pandas as pd
from db_connect import connection

print("\nCLEANED FEEDBACK IMPORT")

df = pd.read_csv("cleaned_data/cleaned_feedback.csv")

df["feedback_date"] = pd.to_datetime(
    df["feedback_date"], errors="coerce"
).dt.strftime("%Y-%m-%d")

cursor = connection.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS cleaned_feedback (
        feedback_id VARCHAR(50) PRIMARY KEY,
        shipment_id VARCHAR(50),
        rating INT,
        feedback_date DATE,
        complaint_type VARCHAR(100)
    )
""")

df = df.astype(object).where(pd.notna(df), None)

query = """
    INSERT INTO cleaned_feedback
    (feedback_id, shipment_id, rating, feedback_date, complaint_type)
    VALUES (%s, %s, %s, %s, %s)
    ON DUPLICATE KEY UPDATE
    shipment_id=VALUES(shipment_id),
    rating=VALUES(rating),
    feedback_date=VALUES(feedback_date),
    complaint_type=VALUES(complaint_type)
"""

data = list(df.itertuples(index=False, name=None))
cursor.executemany(query, data)
connection.commit()

cursor.execute("SELECT COUNT(*) FROM cleaned_feedback")
count = cursor.fetchone()[0]
print("CSV Rows:", len(df))
print("MySQL Rows:", count)
print("\nCLEANED FEEDBACK IMPORT COMPLETED")

cursor.close()
