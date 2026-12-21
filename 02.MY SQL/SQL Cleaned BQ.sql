-- 1.  How many shipments were delivered, delayed, returned or still in transit?
    SELECT
        delivery_status,
        COUNT(*) AS total_shipments
    FROM cleaned_shipments
    GROUP BY delivery_status
    ORDER BY total_shipments DESC;
-- 2.What percentage arrived after the promised delivery date?
    SELECT
        COUNT(*) AS total_delivered,
        SUM(delivery_performance = 'Late') AS late_shipments,
        ROUND(SUM(delivery_performance = 'Late') * 100.0 / COUNT(*),2) AS late_percentage
    FROM cleaned_shipments
    WHERE delivery_performance IN ('Late', 'On Time', 'Early')
-- 3.Which destination cities have the highest shipment volume?
    SELECT
		destination_city,
        COUNT(*) AS total_shipments
    FROM cleaned_shipments
    GROUP BY destination_city
    ORDER BY total_shipments DESC
-- 4.Which couriers have the highest on-time delivery rate?
    SELECT
        c.courier_name,
        COUNT(*) AS total_shipments,
        SUM(s.delivery_performance IN ('On Time', 'Early')) AS on_time_shipments,
        ROUND(SUM(s.delivery_performance IN ('On Time', 'Early')) * 100.0 / COUNT(*), 2) AS on_time_percentage
    FROM cleaned_assignments a
    JOIN cleaned_couriers c ON a.courier_id = c.courier_id
    JOIN cleaned_shipments s ON a.shipment_id = s.shipment_id
    WHERE s.delivery_performance IN ('Late', 'On Time', 'Early')
    GROUP BY c.courier_name
    ORDER BY on_time_percentage DESC
-- 5.What is the average delivery duration by shipping mode?
    SELECT
        shipping_mode,
        ROUND(AVG(delivery_days), 2) AS avg_delivery_days
    FROM cleaned_shipments
    WHERE delivery_days IS NOT NULL
    GROUP BY shipping_mode
    ORDER BY avg_delivery_days;
-- 6.Which routes or destinations have the highest average delivery cost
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
-- 7.What are the most common complaint types?
    SELECT
        complaint_type,
        COUNT(*) AS total_complaints
    FROM cleaned_feedback
    WHERE complaint_type != 'No Complaint'
    GROUP BY complaint_type
    ORDER BY total_complaints DESC
-- 8.How do customer ratings differ between on-time and delayed shipments?
    SELECT CASE WHEN s.delivery_performance IN ('On Time', 'Early')
	THEN 'On Time' WHEN s.delivery_performance = 'Late'
	THEN 'Delayed' END AS delivery_performance,
	COUNT(f.rating) AS total_feedback,
	ROUND(AVG(f.rating), 2) AS average_rating
    FROM cleaned_shipments s
    JOIN cleaned_feedback f
       ON s.shipment_id = f.shipment_id
    WHERE s.delivery_performance IN ('On Time', 'Early', 'Late')
    GROUP BY 1
