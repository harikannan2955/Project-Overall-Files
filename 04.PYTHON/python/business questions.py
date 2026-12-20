import pandas as pd
from db_connect import connection
import os
cursor = connection.cursor(dictionary=True)
bq_folder = "BQ1"
os.makedirs(bq_folder, exist_ok=True)

# 1. DELIVERY STATUS ANALYSIS
print("\n1. DELIVERY STATUS ANALYSIS")
cursor.execute("""
    SELECT
        delivery_status,
        COUNT(*) AS total_shipments
    FROM shipments
    GROUP BY delivery_status
    ORDER BY total_shipments DESC;
""")
df_q1 = pd.DataFrame(cursor.fetchall())
print(df_q1)

# 2. LATE DELIVERY ANALYSIS
print("\n2. LATE DELIVERY ANALYSIS")
cursor.execute("""
    SELECT
        COUNT(*) AS total_delivered,
        SUM(CASE
            WHEN actual_delivery_date > promised_delivery_date
            THEN 1 ELSE 0
        END) AS late_shipments,
        ROUND(
            SUM(CASE
                WHEN actual_delivery_date > promised_delivery_date
                THEN 1 ELSE 0
            END) * 100.0 / COUNT(*), 2
        ) AS late_percentage
    FROM shipments
    WHERE delivery_status = 'Delivered'
      AND actual_delivery_date IS NOT NULL
      AND promised_delivery_date IS NOT NULL;
""")
df_q2 = pd.DataFrame(cursor.fetchall())
print(df_q2)

# 3. DESTINATION SHIPMENT AND DELAY ANALYSIS
print("\n3. DESTINATION ANALYSIS")
cursor.execute("""
    SELECT
        destination_city,
        COUNT(*) AS total_shipments,
        SUM(CASE
            WHEN delivery_status = 'Delivered'
             AND actual_delivery_date IS NOT NULL
             AND promised_delivery_date IS NOT NULL
             AND actual_delivery_date > promised_delivery_date
            THEN 1 ELSE 0
        END) AS late_shipments
    FROM shipments
    GROUP BY destination_city
    ORDER BY late_shipments DESC;
""")
df_q3 = pd.DataFrame(cursor.fetchall())
print(df_q3)

# 4. COURIER ON-TIME DELIVERY PERFORMANCE
print("\n4. COURIER PERFORMANCE")
cursor.execute("""
    SELECT
        c.courier_name,
        COUNT(DISTINCT s.shipment_id) AS total_shipments,
        COUNT(DISTINCT CASE
            WHEN s.actual_delivery_date <= s.promised_delivery_date
            THEN s.shipment_id
        END) AS on_time_shipments,
        ROUND(
            COUNT(DISTINCT CASE
                WHEN s.actual_delivery_date <= s.promised_delivery_date
                THEN s.shipment_id
            END) * 100.0 /
            COUNT(DISTINCT s.shipment_id), 2
        ) AS on_time_percentage
    FROM shipment_assignments sa
    JOIN couriers c
        ON sa.courier_id = c.courier_id
    JOIN shipments s
        ON sa.shipment_id = s.shipment_id
    WHERE s.delivery_status = 'Delivered'
      AND s.actual_delivery_date IS NOT NULL
      AND s.promised_delivery_date IS NOT NULL
    GROUP BY c.courier_id, c.courier_name
    ORDER BY on_time_percentage DESC;
""")
df_q4 = pd.DataFrame(cursor.fetchall())
print(df_q4)

# 5. SHIPPING MODE ON-TIME PERFORMANCE
print("\n5. SHIPPING MODE PERFORMANCE")
cursor.execute("""
    SELECT
        shipping_mode,
        COUNT(DISTINCT shipment_id) AS total_shipments,
        COUNT(DISTINCT CASE
            WHEN actual_delivery_date <= promised_delivery_date
            THEN shipment_id
        END) AS on_time_shipments,
        ROUND(
            COUNT(DISTINCT CASE
                WHEN actual_delivery_date <= promised_delivery_date
                THEN shipment_id
            END) * 100.0 /
            COUNT(DISTINCT shipment_id), 2
        ) AS on_time_percentage
    FROM shipments
    WHERE delivery_status = 'Delivered'
      AND actual_delivery_date IS NOT NULL
      AND promised_delivery_date IS NOT NULL
    GROUP BY shipping_mode
    ORDER BY on_time_percentage DESC;
""")
df_q5 = pd.DataFrame(cursor.fetchall())
print(df_q5)

# 6. AVERAGE DELIVERY DURATION BY SHIPPING MODE
print("\n6. AVERAGE DELIVERY DURATION")
cursor.execute("""
    SELECT
        shipping_mode,
        COUNT(DISTINCT shipment_id) AS total_shipments,
        ROUND(
            AVG(DATEDIFF(actual_delivery_date, pickup_date)), 2
        ) AS average_delivery_days
    FROM shipments
    WHERE delivery_status = 'Delivered'
      AND pickup_date IS NOT NULL
      AND actual_delivery_date IS NOT NULL
      AND actual_delivery_date >= pickup_date
    GROUP BY shipping_mode
    ORDER BY average_delivery_days ASC;
""")
df_q6 = pd.DataFrame(cursor.fetchall())
print(df_q6)

