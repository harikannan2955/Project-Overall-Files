# 📊 **SwiftShip Logistics – End-to-End Data Analytics Project**

## 📌 1. Project Overview

SwiftShip Logistics is an end-to-end data analytics project focused on delivery performance, courier efficiency, shipping costs, destination trends, and customer feedback.

The objective is to identify delivery delays, understand operational inefficiencies, evaluate courier performance, and provide data-driven recommendations.

## 📂 2. Project Folder Structure

```text
SwiftShip_Logistics_Analytics/
│
├── python/
│   ├── data_cleaning.py
│   ├── feature_engineering.py
│   └── business_questions.py
│
├── cleaned_data/
│   ├── cleaned_customers.csv
│   ├── cleaned_shipments.csv
│   ├── cleaned_assignments.csv
│   ├── cleaned_couriers.csv
│   ├── cleaned_delivery_costs.csv
│   └── cleaned_feedback.csv
│
├── python_results/
│   └── EDA and analysis outputs
│
├── sql/
│   └── SQL business analysis query files
│
├── excel/
│   └── SwiftShip_Logistics.xlsx
│
├── tableau/
│   └── Tableau workbook and Story
│
└── README.md
```

*Check the Python script names, Excel filename and Tableau workbook filename against your local project folder before committing. The folder names above describe the project organization; they are not a verified inventory of every local file.*

## 📈 3. Business Objectives

- Analyze overall shipment and delivery performance.
- Identify late delivery trends and delivery issues.
- Evaluate courier and shipping mode performance.
- Analyze delivery costs and cost components.
- Identify destinations with high shipment volumes and delays.
- Understand customer ratings and complaints.

## 4. Technology Stack

| Tool | Purpose |
|---|---|
| Python | Data Cleaning, EDA, Feature Engineering |
| Pandas | Data Manipulation and Analysis |
| MySQL | Database Management and SQL Analysis |
| Excel | Data Validation |
| Tableau Desktop | Interactive Dashboards and Data Visualization |
| GitHub | Project Documentation and Version Control |

## 5. Dataset Overview

| Dataset | Total Records |
|---|---:|
| Customers | 2,500 |
| Shipments | 12,000 |
| Shipment Assignments | 12,000 |
| Couriers | 50 |
| Delivery Costs | 12,000 |
| Customer Feedback | 8,621 |

## 6. Project Methodology

### Phase 1 – Python: Data Cleaning
- Handled missing values.
- Checked duplicate records.
- Corrected data types.
- Standardized categorical values.
- Exported cleaned datasets as CSV files.

### Phase 2 – Python: EDA and Feature Engineering
- Performed Exploratory Data Analysis.
- Analyzed delivery status and delivery duration.
- Created delivery performance classifications.
- Calculated delivery days and delay days.
- Analyzed delivery cost components.

### Phase 3 – MySQL: Business Analysis
- Imported cleaned datasets into MySQL.
- Performed SQL queries to answer business questions.
- Analyzed courier performance, delivery delays, destination trends, costs, and customer feedback.

### Phase 4 – Excel: Data Validation
- Validated dataset record counts.
- Checked shipment status counts.
- Verified total delivery costs.
- Compared Python and SQL results.

### Phase 5 – Tableau: Data Visualization
Created six interactive dashboards to communicate business insights.

## 📊7. Key Business Findings

| Metric | Final Result |
|---|---:|
| Total Shipments | 12,000 |
| Delivered Shipments | 8,727 |
| Delivery Success Rate | 72.72% |
| Late Deliveries | 4,407 |
| Valid Delivery Records | 8,658 |
| **Valid Late Delivery Rate** | **50.90%** |
| Average Delivery Days | 4.23 Days |
| Total Delivery Cost | ₹12,391,026.55 |
| Average Delivery Cost | ₹1,032.59 |
| Total Customer Feedback | 8,621 |
| Average Customer Rating | 4.07 |

### Late Delivery Rate Calculation

Late Delivery Rate = (Late Deliveries / Valid Delivery Records) × 100

= (4,407 / 8,658) × 100

= **50.90%**

*The denominator is valid delivery records, not all 12,000 shipments.*

### Delivery Cost Breakdown

| Cost Component | Total Cost |
|---|---:|
| Transport Cost | ₹7,662,831.91 |
| Fuel Cost | ₹3,156,933.52 |
| Handling Cost | ₹1,571,261.12 |
| **Total Cost** | **₹12,391,026.55** |

### Additional Findings

- Air shipping mode recorded the fastest average delivery time at 4.17 days.
- Tiruchirappalli recorded the highest shipment volume with 713 shipments.
- Missing Item was the most frequently reported complaint with 372 complaints.

## 8. Tableau Dashboards

1. **Executive Overview** – Overall shipment performance, delivery status, courier performance, and shipment trends.
2. **Delivery Performance Analysis** – On-time, late, early deliveries, and delivery duration.
3. **Courier & Shipping Mode Analysis** – Courier efficiency and shipping mode performance.
4. **Destination Analysis** – Destination-wise shipment volume, late deliveries, and delivery costs.
5. **Delivery Cost Analysis** – Total delivery cost, average cost, and cost component contribution.
6. **Customer Feedback Analysis** – Customer ratings, delivery performance ratings, and complaints.

## 9. Business Recommendations

- Improve delivery operations to reduce the 50.90% valid late delivery rate.
- Monitor courier performance and identify opportunities to improve efficiency.
- Review transport and fuel expenses to control delivery costs.
- Investigate destinations experiencing higher delivery delays.
- Address common customer complaints to improve customer satisfaction.

## 10. Project Outcome

This project demonstrates an end-to-end data analytics workflow using Python, MySQL, Excel, and Tableau.

It converts raw logistics data into meaningful business insights and provides recommendations to support better operational decisions.

## 11. Author

**SwiftShip Logistics – Data Analytics Project**

**Tools:** Python | MySQL | Excel | Tableau Desktop
