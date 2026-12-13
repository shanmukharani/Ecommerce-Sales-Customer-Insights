# E-Commerce Sales & Customer Insights

A data analytics project that transforms raw e-commerce transaction data into clean, analysis-ready data, performs sales analysis and customer segmentation, and prepares datasets for visualization in Power BI.

## Project Overview

The project analyzes retail transaction data to understand sales performance, identify top-performing products, and segment customers based on their purchasing behaviour. It uses Python for data preparation and export, SQLite for querying and analysis, and Power BI for dashboard development.

## Objectives

- Prepare raw transaction data for analysis by handling missing values, duplicates, and invalid sales records.
- Calculate transaction-level sales value.
- Analyze monthly sales and order volumes.
- Identify the top 10 products by total sales value.
- Segment customers using the Recency, Frequency, and Monetary (RFM) model.
- Export analysis-ready datasets for Power BI.

## Technology Stack

- **Python** — data preparation and workflow automation
- **Pandas** — data cleaning and tabular data processing
- **SQLite** — data storage and SQL analysis
- **SQL** — aggregations, analytical queries, and RFM segmentation
- **SQLAlchemy** — database connectivity
- **Power BI** — data visualization and reporting

## Repository Structure

```text
Ecommerce_Sales_Customer_Insights/
│
├── data/
│   ├── raw/
│   │   └── online_retail.csv
│   ├── cleaned/
│   │   └── cleaned_online_retail.csv
│   └── exports/
│       ├── sales_summary.csv
│       ├── top_products.csv
│       └── customer_segments.csv
│
├── python/
│   ├── data_preparation.py
│   ├── load_to_sql.py
│   ├── run_sql_analysis.py
│   ├── run_rfm_analysis.py
│   └── export_for_powerbi.py
│
├── sql/
│   ├── sales_analysis.sql
│   ├── rfm_analysis.sql
│   └── ecommerce_analytics.db
│
├── powerbi/
│   └── ecommerce_sales_customer_insights.pbix  
│
├── screenshots/
│   ├── dashboard_overview.png
│   ├── sales_analysis.png
│   └── customer_segmentation.png
│
│
├── requirements.txt
└── README.md
```

## Workflow

1. **Data preparation:** `data_preparation.py` loads the raw CSV, inspects the data, removes rows with missing customer IDs or descriptions, removes duplicate rows, converts date and customer ID fields, filters out non-positive quantities and unit prices, and calculates `TotalPrice` as `Quantity × UnitPrice`.
2. **Database loading:** `load_to_sql.py` loads the cleaned data into the SQLite table `sales_data`.
3. **Sales analysis:** `run_sql_analysis.py` runs queries for monthly sales/order counts and the top 10 products.
4. **Customer segmentation:** `run_rfm_analysis.py` creates the `vw_CustomerRFMSegments` view using Recency, Frequency, and Monetary values, assigns quartile scores, and labels customer segments.
5. **Power BI export:** `export_for_powerbi.py` exports the monthly sales summary, top products, and customer segment data as CSV files.
6. **Visualization:** Open the Power BI report in `powerbi/ecommerce_sales_customer_insights.pbix`.

## Analysis Included

### Sales Performance
- Monthly total sales value
- Monthly distinct order count
- Top 10 products ranked by total sales value
- Total quantity sold for each top product

### Customer Segmentation (RFM)
The RFM analysis calculates:

- **Recency:** Number of days since the customer's most recent purchase, measured against a snapshot date one day after the latest transaction.
- **Frequency:** Number of distinct invoices/orders for the customer.
- **Monetary:** Total transaction value for the customer.

Each RFM metric is assigned a quartile score. The SQL view classifies customers into the following groups:

- Best Customers
- Loyal Customers
- At Risk
- Lost Customers
- Potential Loyalists


## Dashboard Preview

### Overall Dashboard
![E-Commerce Dashboard](screenshots/dashboard_overview.png)

### Sales Performance Analysis
![Sales Analysis](screenshots/sales_analysis.png)

### Customer Segmentation
![Customer Segmentation](screenshots/customer_segmentation.png)


## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/shanmukharani/Ecommerce-Sales-Customer-Insights.git
cd Ecommerce-Sales-Customer-Insights
```

### 2. Create and activate a virtual environment (recommended)

**Windows:**
```bash
python -m venv .venv
.venv\Scripts\activate
```

**macOS / Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the analysis pipeline

The Python scripts use paths relative to the `python/` working directory. Run them from that directory in this order:

```bash
cd python
python data_preparation.py
python load_to_sql.py
python run_sql_analysis.py
python run_rfm_analysis.py
python export_for_powerbi.py
```

After the scripts finish, the cleaned dataset, SQLite database, and Power BI export CSVs will be available in their respective folders.

### 5. Open the Power BI report

Open `powerbi/ecommerce_sales_customer_insights.pbix` in Power BI Desktop. If you move the project to a different folder or computer, update the report's data source paths in Power BI if prompted.

## Dependencies

The Python workflow requires:

- pandas
- SQLAlchemy

SQLite support is included with Python. Install the dependencies using the included `requirements.txt`.

## Notes

- The raw and cleaned CSV files and SQLite database are included in this repository archive. They are sizeable files; if you choose to publish them on GitHub, consider Git LFS or keeping large datasets outside the repository and documenting how to obtain them.
- The scripts currently expect to be run from inside the `python/` directory. Running them from the repository root without changing their relative paths may cause file-not-found or database-path errors.
- The Power BI report is provided as a `.pbix` file and requires Power BI Desktop to open.
- The RFM segment labels are rule-based classifications defined in `sql/rfm_analysis.sql`.


## Author

**Shanmukha Rani Thodavarapu**

---

If you use or adapt this project, please retain appropriate attribution for the original dataset and verify its license and redistribution terms before publishing the raw data.
