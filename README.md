# E-commerce Sales Analytics Dashboard

## Project Overview
This project focuses on analysing e-commerce retail transaction data to identify sales trends, customer behaviour, product performance, and country-wise revenue.

The project uses Python for data cleaning and preparation, SQL for business analysis, and Power BI to build an interactive dashboard.

## Tools & Technologies
- **Python:** Pandas, NumPy
- **Database:** SQLite
- **SQL:** Business analysis and KPI calculations
- **Power BI:** Interactive dashboard and visualisation
- **Excel:** Original dataset

## Project Workflow
1. Data exploration using Python.
2. Data cleaning and preprocessing.
3. Data quality checks and anomaly investigation.
4. Creation of an analytics-ready dataset.
5. Loading cleaned data into SQLite.
6. SQL-based business analysis.
7. Development of an interactive Power BI dashboard.

## Key Performance Indicators

| KPI | Result |
|---|---:|
| Gross Sales | £10,631,048.74 |
| Net Transaction Revenue | £9,737,069.01 |
| Total Orders | 19,959 |
| Total Customers | 4,338 |
| Units Sold | 5,572,419 |
| Average Order Value | £532.64 |

## Power BI Dashboard Features
- Monthly Gross Sales Trend
- Sales by Country
- Top 10 Products by Gross Sales
- Monthly Orders Trend
- Date Filter
- Country Filter
- Product Filter

## Key Business Insights
- The United Kingdom contributed approximately 84.6% of gross standard sales.
- November 2011 recorded the highest monthly gross sales.
- The dashboard allows users to explore sales performance across different dates, countries, and products.

## Project Structure
```text
ecommerce-sales-analytics/
│
├── data/
│   ├── Online Retail.xlsx
│   ├── cleaned_online_retail.csv
│   ├── analytics_ready.csv
│   └── ecommerce_sales.db
│
├── python/
│   ├── 01_data_exploration.py
│   ├── 02_data_cleaning.py
│   ├── 03_data_quality_analysis.py
│   ├── 04_investigate_transactions.py
│   ├── 05_prepare_analytics_data.py
│   ├── 06_load_sqlite.py
│   └── 07_run_sql_analysis.py
│
├── sql/
│   └── 01_sales_analysis.sql
│
├── powerbi/
│   ├── Ecommerce_Sales_Analytics_Dashboard.pbix
│   ├── Ecommerce_Sales_Analytics_Dashboard.pdf
│   └── Ecommerce_Sales_Analytics_Dashboard.png
│
└── README.md
```

## Project Deliverables
- Python data cleaning scripts
- SQL business analysis queries
- SQLite database
- Interactive Power BI dashboard
- Dashboard PDF export and screenshot

## Learning Outcomes
- Data cleaning and preprocessing
- Handling missing values and duplicate records
- Identifying transaction anomalies
- Writing SQL queries for business analysis
- Creating KPIs and interactive Power BI dashboards
- Translating raw transaction data into business insights

## Dataset
Online Retail dataset containing historical transaction records from a UK-based online retailer.

## Author
Poornashree K L

Aspiring Data Analyst | Python | SQL | Power BI