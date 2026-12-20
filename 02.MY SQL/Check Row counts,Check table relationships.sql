select @@sql_safe_updates;

SELECT COUNT(*) AS empty_dates
FROM shipments_staging
WHERE actual_delivery_date IS NULL
   OR TRIM(actual_delivery_date) = '';
   
UPDATE shipments_staging
SET actual_delivery_date = NULL
WHERE TRIM(actual_delivery_date) = '';

SELECT COUNT(*) AS null_dates
FROM shipments_staging
WHERE actual_delivery_date IS NULL;

SELECT shipment_id, COUNT(*) AS duplicate_count
FROM shipments_staging
GROUP BY shipment_id
HAVING COUNT(*) > 1;

SELECT COUNT(*) AS already_existing
FROM shipments_staging s
INNER JOIN shipments t
ON s.shipment_id = t.shipment_id;

SELECT COUNT(*) AS new_records
FROM shipments_staging s
LEFT JOIN shipments t
ON s.shipment_id = t.shipment_id
WHERE t.shipment_id IS NULL;

SELECT
    s.shipment_id,
    s.pickup_date,
    s.promised_delivery_date,
    s.actual_delivery_date
FROM shipments_staging s
LEFT JOIN shipments t
    ON s.shipment_id = t.shipment_id
WHERE t.shipment_id IS NULL
LIMIT 10;

DESCRIBE shipments;

SELECT COUNT(*) AS missing_customers
FROM shipments_staging s
LEFT JOIN shipments t
    ON s.shipment_id = t.shipment_id
LEFT JOIN customers c
    ON s.customer_id = c.customer_id
WHERE t.shipment_id IS NULL
AND c.customer_id IS NULL;

SELECT COUNT(*) AS invalid_dates
FROM shipments_staging s
LEFT JOIN shipments t
    ON s.shipment_id = t.shipment_id
WHERE t.shipment_id IS NULL
AND (
    STR_TO_DATE(s.pickup_date, '%Y-%m-%d') IS NULL
    OR STR_TO_DATE(s.promised_delivery_date, '%Y-%m-%d') IS NULL
);


INSERT INTO shipments (
    shipment_id,
    order_id,
    customer_id,
    pickup_date,
    promised_delivery_date,
    actual_delivery_date,
    origin_city,
    destination_city,
    delivery_status,
    shipping_mode
)
SELECT
    s.shipment_id,
    s.order_id,
    s.customer_id,
    STR_TO_DATE(s.pickup_date, '%Y-%m-%d'),
    STR_TO_DATE(s.promised_delivery_date, '%Y-%m-%d'),
    NULLIF(TRIM(s.actual_delivery_date), ''),
    s.origin_city,
    s.destination_city,
    s.delivery_status,
    s.shipping_mode
FROM shipments_staging s
LEFT JOIN shipments t
    ON s.shipment_id = t.shipment_id
WHERE t.shipment_id IS NULL;

SELECT COUNT(*) AS total_shipments
FROM shipments;

SELECT COUNT(*) AS null_dates
FROM shipments
WHERE actual_delivery_date IS NULL;

-- shipment_assignments Table
SELECT COUNT(*) AS total_assignments
FROM shipment_assignments;

SELECT assignment_id, COUNT(*) AS duplicate_count
FROM shipment_assignments
GROUP BY assignment_id
HAVING COUNT(*) > 1;

SELECT COUNT(*) AS missing_shipments
FROM shipment_assignments sa
LEFT JOIN shipments s
ON sa.shipment_id = s.shipment_id
WHERE s.shipment_id IS NULL;

-- delivery_costs
SELECT COUNT(*) AS total_cost_records
FROM delivery_costs;

SELECT cost_id, COUNT(*) AS duplicate_count
FROM delivery_costs
GROUP BY cost_id
HAVING COUNT(*) > 1;

SELECT COUNT(*) AS missing_shipments
FROM delivery_costs dc
LEFT JOIN shipments s
ON dc.shipment_id = s.shipment_id
WHERE s.shipment_id IS NULL;

SELECT *
FROM delivery_costs
LIMIT 10;

-- Feedback Table
SELECT COUNT(*) AS total_feedback
FROM feedback;

SELECT feedback_id, COUNT(*) AS duplicate_count
FROM feedback
GROUP BY feedback_id
HAVING COUNT(*) > 1;

SELECT COUNT(*) AS missing_shipments
FROM feedback f
LEFT JOIN shipments s
    ON f.shipment_id = s.shipment_id
WHERE s.shipment_id IS NULL;

SELECT *
FROM feedback
LIMIT 10;

-- All 6 Tables Final Validation
SELECT 'shipments' AS table_name, COUNT(*) AS total_records FROM shipments
UNION ALL
SELECT 'customers', COUNT(*) FROM customers
UNION ALL
SELECT 'couriers', COUNT(*) FROM couriers
UNION ALL
SELECT 'shipment_assignments', COUNT(*) FROM shipment_assignments
UNION ALL
SELECT 'delivery_costs', COUNT(*) FROM delivery_costs
UNION ALL
SELECT 'feedback', COUNT(*) FROM feedback;