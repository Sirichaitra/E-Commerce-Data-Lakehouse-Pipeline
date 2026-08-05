# Ecommerce Lakehouse Pipeline

## Project Overview

This project demonstrates an end-to-end Data Engineering pipeline using the Medallion Architecture (Bronze, Silver, Gold) on the Olist Brazilian E-Commerce dataset.

The pipeline performs data ingestion, cleaning, transformation, business analytics, and orchestration using Apache Airflow.

---

## Tech Stack

- Python
- PySpark
- Delta Lake
- Databricks
- Apache Airflow
- SQL
- Git
- GitHub

---

## Architecture

```
CSV Files
     │
     ▼
Bronze Layer
     │
     ▼
Silver Layer
     │
     ▼
Gold Layer
     │
     ▼
Business KPIs
     │
     ▼
SQL Analytics
     │
     ▼
Power BI Dashboard
```

---

## Dataset

Brazilian E-Commerce Public Dataset (Olist)

Files Used

- Customers
- Orders
- Order Items
- Payments
- Products
- Reviews
- Sellers
- Geolocation
- Category Translation

---

## Bronze Layer

- Raw CSV ingestion
- Delta Table creation
- Schema inference
- Data persistence

---

## Silver Layer

- Duplicate removal
- Null handling
- Basic data cleaning
- Standardization

---

## Gold Layer

Created analytical tables

- Fact Sales
- Dimension Customers
- Dimension Products
- Dimension Sellers
- Dimension Date

---

## Business KPIs

- Total Revenue
- Total Orders
- Total Customers
- Average Order Value
- Monthly Sales
- Top Products
- Top Sellers
- Payment Analysis
- State-wise Sales

---

## SQL Analytics

Implemented SQL Views for

- Sales Summary
- Top Products
- Top Sellers
- Monthly Revenue
- Payment Analytics
- State-wise Revenue

---

## Airflow Pipeline

The pipeline executes the notebooks in the following sequence

Start

↓

Bronze

↓

Silver

↓

Gold

↓

Business KPIs

↓

SQL Analytics

↓

End

---

## Folder Structure

```
Ecommerce_Lakehouse/

│

├── airflow/

│ ├── dags/

│ └── requirements.txt

│

├── notebooks/

│ ├── 01_Bronze_Layer

│ ├── 02_Silver_Layer

│ ├── 03_Gold_Layer

│ ├── 04_Business_KPIs

│ └── 05_SQL_Analytics

│

├── sql/

│

├── README.md
```

---

## Future Improvements

- CI/CD Integration
- Incremental Data Loading
- Streaming Data Pipeline
- Data Quality Monitoring
- Automated Testing
- Docker Deployment

---

## Author

Siri Chaitra Tumpudi