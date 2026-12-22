
-- ==========================================
-- E-COMMERCE SALES ANALYTICS
-- SQL BUSINESS ANALYSIS
-- ==========================================

-- QUERY 1: Monthly revenue
SELECT
    SUBSTR(InvoiceDate, 1, 7) AS sales_month,
    ROUND(SUM(Revenue), 2) AS monthly_revenue
FROM sales
WHERE IsStandardSale = 1
GROUP BY SUBSTR(InvoiceDate, 1, 7)
ORDER BY sales_month;


-- QUERY 2: Top 10 best-selling products
SELECT
    StockCode,
    Description,
    SUM(Quantity) AS units_sold,
    ROUND(SUM(Revenue), 2) AS total_revenue
FROM sales
WHERE IsStandardSale = 1
GROUP BY StockCode, Description
ORDER BY units_sold DESC
LIMIT 10;


-- QUERY 3: Revenue by country
SELECT
    Country,
    ROUND(SUM(Revenue), 2) AS total_revenue
FROM sales
WHERE IsStandardSale = 1
GROUP BY Country
ORDER BY total_revenue DESC;


-- QUERY 4: Top 10 customers by revenue
SELECT
    CustomerID,
    ROUND(SUM(Revenue), 2) AS total_revenue,
    COUNT(DISTINCT InvoiceNo) AS total_orders
FROM sales
WHERE IsStandardSale = 1
  AND CustomerID IS NOT NULL
GROUP BY CustomerID
ORDER BY total_revenue DESC
LIMIT 10;


-- QUERY 5: Overall sales KPIs
SELECT
    COUNT(DISTINCT InvoiceNo) AS total_orders,
    COUNT(DISTINCT CustomerID) AS unique_customers,
    COUNT(DISTINCT StockCode) AS unique_products,
    SUM(Quantity) AS total_units_sold,
    ROUND(SUM(Revenue), 2) AS total_revenue,
    ROUND(
        SUM(Revenue) / COUNT(DISTINCT InvoiceNo), 2
    ) AS average_order_value
FROM sales
WHERE IsStandardSale = 1;


-- QUERY 6: Check dataset date range
SELECT
    MIN(InvoiceDate) AS first_transaction,
    MAX(InvoiceDate) AS last_transaction
FROM sales;


-- QUERY 7: Investigate unusually large transactions
SELECT
    InvoiceNo,
    StockCode,
    Description,
    Quantity,
    UnitPrice,
    Revenue,
    InvoiceDate,
    Country
FROM sales
WHERE ABS(Quantity) > 1000
ORDER BY ABS(Quantity) DESC
LIMIT 20;


-- QUERY 8: Check monthly invoice counts
SELECT
    SUBSTR(InvoiceDate, 1, 7) AS sales_month,
    COUNT(DISTINCT InvoiceNo) AS invoice_count,
    ROUND(SUM(Revenue), 2) AS revenue
FROM sales
WHERE IsStandardSale = 1
GROUP BY sales_month
ORDER BY sales_month;


-- QUERY 9: Gross sales, cancellations and net product revenue
SELECT
    ROUND(SUM(
        CASE
            WHEN IsStandardSale = 1 THEN Revenue
            ELSE 0
        END
    ), 2) AS gross_sales,

    ROUND(SUM(
        CASE
            WHEN IsCancellation = 1 THEN Revenue
            ELSE 0
        END
    ), 2) AS cancellation_revenue,

    ROUND(SUM(
        CASE
            WHEN UnitPrice > 0
             AND IsBadDebtAdjustment = 0
            THEN Revenue
            ELSE 0
        END
    ), 2) AS net_product_revenue
FROM sales;


-- QUERY 10: Top 10 products by net revenue
SELECT
    StockCode,
    Description,
    SUM(Quantity) AS net_units,
    ROUND(SUM(Revenue), 2) AS net_revenue
FROM sales
WHERE UnitPrice > 0
  AND IsBadDebtAdjustment = 0
GROUP BY StockCode, Description
ORDER BY net_revenue DESC
LIMIT 10;


-- QUERY 11: Monthly net product revenue
SELECT
    SUBSTR(InvoiceDate, 1, 7) AS sales_month,
    ROUND(SUM(Revenue), 2) AS net_revenue
FROM sales
WHERE UnitPrice > 0
  AND IsBadDebtAdjustment = 0
GROUP BY sales_month
ORDER BY sales_month;


