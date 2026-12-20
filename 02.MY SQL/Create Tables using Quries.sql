-- 1. Customers ---
CREATE TABLE customers (
    customer_id VARCHAR(10) PRIMARY KEY,
    customer_type VARCHAR(50),
    city VARCHAR(100),
    state VARCHAR(100)
);
show table
-- 2. Couriers – Courier partner details-- 
CREATE TABLE couriers (
    courier_id VARCHAR(10) PRIMARY KEY,
    courier_name VARCHAR(100),
    service_type VARCHAR(50)
);
show table
-- 3. Shipments – Shipment and delivery details
CREATE TABLE shipments (
    shipment_id VARCHAR(10) PRIMARY KEY,
    order_id VARCHAR(20),
    customer_id VARCHAR(10),
    pickup_date DATE,
    promised_delivery_date DATE,
    actual_delivery_date DATE,
    origin_city VARCHAR(100),
    destination_city VARCHAR(100),
    delivery_status VARCHAR(50),
    shipping_mode VARCHAR(50),

    CONSTRAINT fk_shipments_customers
    FOREIGN KEY (customer_id)
    REFERENCES customers(customer_id)
);
show table
-- 4. Shipment Assignments – Courier assignment and dispatch
CREATE TABLE shipment_assignments (
    assignment_id VARCHAR(10) PRIMARY KEY,
    shipment_id VARCHAR(10),
    courier_id VARCHAR(10),
    assigned_date DATE,
    dispatch_date DATE,

    CONSTRAINT fk_assignment_shipments
    FOREIGN KEY (shipment_id)
    REFERENCES shipments(shipment_id),

    CONSTRAINT fk_assignment_couriers
    FOREIGN KEY (courier_id)
    REFERENCES couriers(courier_id)
);
show table
-- 5. Delivery Costs – Delivery cost components
CREATE TABLE delivery_costs (
    cost_id VARCHAR(10) PRIMARY KEY,
    shipment_id VARCHAR(10),
    transport_cost DECIMAL(10,2),
    fuel_cost DECIMAL(10,2),
    handling_cost DECIMAL(10,2),
    total_cost DECIMAL(10,2),

    CONSTRAINT fk_cost_shipments
    FOREIGN KEY (shipment_id)
    REFERENCES shipments(shipment_id)
);
show table
-- 6. Feedback – Customer delivery feedback
CREATE TABLE feedback (
    feedback_id VARCHAR(10) PRIMARY KEY,
    shipment_id VARCHAR(10),
    rating INT,
    feedback_date DATE,
    complaint_type VARCHAR(100),

    CONSTRAINT fk_feedback_shipments
    FOREIGN KEY (shipment_id)
    REFERENCES shipments(shipment_id)
);
show table

-- describe tables:
DESCRIBE customers;
DESCRIBE couriers;
DESCRIBE shipments;
DESCRIBE shipment_assignments;
DESCRIBE delivery_costs;
DESCRIBE feedback;
-- select hole tables
SELECT * FROM couriers;
SELECT * FROM customers;
SELECT * FROM delivery_costs;
SELECT * FROM feedback;
SELECT * FROM shipment_assignments;
SELECT * FROM shipments limit 10;
select count(*) as missing_dates from shipments where actual_delivery_date is null;

-- count tables(no of data in tables)
SELECT count(*) AS total_couriers FROM couriers;
SELECT COUNT(*) AS total_customers FROM customers;
SELECT COUNT(*) AS total_records FROM delivery_costs;
SELECT COUNT(*) AS total_shipments FROM shipments;

SET GLOBAL local_infile = 1;
SHOW GLOBAL VARIABLES LIKE 'local_infile';
SELECT
    COUNT(*) AS total_records,
    COUNT(actual_delivery_date) AS available_dates,
    MIN(actual_delivery_date) AS first_date,
    MAX(actual_delivery_date) AS last_date
FROM shipments;

-- temporary table
 create table shipments_backup as
 select * from shipments;
 
 CREATE TABLE shipments_staging (
    shipment_id VARCHAR(10),
    order_id VARCHAR(10),
    customer_id VARCHAR(10),
    pickup_date VARCHAR(30),
    promised_delivery_date VARCHAR(30),
    actual_delivery_date VARCHAR(30),
    origin_city VARCHAR(100),
    destination_city VARCHAR(100),
    delivery_status VARCHAR(50),
    shipping_mode VARCHAR(50)
);

select count(*) as empty_dates
from shipments_staging
where actual_delivery_date is null
or trim(actual_delivery_date) = '';

update shipments_staging
set actual_delivery_date = null
where trim(actual_delivery_date) = '';