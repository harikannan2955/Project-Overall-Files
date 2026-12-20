-- SwiftShip Logistics Analytics
-- Database setup and data-quality validation queries
-- Dataset: fictional/anonymized only. Do not load real customer personal records.
-- MySQL 8.x compatible.
-- IMPORTANT: CREATE TABLE IF NOT EXISTS does not modify existing tables.
-- Review existing schemas before running this setup section on an established database.

CREATE DATABASE swiftship_logistics_db;
USE swiftship_logistics_db;

-- SECTION 1: Suggested table structures
-- Run these CREATE statements only if the corresponding tables do not already exist.

CREATE TABLE couriers (
    courier_id VARCHAR(10) NOT NULL,
    courier_name VARCHAR(100),
    service_type VARCHAR(50),
    PRIMARY KEY (courier_id)
);

CREATE TABLE customers (
    customer_id VARCHAR(10) NOT NULL,
    customer_type VARCHAR(50),
    city VARCHAR(100),
    state VARCHAR(100),
    PRIMARY KEY (customer_id)
);

CREATE TABLE delivery_costs (
    cost_id VARCHAR(10) NOT NULL,
    shipment_id VARCHAR(10),
    transport_cost DECIMAL(10,2),
    fuel_cost DECIMAL(10,2),
    handling_cost DECIMAL(10,2),
    total_cost DECIMAL(10,2),
    PRIMARY KEY (cost_id),
    CONSTRAINT fk_costs_shipments
        FOREIGN KEY (shipment_id) REFERENCES shipments(shipment_id)
);

CREATE TABLE feedback (
    feedback_id VARCHAR(10) NOT NULL,
    shipment_id VARCHAR(10),
    rating INT,
    feedback_date DATE,
    complaint_type VARCHAR(100),
    PRIMARY KEY (feedback_id),
    CONSTRAINT fk_feedback_shipments
        FOREIGN KEY (shipment_id) REFERENCES shipments(shipment_id)
);

CREATE TABLE shipment_assignments (
    assignment_id VARCHAR(10) NOT NULL,
    shipment_id VARCHAR(10),
    courier_id VARCHAR(10),
    assigned_date DATE,
    dispatch_date DATE,
    PRIMARY KEY (assignment_id),
    CONSTRAINT fk_assignments_shipments
        FOREIGN KEY (shipment_id) REFERENCES shipments(shipment_id),
    CONSTRAINT fk_assignments_couriers
        FOREIGN KEY (courier_id) REFERENCES couriers(courier_id)
);

CREATE TABLE shipments (
    shipment_id VARCHAR(10) NOT NULL,
    order_id VARCHAR(20),
    customer_id VARCHAR(10),
    pickup_date DATE,
    promised_delivery_date DATE,
    actual_delivery_date DATE,
    origin_city VARCHAR(100),
    destination_city VARCHAR(100),
    delivery_status VARCHAR(50),
    shipping_mode VARCHAR(50),
    PRIMARY KEY (shipment_id),
    CONSTRAINT fk_shipments_customers
        FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
);

-- SECTION 2: Import supplied CSV files
-- Import each CSV using MySQL Workbench Table Data Import Wizard, mapping columns
-- to the matching table above. For date columns, convert blank strings to NULL.
-- Do not use real names, phone numbers, email addresses, or street addresses.
-- After importing, run the validation queries below.

-- SECTION 3: Row counts
SELECT 'customers' AS table_name, COUNT(*) AS row_count FROM customers
UNION ALL SELECT 'couriers', COUNT(*) FROM couriers
UNION ALL SELECT 'shipments', COUNT(*) FROM shipments
UNION ALL SELECT 'shipment_assignments', COUNT(*) FROM shipment_assignments
UNION ALL SELECT 'delivery_costs', COUNT(*) FROM delivery_costs
UNION ALL SELECT 'feedback', COUNT(*) FROM feedback;

-- SECTION 4: Duplicate identifier checks
-- Each query should return zero rows if the identifier is unique.
SELECT customer_id, COUNT(*) AS occurrences FROM customers
GROUP BY customer_id HAVING COUNT(*) > 1;

SELECT courier_id, COUNT(*) AS occurrences FROM couriers
GROUP BY courier_id HAVING COUNT(*) > 1;

SELECT shipment_id, COUNT(*) AS occurrences FROM shipments
GROUP BY shipment_id HAVING COUNT(*) > 1;

SELECT assignment_id, COUNT(*) AS occurrences FROM shipment_assignments
GROUP BY assignment_id HAVING COUNT(*) > 1;

SELECT cost_id, COUNT(*) AS occurrences FROM delivery_costs
GROUP BY cost_id HAVING COUNT(*) > 1;

SELECT feedback_id, COUNT(*) AS occurrences FROM feedback
GROUP BY feedback_id HAVING COUNT(*) > 1;

-- SECTION 5: Missing-value checks
-- NULL and blank text are checked separately where applicable.
SELECT
    SUM(customer_id IS NULL OR TRIM(customer_id) = '') AS missing_customer_id,
    SUM(customer_type IS NULL OR TRIM(customer_type) = '') AS missing_customer_type,
    SUM(city IS NULL OR TRIM(city) = '') AS missing_city,
    SUM(state IS NULL OR TRIM(state) = '') AS missing_state
