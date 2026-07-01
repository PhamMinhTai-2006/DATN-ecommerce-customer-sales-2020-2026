/*
Validation queries after importing processed CSV files into SQL Server.
Run in SSMS after completing the import guide.
*/

USE DATN_Ecommerce;
GO

-- 1. Row counts: compare with data/processed CSV outputs.
SELECT 'dim_customers' AS table_name, COUNT(*) AS row_count FROM dbo.dim_customers
UNION ALL SELECT 'dim_products', COUNT(*) FROM dbo.dim_products
UNION ALL SELECT 'dim_date', COUNT(*) FROM dbo.dim_date
UNION ALL SELECT 'dim_payment', COUNT(*) FROM dbo.dim_payment
UNION ALL SELECT 'dim_device', COUNT(*) FROM dbo.dim_device
UNION ALL SELECT 'fact_orders', COUNT(*) FROM dbo.fact_orders;
GO

-- 2. Duplicate key checks.
SELECT 'fact_orders.order_id' AS check_name, COUNT(*) - COUNT(DISTINCT order_id) AS duplicate_count FROM dbo.fact_orders
UNION ALL SELECT 'dim_customers.customer_id', COUNT(*) - COUNT(DISTINCT customer_id) FROM dbo.dim_customers
UNION ALL SELECT 'dim_products.product_key', COUNT(*) - COUNT(DISTINCT product_key) FROM dbo.dim_products
UNION ALL SELECT 'dim_date.date_key', COUNT(*) - COUNT(DISTINCT date_key) FROM dbo.dim_date
UNION ALL SELECT 'dim_payment.payment_key', COUNT(*) - COUNT(DISTINCT payment_key) FROM dbo.dim_payment
UNION ALL SELECT 'dim_device.device_key', COUNT(*) - COUNT(DISTINCT device_key) FROM dbo.dim_device;
GO

-- 3. Business rule checks imported from Python audit columns.
SELECT
    SUM(CASE WHEN subtotal_check = 0 THEN 1 ELSE 0 END) AS subtotal_formula_failed_rows,
    SUM(CASE WHEN total_amount_check = 0 THEN 1 ELSE 0 END) AS total_amount_formula_failed_rows
FROM dbo.fact_orders;
GO

-- 4. Foreign key coverage check.
SELECT
    SUM(CASE WHEN c.customer_id IS NULL THEN 1 ELSE 0 END) AS missing_customer_fk,
    SUM(CASE WHEN p.product_key IS NULL THEN 1 ELSE 0 END) AS missing_product_fk,
    SUM(CASE WHEN d.date_key IS NULL THEN 1 ELSE 0 END) AS missing_date_fk,
    SUM(CASE WHEN pay.payment_key IS NULL THEN 1 ELSE 0 END) AS missing_payment_fk,
    SUM(CASE WHEN dev.device_key IS NULL THEN 1 ELSE 0 END) AS missing_device_fk
FROM dbo.fact_orders f
LEFT JOIN dbo.dim_customers c ON f.customer_id = c.customer_id
LEFT JOIN dbo.dim_products p ON f.product_key = p.product_key
LEFT JOIN dbo.dim_date d ON f.order_date_key = d.date_key
LEFT JOIN dbo.dim_payment pay ON f.payment_key = pay.payment_key
LEFT JOIN dbo.dim_device dev ON f.device_key = dev.device_key;
GO

-- 5. Date range check.
SELECT
    MIN(order_date) AS min_order_date,
    MAX(order_date) AS max_order_date,
    MIN(delivery_date) AS min_delivery_date,
    MAX(delivery_date) AS max_delivery_date
FROM dbo.fact_orders;
GO
