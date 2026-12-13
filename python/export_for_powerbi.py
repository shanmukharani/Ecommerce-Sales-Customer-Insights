import pandas as pd
from sqlalchemy import create_engine
import os

# Connect to SQLite database
engine = create_engine(
    "sqlite:///../sql/ecommerce_analytics.db"
)

# Export folder
output_dir = "../data/exports"

os.makedirs(output_dir, exist_ok=True)


# 1. Monthly Sales Summary
sales_summary_query = """
SELECT
    strftime('%Y-%m', InvoiceDate) AS SalesMonth,
    ROUND(SUM(TotalPrice), 2) AS MonthlyTotalSales,
    COUNT(DISTINCT InvoiceNo) AS MonthlyOrderCount
FROM sales_data
GROUP BY SalesMonth
ORDER BY SalesMonth;
"""

sales_summary = pd.read_sql(
    sales_summary_query,
    engine
)

sales_summary.to_csv(
    f"{output_dir}/sales_summary.csv",
    index=False
)

print("sales_summary.csv exported successfully.")


# 2. Top 10 Products
top_products_query = """
SELECT
    StockCode,
    Description,
    ROUND(SUM(TotalPrice), 2) AS TotalSalesValue,
    SUM(Quantity) AS TotalQuantitySold
FROM sales_data
GROUP BY StockCode, Description
ORDER BY TotalSalesValue DESC
LIMIT 10;
"""

top_products = pd.read_sql(
    top_products_query,
    engine
)

top_products.to_csv(
    f"{output_dir}/top_products.csv",
    index=False
)

print("top_products.csv exported successfully.")


# 3. Customer Segments
customer_segments_query = """
SELECT
    CustomerID,
    Recency,
    Frequency,
    MonetaryValue,
    RecencyScore,
    FrequencyScore,
    MonetaryScore,
    RFM_Segment
FROM vw_CustomerRFMSegments;
"""

customer_segments = pd.read_sql(
    customer_segments_query,
    engine
)

customer_segments.to_csv(
    f"{output_dir}/customer_segments.csv",
    index=False
)

print("customer_segments.csv exported successfully.")


# Verification
print("\n--- Export Summary ---")
print("Sales Summary Rows:", len(sales_summary))
print("Top Products Rows:", len(top_products))
print("Customer Segment Rows:", len(customer_segments))