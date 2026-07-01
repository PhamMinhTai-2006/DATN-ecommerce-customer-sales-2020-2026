/*
Business KPI queries for DATN ecommerce project.
Use these queries in SSMS to validate results and support Power BI/report writing.
*/

USE DATN_Ecommerce;
GO

-- 1. Overall KPI snapshot.
SELECT
    COUNT(*) AS total_orders,
    COUNT(DISTINCT customer_id) AS total_customers,
    CAST(SUM(total_amount_usd) AS DECIMAL(18, 2)) AS total_revenue_usd,
    CAST(AVG(total_amount_usd) AS DECIMAL(18, 2)) AS avg_order_value_usd,
    SUM(CASE WHEN returned = 1 THEN 1 ELSE 0 END) AS returned_orders,
    CAST(100.0 * SUM(CASE WHEN returned = 1 THEN 1 ELSE 0 END) / COUNT(*) AS DECIMAL(10, 2)) AS return_rate_pct,
    SUM(CASE WHEN has_rating = 0 THEN 1 ELSE 0 END) AS missing_rating_orders,
    CAST(100.0 * SUM(CASE WHEN has_rating = 0 THEN 1 ELSE 0 END) / COUNT(*) AS DECIMAL(10, 2)) AS missing_rating_pct,
    MIN(order_date) AS date_min,
    MAX(order_date) AS date_max
FROM dbo.fact_orders;
GO

-- 2. Revenue by year and month.
SELECT
    d.[year],
    d.[month],
    d.year_month,
    COUNT(*) AS orders,
    CAST(SUM(f.total_amount_usd) AS DECIMAL(18, 2)) AS revenue_usd,
    CAST(AVG(f.total_amount_usd) AS DECIMAL(18, 2)) AS avg_order_value_usd
FROM dbo.fact_orders f
JOIN dbo.dim_date d ON f.order_date_key = d.date_key
GROUP BY d.[year], d.[month], d.year_month
ORDER BY d.[year], d.[month];
GO

-- 3. Revenue by product category.
SELECT
    p.category,
    COUNT(*) AS orders,
    CAST(SUM(f.total_amount_usd) AS DECIMAL(18, 2)) AS revenue_usd,
    CAST(AVG(f.total_amount_usd) AS DECIMAL(18, 2)) AS avg_order_value_usd,
    CAST(100.0 * SUM(CASE WHEN f.returned = 1 THEN 1 ELSE 0 END) / COUNT(*) AS DECIMAL(10, 2)) AS return_rate_pct
FROM dbo.fact_orders f
JOIN dbo.dim_products p ON f.product_key = p.product_key
GROUP BY p.category
ORDER BY revenue_usd DESC;
GO

-- 4. Customer segment performance.
SELECT
    c.spend_segment,
    c.membership_tier,
    COUNT(*) AS orders,
    COUNT(DISTINCT f.customer_id) AS customers,
    CAST(SUM(f.total_amount_usd) AS DECIMAL(18, 2)) AS revenue_usd,
    CAST(AVG(f.total_amount_usd) AS DECIMAL(18, 2)) AS avg_order_value_usd
FROM dbo.fact_orders f
JOIN dbo.dim_customers c ON f.customer_id = c.customer_id
GROUP BY c.spend_segment, c.membership_tier
ORDER BY revenue_usd DESC;
GO

-- 5. Device and payment analysis.
SELECT
    dev.device_used,
    pay.payment_method,
    COUNT(*) AS orders,
    CAST(SUM(f.total_amount_usd) AS DECIMAL(18, 2)) AS revenue_usd,
    CAST(AVG(f.session_duration_minutes) AS DECIMAL(10, 2)) AS avg_session_duration_minutes,
    CAST(AVG(CAST(f.pages_viewed_before_purchase AS DECIMAL(10, 2))) AS DECIMAL(10, 2)) AS avg_pages_viewed_before_purchase
FROM dbo.fact_orders f
JOIN dbo.dim_device dev ON f.device_key = dev.device_key
JOIN dbo.dim_payment pay ON f.payment_key = pay.payment_key
GROUP BY dev.device_used, pay.payment_method
ORDER BY revenue_usd DESC;
GO

-- 6. Rating behavior.
SELECT
    rating_status,
    COUNT(*) AS orders,
    CAST(AVG(customer_rating) AS DECIMAL(10, 2)) AS avg_customer_rating,
    CAST(SUM(total_amount_usd) AS DECIMAL(18, 2)) AS revenue_usd
FROM dbo.fact_orders
GROUP BY rating_status
ORDER BY orders DESC;
GO
