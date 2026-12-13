-- ==========================================
-- 1. Monthly Sales and Order Count
-- ==========================================

SELECT
    strftime('%Y-%m', InvoiceDate) AS SalesMonth,
    ROUND(SUM(TotalPrice), 2) AS MonthlyTotalSales,
    COUNT(DISTINCT InvoiceNo) AS MonthlyOrderCount
FROM sales_data
GROUP BY SalesMonth
ORDER BY SalesMonth;


-- ==========================================
-- 2. Top 10 Products by Sales Value
-- ==========================================

SELECT
    StockCode,
    Description,
    ROUND(SUM(TotalPrice), 2) AS TotalSalesValue,
    SUM(Quantity) AS TotalQuantitySold
FROM sales_data
GROUP BY StockCode, Description
ORDER BY TotalSalesValue DESC
LIMIT 10;