FROM customers;

SELECT
    SUM(courier_id IS NULL OR TRIM(courier_id) = '') AS missing_courier_id,
    SUM(courier_name IS NULL OR TRIM(courier_name) = '') AS missing_courier_name,
    SUM(service_type IS NULL OR TRIM(service_type) = '') AS missing_service_type
FROM couriers;

SELECT
    SUM(shipment_id IS NULL OR TRIM(shipment_id) = '') AS missing_shipment_id,
    SUM(order_id IS NULL OR TRIM(order_id) = '') AS missing_order_id,
    SUM(customer_id IS NULL OR TRIM(customer_id) = '') AS missing_customer_id,
    SUM(pickup_date IS NULL) AS missing_pickup_date,
    SUM(promised_delivery_date IS NULL) AS missing_promised_date,
    SUM(actual_delivery_date IS NULL) AS missing_actual_delivery_date,
    SUM(origin_city IS NULL OR TRIM(origin_city) = '') AS missing_origin_city,
    SUM(destination_city IS NULL OR TRIM(destination_city) = '') AS missing_destination_city,
    SUM(delivery_status IS NULL OR TRIM(delivery_status) = '') AS missing_delivery_status,
    SUM(shipping_mode IS NULL OR TRIM(shipping_mode) = '') AS missing_shipping_mode
FROM shipments;

SELECT
    SUM(assignment_id IS NULL OR TRIM(assignment_id) = '') AS missing_assignment_id,
    SUM(shipment_id IS NULL OR TRIM(shipment_id) = '') AS missing_shipment_id,
    SUM(courier_id IS NULL OR TRIM(courier_id) = '') AS missing_courier_id,
    SUM(assigned_date IS NULL) AS missing_assigned_date,
    SUM(dispatch_date IS NULL) AS missing_dispatch_date
FROM shipment_assignments;

SELECT
    SUM(cost_id IS NULL OR TRIM(cost_id) = '') AS missing_cost_id,
    SUM(shipment_id IS NULL OR TRIM(shipment_id) = '') AS missing_shipment_id,
    SUM(transport_cost IS NULL) AS missing_transport_cost,
    SUM(fuel_cost IS NULL) AS missing_fuel_cost,
    SUM(handling_cost IS NULL) AS missing_handling_cost,
    SUM(total_cost IS NULL) AS missing_total_cost
FROM delivery_costs;

SELECT
    SUM(feedback_id IS NULL OR TRIM(feedback_id) = '') AS missing_feedback_id,
    SUM(shipment_id IS NULL OR TRIM(shipment_id) = '') AS missing_shipment_id,
    SUM(rating IS NULL) AS missing_rating,
    SUM(feedback_date IS NULL) AS missing_feedback_date,
    SUM(complaint_type IS NULL OR TRIM(complaint_type) = '') AS missing_complaint_type
FROM feedback;

-- SECTION 6: Relationship / orphan-record checks
-- Each query should return zero rows when all referenced IDs exist.
SELECT s.shipment_id, s.customer_id
FROM shipments s
LEFT JOIN customers c ON c.customer_id = s.customer_id
WHERE s.customer_id IS NOT NULL AND c.customer_id IS NULL;

SELECT a.assignment_id, a.shipment_id
FROM shipment_assignments a
LEFT JOIN shipments s ON s.shipment_id = a.shipment_id
WHERE a.shipment_id IS NOT NULL AND s.shipment_id IS NULL;

SELECT a.assignment_id, a.courier_id
FROM shipment_assignments a
LEFT JOIN couriers c ON c.courier_id = a.courier_id
WHERE a.courier_id IS NOT NULL AND c.courier_id IS NULL;

SELECT d.cost_id, d.shipment_id
FROM delivery_costs d
LEFT JOIN shipments s ON s.shipment_id = d.shipment_id
WHERE d.shipment_id IS NOT NULL AND s.shipment_id IS NULL;

SELECT f.feedback_id, f.shipment_id
FROM feedback f
LEFT JOIN shipments s ON s.shipment_id = f.shipment_id
WHERE f.shipment_id IS NOT NULL AND s.shipment_id IS NULL;

-- SECTION 7: Basic business-profile checks
SELECT delivery_status, COUNT(*) AS total_shipments
FROM shipments
GROUP BY delivery_status
ORDER BY total_shipments DESC;

SELECT shipping_mode, COUNT(*) AS total_shipments
FROM shipments
GROUP BY shipping_mode
ORDER BY total_shipments DESC;

SELECT customer_type, COUNT(*) AS total_customers
FROM customers
GROUP BY customer_type
ORDER BY total_customers DESC;

SELECT service_type, COUNT(*) AS total_couriers
FROM couriers
GROUP BY service_type
ORDER BY total_couriers DESC;

-- SECTION 8: Inspect table definitions and indexes
SHOW CREATE TABLE customers;
SHOW CREATE TABLE couriers;
SHOW CREATE TABLE shipments;
SHOW CREATE TABLE shipment_assignments;
SHOW CREATE TABLE delivery_costs;
SHOW CREATE TABLE feedback;

-- End of setup and validation script.
