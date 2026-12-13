import pandas as pd
from sqlalchemy import create_engine

db_connection = create_engine(
    "sqlite:///../sql/ecommerce_analytics.db"
)

print("Connected to database successfully.")


# ------------------------------------------
# Query 1: Monthly Sales
# ------------------------------------------

monthly_sales_query = """
SELECT
    strftime('%Y-%m', InvoiceDate) AS SalesMonth,
    ROUND(SUM(TotalPrice), 2) AS MonthlyTotalSales,
    COUNT(DISTINCT InvoiceNo) AS MonthlyOrderCount
FROM sales_data
GROUP BY SalesMonth
ORDER BY SalesMonth;
"""

monthly_sales = pd.read_sql(
    monthly_sales_query,
    db_connection
)

print("\n--- Monthly Sales ---")
print(monthly_sales)


# ------------------------------------------
# Query 2: Top 10 Products
# ------------------------------------------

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
    db_connection
)

print("\n--- Top 10 Products ---")
print(top_products)