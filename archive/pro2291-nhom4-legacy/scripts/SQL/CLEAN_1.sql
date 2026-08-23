-- ============================================================
-- PHẦN 1: CUSTOMERS - CLEAN 1
-- Mục đích:
-- Tạo bảng customers_clean1 để lưu dữ liệu khách hàng
-- sau bước làm sạch ban đầu.
-- ============================================================

SELECT TOP 0

    CAST(customer_id AS NVARCHAR(20)) AS customer_id,

    CAST(country AS NVARCHAR(100)) AS country,

    CAST(age AS INT) AS age,

    CAST(gender AS NVARCHAR(20)) AS gender,

    CAST(membership_tier AS NVARCHAR(30)) AS membership_tier,

    CAST(registration_date AS DATE) AS registration_date,

    CAST(total_orders AS INT) AS total_orders,

    CAST(total_spend_usd / 100.0 AS DECIMAL(18,2))
        AS total_spend_usd,

    CAST(avg_order_value_usd / 100.0 AS DECIMAL(18,2))
        AS avg_order_value_usd,

    CAST(days_since_last_purchase AS INT)
        AS days_since_last_purchase,

    CAST(preferred_category AS NVARCHAR(100))
        AS preferred_category,

    CAST(preferred_device AS NVARCHAR(30))
        AS preferred_device,

    CAST(preferred_payment_method AS NVARCHAR(50))
        AS preferred_payment_method,

    CAST(acquisition_channel AS NVARCHAR(50))
        AS acquisition_channel,

    CAST(reviews_given AS INT) AS reviews_given,

    CAST(avg_review_score / 100.0 AS DECIMAL(5,2))
        AS avg_review_score,

    CAST(returns_made AS INT) AS returns_made,

    CAST(wishlist_items AS INT) AS wishlist_items,

    CAST(newsletter_subscribed AS BIT)
        AS newsletter_subscribed,

    CAST(churned AS BIT) AS churned

INTO staging.dbo.customers_clean1

FROM sample.dbo.customers;
GO

/* ============================================================
   CUSTOMERS - INSERT CLEAN 1

--
-- Clean 1 tập trung vào:
-- - Chuẩn hóa kiểu dữ liệu
-- - Loại bỏ khoảng trắng thừa
-- - Loại bỏ các dòng thiếu customer_id
-- - Chưa thực hiện các phép tính hoặc biến đổi nghiệp vụ.
============================================================ */

INSERT INTO staging.dbo.customers_clean1
(
    customer_id,
    country,
    age,
    gender,
    membership_tier,
    registration_date,
    total_orders,
    total_spend_usd,
    avg_order_value_usd,
    days_since_last_purchase,
    preferred_category,
    preferred_device,
    preferred_payment_method,
    acquisition_channel,
    reviews_given,
    avg_review_score,
    returns_made,
    wishlist_items,
    newsletter_subscribed,
    churned
)
SELECT
    LTRIM(RTRIM(CAST(customer_id AS NVARCHAR(20)))),

    LTRIM(RTRIM(CAST(country AS NVARCHAR(100)))),

    TRY_CONVERT(INT, age),

    LTRIM(RTRIM(CAST(gender AS NVARCHAR(20)))),

    LTRIM(RTRIM(CAST(membership_tier AS NVARCHAR(30)))),

    TRY_CONVERT(DATE, registration_date),

    TRY_CONVERT(INT, total_orders),

    CAST(total_spend_usd AS DECIMAL(18,2)),

    CAST(avg_order_value_usd AS DECIMAL(18,2)),

    TRY_CONVERT(INT, days_since_last_purchase),

    LTRIM(RTRIM(CAST(preferred_category AS NVARCHAR(100)))),

    LTRIM(RTRIM(CAST(preferred_device AS NVARCHAR(30)))),

    LTRIM(RTRIM(CAST(preferred_payment_method AS NVARCHAR(50)))),

    LTRIM(RTRIM(CAST(acquisition_channel AS NVARCHAR(50)))),

    TRY_CONVERT(INT, reviews_given),

    CAST(avg_review_score AS DECIMAL(5,2)),

    TRY_CONVERT(INT, returns_made),

    TRY_CONVERT(INT, wishlist_items),

    TRY_CONVERT(BIT, newsletter_subscribed),

    TRY_CONVERT(BIT, churned)

FROM sample.dbo.customers
WHERE customer_id IS NOT NULL;
GO


Select * from customers_clean1;




-- ============================================================
-- PHẦN 2: ORDERS - CLEAN 1
-- Mục đích:
-- Tạo bảng orders_clean1 để lưu dữ liệu đơn hàng sau bước
-- làm sạch ban đầu.
--
-- Các thao tác thực hiện:
-- - LTRIM/RTRIM: loại bỏ khoảng trắng thừa.
-- - TRY_CAST: chuyển dữ liệu về đúng kiểu dữ liệu.
-- - DECIMAL: chuẩn hóa các cột số thập phân.
-- - DATE: chuẩn hóa ngày tháng.
-- - WHERE order_id IS NOT NULL: loại bỏ đơn hàng không có mã.
-- - WHERE customer_id IS NOT NULL: loại bỏ đơn hàng không có khách hàng.
--
-- ============================================================

SELECT TOP 0 *
INTO staging.dbo.orders_clean1
FROM sample.dbo.orders;
GO

