# Advanced E-Commerce ETL Pipeline

## Project Overview

An end-to-end E-commerce ETL (Extract, Transform, Load) pipeline developed using Python and MySQL to process, clean, validate, and analyze real-world e-commerce data.

This project demonstrates practical skills in data engineering, data quality management, advanced SQL analytics, and database optimization.

## Technologies Used

- Python
- Pandas
- MySQL
- SQLAlchemy
- PyMySQL
- Python-dotenv
- MySQL Workbench
- GitHub

## Dataset

Brazilian E-Commerce Public Dataset by Olist.

Dataset source:
https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

The dataset contains nine CSV files covering customers, orders, products, sellers, payments, reviews, geolocation, order items, and product category translations.

## ETL Architecture

```mermaid
flowchart TD
    A[Raw CSV Files] --> B[Data Extraction]
    B --> C[Data Profiling]
    C --> D[Data Transformation]
    D --> E[MySQL Database]
    E --> F[Data Validation]
    F --> G[SQL Business Analytics]
    G --> H[Business Insights]
```

## Project Objectives

- Extract data from multiple CSV files.
- Identify missing values and duplicate records.
- Clean and transform raw data.
- Load processed data into MySQL.
- Validate data accuracy and consistency.
- Perform advanced SQL business analysis.
- Explore database performance optimization.
- Maintain pipeline execution logs.

## Project Structure

```text
Ecommerce-Advanced-ETL-Pipeline/
|
|-- etl/
|   |-- database.py
|   |-- extract.py
|   |-- profile_data.py
|   |-- transform.py
|   |-- load.py
|   |-- validate.py
|   |-- pipeline.py
|
|-- sql/
|   |-- data_validation.sql
|
|-- .gitignore
|-- requirements.txt
|-- README.md
|-- Output screenshots (.png)
```

## ETL Pipeline Components

| File | Description |
|---|---|
| database.py | Establishes MySQL database connectivity |
| extract.py | Extracts data from CSV files |
| profile_data.py | Analyzes missing values and duplicates |
| transform.py | Cleans and transforms raw data |
| load.py | Loads processed data into MySQL |
| validate.py | Performs data quality validation |
| pipeline.py | Coordinates pipeline execution and logging |
| data_validation.sql | Contains SQL validation and business analytics |

## Data Quality Validation

- Table row count verification
- Duplicate key identification
- Missing value analysis
- Referential integrity checks
- Expected versus actual record counts
- Data consistency verification

## Advanced SQL Analytics

- Order status analysis
- Monthly revenue analysis
- Revenue growth analysis
- Customer retention analysis
- Customer state analysis
- Product category performance
- Payment method analysis
- Seller performance analysis
- Customer review analysis
- Delivery performance analysis

## SQL Concepts Demonstrated

- JOIN operations
- Common Table Expressions (CTEs)
- Window functions
- LAG function
- Aggregate functions
- CASE WHEN statements
- GROUP BY and ORDER BY
- Date functions
- Database indexing
- Query performance analysis

## Database Optimization

The project explores database indexing and MySQL process monitoring to support efficient query execution.

Before-and-after process monitoring screenshots are included for reference.

## Project Output Screenshots

### MySQL Database Tables

![Database Tables](MySQL_Database_Tables.png)

### Table Row Count Validation

![Row Count Validation](Table_Row_Count_Validation.png)

### Duplicate Key Validation

![Duplicate Validation](Duplicate_Key_Validation.png)

### Data Quality Report

![Data Quality](17_Data_Quality_Report.png)

### Data Validation Report

![Validation Report](16_Data_Validation_Report.png)

### Customer Retention Analysis

![Customer Retention](06_Customer_Retention_Analysis.png)

### Monthly Revenue Analysis

![Monthly Revenue](Monthly_Revenue_Part_1.png)

### Revenue Growth Analysis

![Revenue Growth](07_Revenue_Growth_Part_1.png)

### Top Product Categories

![Product Categories](Top_Product_Categories.png)

### Delivery Performance Analysis

![Delivery Performance](09_Delivery_Performance_Analysis.png)

### Payment Method Analysis

![Payment Methods](Payment_Method_Analysis.png)

### Seller Performance Analysis

![Seller Performance](Seller_Performance_Analysis.png)

## How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/Ananyasonnale/Ecommerce-Advanced-ETL-Pipeline.git
cd Ecommerce-Advanced-ETL-Pipeline
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Download the dataset

Download the Olist dataset from Kaggle and place the nine CSV files inside a local data folder.

### 4. Configure MySQL

Create a MySQL database named ecommerce_etl_db.

Create a local .env file in the project root with the following configuration:

```text
DB_HOST=localhost
DB_PORT=3306
DB_USER=your_username
DB_PASSWORD=your_password
DB_NAME=ecommerce_etl_db
```

Never upload actual database credentials to GitHub.

### 5. Execute the ETL pipeline

```bash
python etl/pipeline.py
```

### 6. Execute SQL analytics

Open MySQL Workbench and execute the relevant queries from sql/data_validation.sql.

## Project Limitations

- The pipeline uses historical batch data rather than real-time streaming.
- Database credentials and raw datasets are excluded from the repository.
- Revenue growth calculations require careful handling of missing months and small comparison values.
- Database performance improvements require controlled benchmarking to quantify accurately.
- Repeated loading and index creation may require additional handling.

## Future Enhancements

- Apache Airflow integration
- Incremental data loading
- Automated pipeline scheduling
- Cloud database integration
- Automated testing
- Power BI dashboard integration

## Skills Demonstrated

Python Programming | ETL Development | Data Cleaning | Data Transformation | Data Profiling | Data Quality Validation | MySQL | Advanced SQL | Database Optimization | Business Analytics | GitHub

## Author

**Ananya Sonnale**

Aspiring Data Analyst | MCA Graduate

Passionate about data analytics, SQL, Python, business intelligence, and data engineering.
