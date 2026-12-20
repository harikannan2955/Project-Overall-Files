import pandas as pd
from db_connect import connection
cursor = connection.cursor(dictionary=True)

# ----- Q4 ASSIGNMENT DUPLICATE CHECK ----- #
print("\nSHIPMENT ASSIGNMENT DUPLICATE CHECK")
cursor.execute("""
    SELECT
        shipment_id,
        COUNT(*) AS assignment_count
    FROM shipment_assignments
    GROUP BY shipment_id
    HAVING COUNT(*) > 1;
""")
df_duplicate = pd.DataFrame(cursor.fetchall(),columns=["shipment_id","assignment_count"])
print(df_duplicate)

# ----- Q4 COURIER ASSIGNMENT VALIDATION ----- #
print("\nCOURIER ASSIGNMENT VALIDATION")
cursor.execute("""
    SELECT
        COUNT(*) AS delivered_shipments,
        COUNT(sa.shipment_id) AS assigned_deliveries,
        COUNT(*) - COUNT(sa.shipment_id) AS unassigned_deliveries
    FROM shipments s
    LEFT JOIN shipment_assignments sa
        ON s.shipment_id = sa.shipment_id
    WHERE s.delivery_status = 'Delivered'
      AND s.actual_delivery_date IS NOT NULL
      AND s.promised_delivery_date IS NOT NULL;
""")
df_q4_check = pd.DataFrame(cursor.fetchall())
print(df_q4_check)

# ----- Q6 DELIVERY COST DUPLICATE CHECK ----- #
print("\nDELIVERY COST DUPLICATE CHECK")
cursor.execute("""
    SELECT
        shipment_id,
        COUNT(*) AS cost_count
    FROM delivery_costs
    GROUP BY shipment_id
    HAVING COUNT(*) > 1;
""")
df_q6_check = pd.DataFrame(cursor.fetchall())
print(df_q6_check)

# ----- Q7 COMPLAINT DATA VALIDATION ----- #
print("\nFEEDBACK COMPLAINT TYPE VALIDATION")
cursor.execute("""
    SELECT
        COUNT(*) AS total_feedback,
        SUM(complaint_type IS NULL) AS missing_complaints,
        SUM(complaint_type IS NOT NULL) AS available_complaints
    FROM feedback;
""")
df_q7_check = pd.DataFrame(cursor.fetchall())
print(df_q7_check)