INSERT INTO staging.dbo.orders_clean1
(
    order_id,
    customer_id,
    order_date,
    year,
    month,
    quarter,
    day_of_week,
    product_name,
    category,
    unit_price_usd,
    quantity,
    subtotal_usd,
    discount_pct,
    discount_amount_usd,
    shipping_fee_usd,
    tax_pct,
    tax_amount_usd,
    total_amount_usd,
    payment_method,
    device_used,
    delivery_days,
    delivery_date,
    order_status,
    returned,
    customer_rating,
    session_duration_minutes,
    pages_viewed_before_purchase,
    is_repeat_customer
)
SELECT
    LTRIM(RTRIM(TRY_CAST(order_id AS NVARCHAR(20)))),
    LTRIM(RTRIM(TRY_CAST(customer_id AS NVARCHAR(20)))),
    TRY_CAST(order_date AS DATE),
    TRY_CAST(year AS INT),
    TRY_CAST(month AS INT),
    LTRIM(RTRIM(TRY_CAST(quarter AS NVARCHAR(5)))),
    LTRIM(RTRIM(TRY_CAST(day_of_week AS NVARCHAR(20)))),
    LTRIM(RTRIM(TRY_CAST(product_name AS NVARCHAR(200)))),
    LTRIM(RTRIM(TRY_CAST(category AS NVARCHAR(100)))),
    TRY_CAST(unit_price_usd AS DECIMAL(18,2)),
    TRY_CAST(quantity AS INT),
    TRY_CAST(subtotal_usd AS DECIMAL(18,2)),
    TRY_CAST(discount_pct AS DECIMAL(8,2)),
    TRY_CAST(discount_amount_usd AS DECIMAL(18,2)),
    TRY_CAST(shipping_fee_usd AS DECIMAL(18,2)),
    TRY_CAST(tax_pct AS DECIMAL(8,2)),
    TRY_CAST(tax_amount_usd AS DECIMAL(18,2)),
    TRY_CAST(total_amount_usd AS DECIMAL(18,2)),
    LTRIM(RTRIM(TRY_CAST(payment_method AS NVARCHAR(50)))),
    LTRIM(RTRIM(TRY_CAST(device_used AS NVARCHAR(30)))),
    TRY_CAST(delivery_days AS INT),
    TRY_CAST(delivery_date AS DATE),
    LTRIM(RTRIM(TRY_CAST(order_status AS NVARCHAR(30)))),
    TRY_CAST(returned AS BIT),
    TRY_CAST(customer_rating AS DECIMAL(5,2)),
    TRY_CAST(session_duration_minutes AS DECIMAL(10,2)),
    TRY_CAST(pages_viewed_before_purchase AS INT),
    TRY_CAST(is_repeat_customer AS BIT)
FROM sample.dbo.orders
WHERE order_id IS NOT NULL
  AND customer_id IS NOT NULL;
GO

select * from orders_clean1;



-- ============================================================
-- PHẦN 3: MONTHLY_REVENUE - CLEAN 1
-- Mục đích:
-- Tạo bảng monthly_revenue_clean1 và làm sạch dữ liệu
-- tổng hợp doanh thu theo tháng.

-- Các thao tác thực hiện:
-- - TRY_CAST: chuyển dữ liệu về đúng kiểu dữ liệu.
-- - LTRIM/RTRIM: loại bỏ khoảng trắng thừa.
-- - DECIMAL: chuẩn hóa các cột số thập phân.
--
-- ============================================================

SELECT TOP 0 *
INTO staging.dbo.monthly_revenue_clean1
FROM sample.dbo.monthly_revenue;
GO

INSERT INTO staging.dbo.monthly_revenue_clean1
(
    year,
    month,
    quarter,
    orders,
    revenue_usd,
    avg_order_value,
    avg_discount_pct,
    return_rate,
    unique_customers,
    new_customers
)
SELECT
    TRY_CAST(year AS INT),
    TRY_CAST(month AS INT),
    LTRIM(RTRIM(TRY_CAST(quarter AS NVARCHAR(5)))),
    TRY_CAST(orders AS INT),
    TRY_CAST(revenue_usd AS DECIMAL(18,2)),
    TRY_CAST(avg_order_value AS DECIMAL(18,2)),
    TRY_CAST(avg_discount_pct AS DECIMAL(8,2)),
    TRY_CAST(return_rate AS DECIMAL(8,2)),
    TRY_CAST(unique_customers AS INT),
    TRY_CAST(new_customers AS INT)
FROM sample.dbo.monthly_revenue;
GO

Select * from monthly_revenue_clean1;


-- ============================================================
-- PHẦN 4: PRODUCT_SUMMARY - CLEAN 1

-- Các thao tác thực hiện:
-- - TRY_CAST: chuyển dữ liệu về đúng kiểu dữ liệu.
-- - LTRIM/RTRIM: loại bỏ khoảng trắng thừa.
-- - DECIMAL: chuẩn hóa các cột số thập phân.
--
-- ============================================================

SELECT TOP 0 *
INTO staging.dbo.product_summary_clean1
FROM sample.dbo.product_summary;
GO

INSERT INTO staging.dbo.product_summary_clean1
(
    category,
    product_name,
    total_orders,
    total_revenue_usd,
    avg_price,
    avg_rating,
    return_rate,
    avg_discount_pct,
    avg_delivery_days
)
SELECT
    LTRIM(RTRIM(TRY_CAST(category AS NVARCHAR(100)))),
    LTRIM(RTRIM(TRY_CAST(product_name AS NVARCHAR(200)))),
    TRY_CAST(total_orders AS INT),
    TRY_CAST(total_revenue_usd AS DECIMAL(18,2)),
    TRY_CAST(avg_price AS DECIMAL(18,2)),
    TRY_CAST(avg_rating AS DECIMAL(5,2)),
    TRY_CAST(return_rate AS DECIMAL(8,2)),
    TRY_CAST(avg_discount_pct AS DECIMAL(8,2)),
    TRY_CAST(avg_delivery_days AS DECIMAL(8,2))
FROM sample.dbo.product_summary;
GO

select * from product_summary_clean1;