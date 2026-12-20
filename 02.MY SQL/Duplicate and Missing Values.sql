-- Duplicate Customer ID
SELECT customer_id, COUNT(*) AS duplicate_count
FROM customers
GROUP BY customer_id
HAVING COUNT(*) > 1;
-- Duplicate Courier ID
SELECT courier_id, COUNT(*) AS duplicate_count
FROM couriers
GROUP BY courier_id
HAVING COUNT(*) > 1;
-- Duplicate Assignment ID
SELECT assignment_id, COUNT(*) AS duplicate_count
FROM shipment_assignments
GROUP BY assignment_id
HAVING COUNT(*) > 1;
-- Missing Values Check
SELECT
    SUM(shipment_id IS NULL) AS missing_shipment_id,
    SUM(customer_id IS NULL) AS missing_customer_id,
    SUM(pickup_date IS NULL) AS missing_pickup_date,
    SUM(origin_city IS NULL) AS missing_origin_city,
    SUM(destination_city IS NULL) AS missing_destination_city,
    SUM(delivery_status IS NULL) AS missing_delivery_status
FROM shipments;
-- Relationships Check
SELECT COUNT(*) AS missing_customers
FROM shipments s
LEFT JOIN customers c
    ON s.customer_id = c.customer_id
WHERE c.customer_id IS NULL;

SELECT COUNT(*) AS missing_couriers
FROM shipment_assignments sa
LEFT JOIN couriers c
    ON sa.courier_id = c.courier_id
WHERE c.courier_id IS NULL

-- Customers Missing Values Check
SELECT
    COUNT(*) AS total_customers,
    SUM(customer_id IS NULL) AS missing_customer_id,
    SUM(customer_type IS NULL) AS missing_customer_type,
    SUM(city IS NULL) AS missing_city,
    SUM(state IS NULL) AS missing_state
FROM customers;

-- Couriers Missing Values Check
SELECT
    COUNT(*) AS total_couriers,
    SUM(courier_id IS NULL) AS missing_courier_id,
    SUM(courier_name IS NULL) AS missing_courier_name,
    SUM(service_type IS NULL) AS missing_service_type
FROM couriers;

-- Shipment Assignments Missing Values Check
SELECT
    COUNT(*) AS total_assignments,
    SUM(assignment_id IS NULL) AS missing_assignment_id,
    SUM(shipment_id IS NULL) AS missing_shipment_id,
    SUM(courier_id IS NULL) AS missing_courier_id,
    SUM(assigned_date IS NULL) AS missing_assigned_date,
    SUM(dispatch_date IS NULL) AS missing_dispatch_date
FROM shipment_assignments;

-- Delivery Costs Missing Values Check
SELECT
    COUNT(*) AS total_cost_records,
    SUM(cost_id IS NULL) AS missing_cost_id,
    SUM(shipment_id IS NULL) AS missing_shipment_id,
    SUM(transport_cost IS NULL) AS missing_transport_cost,
    SUM(fuel_cost IS NULL) AS missing_fuel_cost,
    SUM(handling_cost IS NULL) AS missing_handling_cost,
    SUM(total_cost IS NULL) AS missing_total_cost
FROM delivery_costs;
-- Feedback Missing Values Check
SELECT
    COUNT(*) AS total_feedback,
    SUM(feedback_id IS NULL) AS missing_feedback_id,
    SUM(shipment_id IS NULL) AS missing_shipment_id,
    SUM(rating IS NULL) AS missing_rating,
    SUM(feedback_date IS NULL) AS missing_feedback_date,
    SUM(complaint_type IS NULL) AS missing_complaint_type
FROM feedback;
-- Shipments Missing Values Check 
SELECT
    COUNT(*) AS total_shipments,
    SUM(shipment_id IS NULL) AS missing_shipment_id,
    SUM(order_id IS NULL) AS missing_order_id,
    SUM(customer_id IS NULL) AS missing_customer_id,
    SUM(pickup_date IS NULL) AS missing_pickup_date,
    SUM(promised_delivery_date IS NULL) AS missing_promised_date,
    SUM(actual_delivery_date IS NULL) AS missing_actual_date,
    SUM(origin_city IS NULL) AS missing_origin_city,
    SUM(destination_city IS NULL) AS missing_destination_city,
    SUM(delivery_status IS NULL) AS missing_delivery_status,
    SUM(shipping_mode IS NULL) AS missing_shipping_mode
FROM shipments;
-- Check Undelivered Shipments
SELECT
    delivery_status,
    COUNT(*) AS total_shipments,
    SUM(actual_delivery_date IS NULL) AS missing_actual_dates
FROM shipments
GROUP BY delivery_status;