# 7. AVERAGE DELIVERY COST BY ROUTE
print("\n7. AVERAGE DELIVERY COST BY ROUTE")
cursor.execute("""
    SELECT
        s.origin_city,
        s.destination_city,
        COUNT(DISTINCT s.shipment_id) AS total_shipments,
        ROUND(AVG(d.total_cost), 2) AS average_cost
    FROM shipments s
    JOIN delivery_costs d
        ON s.shipment_id = d.shipment_id
    GROUP BY s.origin_city, s.destination_city
    ORDER BY average_cost DESC
    LIMIT 10;
""")
df_q7 = pd.DataFrame(cursor.fetchall())
print(df_q7)

# 8. COST COMPONENT ANALYSIS
print("\n8. COST COMPONENT ANALYSIS")
cursor.execute("""
    SELECT
        'Transport' AS cost_component,
        ROUND(SUM(transport_cost), 2) AS total_cost
    FROM delivery_costs
    UNION ALL
    SELECT
        'Fuel' AS cost_component,
        ROUND(SUM(fuel_cost), 2) AS total_cost
    FROM delivery_costs
    UNION ALL
    SELECT
        'Handling' AS cost_component,
        ROUND(SUM(handling_cost), 2) AS total_cost
    FROM delivery_costs;
""")
df_q8 = pd.DataFrame(cursor.fetchall())
print(df_q8)

# 9. COMPLAINT ANALYSIS BY DELIVERY STATUS
print("\n9. COMPLAINT ANALYSIS")
cursor.execute("""
    SELECT
        f.complaint_type,
        s.delivery_status,
        COUNT(DISTINCT f.feedback_id) AS total_complaints
    FROM feedback f
    JOIN shipments s
        ON f.shipment_id = s.shipment_id
    WHERE f.complaint_type IS NOT NULL
      AND f.complaint_type <> ''
      AND f.complaint_type <> 'No Complaint'
    GROUP BY
        f.complaint_type,
        s.delivery_status
    ORDER BY total_complaints DESC;
""")
df_q9 = pd.DataFrame(cursor.fetchall())
print(df_q9)

# 10. CUSTOMER RATING ANALYSIS
print("\n10. CUSTOMER RATING ANALYSIS")
cursor.execute("""
    SELECT
        CASE
            WHEN s.actual_delivery_date <= s.promised_delivery_date
            THEN 'On-Time'
            ELSE 'Delayed'
        END AS delivery_performance,
        COUNT(f.feedback_id) AS total_feedback,
        ROUND(AVG(f.rating), 2) AS average_rating
    FROM shipments s
    JOIN feedback f
        ON s.shipment_id = f.shipment_id
    WHERE s.delivery_status = 'Delivered'
      AND s.actual_delivery_date IS NOT NULL
      AND s.promised_delivery_date IS NOT NULL
      AND f.rating IS NOT NULL
    GROUP BY delivery_performance
    ORDER BY average_rating DESC;
""")
df_q10 = pd.DataFrame(cursor.fetchall())
print(df_q10)

# 10A. TOTAL CUSTOMER FEEDBACK
print("\n10A. TOTAL CUSTOMER FEEDBACK")
cursor.execute("""
    SELECT
        COUNT(feedback_id) AS total_feedback
    FROM feedback;
""")
df_q10A = pd.DataFrame(cursor.fetchall())
print(df_q10A)

# 11. MONTHLY SHIPMENT ANALYSIS
print("\n11. MONTHLY SHIPMENT ANALYSIS")
cursor.execute("""
    SELECT
        DATE_FORMAT(pickup_date, '%Y-%m') AS shipment_month,
        COUNT(DISTINCT shipment_id) AS total_shipments
    FROM shipments
    WHERE pickup_date IS NOT NULL
    GROUP BY DATE_FORMAT(pickup_date, '%Y-%m')
    ORDER BY shipment_month;
""")
df_q11 = pd.DataFrame(cursor.fetchall())
print(df_q11)


# # 12. SAVE ALL BQ RESULTS
# print("\n12. SAVING ALL BQ RESULTS")
# df_q1.to_csv(os.path.join(bq_folder, "sql_delivery_status.csv"), index=False)
# df_q2.to_csv(os.path.join(bq_folder, "sql_late_delivery.csv"), index=False)
# df_q3.to_csv(os.path.join(bq_folder, "sql_destination_analysis.csv"), index=False)
# df_q4.to_csv(os.path.join(bq_folder, "sql_courier_performance.csv"), index=False)
# df_q5.to_csv(os.path.join(bq_folder, "sql_shipping_mode_performance.csv"), index=False)
# df_q6.to_csv(os.path.join(bq_folder, "sql_delivery_duration.csv"), index=False)
# df_q7.to_csv(os.path.join(bq_folder, "sql_route_cost.csv"), index=False)
# df_q8.to_csv(os.path.join(bq_folder, "sql_cost_components.csv"), index=False)
# df_q9.to_csv(os.path.join(bq_folder, "sql_complaints.csv"), index=False)
# df_q10.to_csv(os.path.join(bq_folder, "sql_customer_ratings.csv"), index=False)
df_q10A.to_csv(os.path.join(bq_folder, "sql_total_feedback.csv"),index=False)
# df_q11.to_csv(os.path.join(bq_folder, "sql_monthly_shipments.csv"), index=False)

# # 13. CLOSE DATABASE CONNECTION
# cursor.close()
# connection.close()
# print("\nALL 11 BUSINESS ANALYSES COMPLETED")
# print("ALL BQ RESULTS SAVED SUCCESSFULLY")
