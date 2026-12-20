-- 1.  How many shipments were delivered, delayed, returned or still in transit?
SELECT
    delivery_status,
    COUNT(*) AS total_shipments
FROM shipments
GROUP BY delivery_status
ORDER BY total_shipments DESC;
-- 2.What percentage arrived after the promised delivery date?
SELECT
    COUNT(*) AS total_delivered,
    SUM(actual_delivery_date > promised_delivery_date) AS late_shipments,
    ROUND(SUM(actual_delivery_date > promised_delivery_date)* 100.0 / COUNT(*), 2) AS late_percentage
FROM shipments
WHERE actual_delivery_date IS NOT NULL
AND promised_delivery_date IS NOT NULL;
-- 3.Which destination cities have the highest shipment volume?
SELECT
    destination_city,
    COUNT(*) AS total_shipments
FROM shipments
GROUP BY destination_city
ORDER BY total_shipments DESC;
-- 4.Which couriers have the highest on-time delivery rate?
SELECT
    c.courier_name,
    COUNT(*) AS total_shipments,
    SUM(s.actual_delivery_date <= s.promised_delivery_date) AS on_time_shipments,
    ROUND(SUM(s.actual_delivery_date <= s.promised_delivery_date)* 100.0 / COUNT(*), 2) AS on_time_percentage
FROM couriers c
JOIN shipment_assignments sa ON c.courier_id = sa.courier_id
JOIN shipments s ON sa.shipment_id = s.shipment_id
WHERE s.delivery_status = 'Delivered'
GROUP BY c.courier_name
ORDER BY on_time_percentage DESC;
-- 5.What is the average delivery duration by shipping mode?
SELECT
    shipping_mode,
    ROUND(AVG(DATEDIFF(actual_delivery_date, pickup_date)), 2) AS average_delivery_days
FROM shipments
WHERE actual_delivery_date IS NOT NULL
GROUP BY shipping_mode;
-- 6.Which routes or destinations have the highest average delivery cost
SELECT
    s.origin_city,
    s.destination_city,
    ROUND(AVG(d.total_cost), 2) AS average_cost
FROM shipments s
JOIN delivery_costs d
    ON s.shipment_id = d.shipment_id
GROUP BY s.origin_city, s.destination_city
ORDER BY average_cost DESC;
-- 7.What are the most common complaint types?
SELECT
    complaint_type,
    COUNT(*) AS total_complaints
FROM feedback
GROUP BY complaint_type
ORDER BY total_complaints DESC;
-- 8.How do customer ratings differ between on-time and delayed shipments?
SELECT
    CASE WHEN s.actual_delivery_date <= s.promised_delivery_date THEN 'On-Time' ELSE 'Delayed'
    END AS delivery_performance,
    ROUND(AVG(f.rating), 2) AS average_rating
FROM shipments s
JOIN feedback f
    ON s.shipment_id = f.shipment_id
WHERE s.actual_delivery_date IS NOT NULL
GROUP BY delivery_performance;