import pandas as pd
from db_connect import connection
import os
output_folder = "BQ_Results"
os.makedirs(output_folder, exist_ok=True)
cursor = connection.cursor(dictionary=True)
print("\nCLEANED DATA BUSINESS QUESTIONS")

# BQ 1 - DELIVERY STATUS ANALYSIS
print("\nBQ 1 - DELIVERY STATUS ANALYSIS")
cursor.execute("""
    SELECT
        delivery_status,
        COUNT(*) AS total_shipments
    FROM cleaned_shipments
    GROUP BY delivery_status
""")
df = pd.DataFrame(cursor.fetchall())
print(df.to_string(index=False))
df.to_csv(os.path.join(output_folder, "BQ1_Delivery_Status.csv"), index=False)

# BQ 2 - LATE DELIVERY ANALYSIS
print("\nBQ 2 - LATE DELIVERY ANALYSIS")
cursor.execute("""
    SELECT
        COUNT(*) AS total_delivered,
        SUM(delivery_performance = 'Late') AS late_shipments,
        ROUND(
            SUM(delivery_performance = 'Late') * 100.0 / COUNT(*),
            2
        ) AS late_percentage
    FROM cleaned_shipments
    WHERE delivery_performance IN ('Late', 'On Time', 'Early')
""")
df = pd.DataFrame(cursor.fetchall())
print(df.to_string(index=False))
df.to_csv(os.path.join(output_folder, "BQ2_Late_Delivery.csv"), index=False)

# BQ 3 - DESTINATION ANALYSIS
print("\nBQ 3 - DESTINATION ANALYSIS")
cursor.execute("""
    SELECT
        destination_city,
        COUNT(*) AS total_shipments
    FROM cleaned_shipments
    GROUP BY destination_city
    ORDER BY total_shipments DESC
""")
df = pd.DataFrame(cursor.fetchall())
print(df.to_string(index=False))
df.to_csv(os.path.join(output_folder, "BQ3_Destination_Analysis.csv"), index=False)

# BQ 4 - COURIER PERFORMANCE
print("\nBQ 4 - COURIER PERFORMANCE")
cursor.execute("""
    SELECT
        c.courier_name,
        COUNT(*) AS total_shipments,
        SUM(s.delivery_performance = 'On Time') AS on_time_shipments,
        ROUND(SUM(s.delivery_performance = 'On Time') * 100.0 / COUNT(*), 2) AS on_time_percentage
    FROM cleaned_assignments a
    JOIN cleaned_couriers c
        ON a.courier_id = c.courier_id
    JOIN cleaned_shipments s
        ON a.shipment_id = s.shipment_id
    WHERE s.delivery_performance IN ('Late', 'On Time', 'Early')
    GROUP BY c.courier_name
    ORDER BY on_time_percentage DESC
""")
df = pd.DataFrame(cursor.fetchall())
print(df.to_string(index=False))
df.to_csv(os.path.join(output_folder, "BQ4_Courier_Performance.csv"), index=False)

# BQ 5 - SHIPPING MODE PERFORMANCE
print("\nBQ 5 - SHIPPING MODE PERFORMANCE")
cursor.execute("""
    SELECT
        shipping_mode,
        ROUND(AVG(delivery_days), 2) AS avg_delivery_days
    FROM cleaned_shipments
    WHERE delivery_days IS NOT NULL
    GROUP BY shipping_mode
    ORDER BY avg_delivery_days
""")
df = pd.DataFrame(cursor.fetchall())
print(df.to_string(index=False))
df.to_csv(os.path.join(output_folder, "BQ5_Shipping_Mode.csv"), index=False)

# BQ 6 - ROUTE COST ANALYSIS
print("\nBQ 6 - ROUTE COST ANALYSIS")
cursor.execute("""
    SELECT
        s.origin_city,
        s.destination_city,
        ROUND(AVG(c.total_cost), 2) AS avg_delivery_cost
    FROM cleaned_shipments s
    JOIN cleaned_delivery_costs c
        ON s.shipment_id = c.shipment_id
    GROUP BY s.origin_city, s.destination_city
    ORDER BY avg_delivery_cost DESC
    LIMIT 10
""")
df = pd.DataFrame(cursor.fetchall())
print(df.to_string(index=False))
df.to_csv(os.path.join(output_folder, "BQ6_Route_Cost.csv"), index=False)

# BQ 7 - CUSTOMER COMPLAINT ANALYSIS
print("\nBQ 7 - CUSTOMER COMPLAINT ANALYSIS")
cursor.execute("""
    SELECT
        complaint_type,
        COUNT(*) AS total_complaints
    FROM cleaned_feedback
    WHERE complaint_type != 'No Complaint'
    GROUP BY complaint_type
    ORDER BY total_complaints DESC
""")
df = pd.DataFrame(cursor.fetchall())
print(df.to_string(index=False))
df.to_csv(os.path.join(output_folder, "BQ7_Customer_Complaints.csv"), index=False)

# BQ 8 - CUSTOMER RATING ANALYSIS
print("\nBQ 8 - CUSTOMER RATING ANALYSIS")
cursor.execute("""
    SELECT
        CASE
            WHEN s.delivery_performance IN ('On Time', 'Early')
                THEN 'On Time'
            WHEN s.delivery_performance = 'Late'
                THEN 'Delayed'
        END AS delivery_performance,
        COUNT(f.rating) AS total_feedback,
        ROUND(AVG(f.rating), 2) AS average_rating
    FROM cleaned_shipments s
    JOIN cleaned_feedback f
        ON s.shipment_id = f.shipment_id
    WHERE s.delivery_performance IN ('On Time', 'Early', 'Late')
    GROUP BY 1
""")
# df = pd.DataFrame(cursor.fetchall())
# print(df.to_string(index=False))
# df.to_csv(os.path.join(output_folder, "BQ8_Customer_Ratings.csv"), index=False)
# cursor.close()
# connection.close()
# print("\nALL 8 BQ CSV FILES EXPORTED SUCCESSFULLY")
