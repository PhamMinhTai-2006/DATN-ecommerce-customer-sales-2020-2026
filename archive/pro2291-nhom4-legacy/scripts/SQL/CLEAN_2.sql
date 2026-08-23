-- Tạo 4 bảng CLEAN 2 dựa trên cấu trúc của các bảng CLEAN 1.
--
-- Mục đích:
-- - CLEAN 2 chỉ lấy dữ liệu từ CLEAN 1.
-- - Không đọc trực tiếp từ SAMPLE.
-- - CLEAN 2 dùng để chuẩn hóa logic và các giá trị cần tính lại.
--
-- Quy trình:
-- SAMPLE → CLEAN 1 → CLEAN 2
--

SELECT TOP 0 *
INTO staging.dbo.customers_clean2
FROM staging.dbo.customers_clean1;

SELECT TOP 0 *
INTO staging.dbo.orders_clean2
FROM staging.dbo.orders_clean1;

SELECT TOP 0 *
INTO staging.dbo.monthly_revenue_clean2
FROM staging.dbo.monthly_revenue_clean1;

SELECT TOP 0 *
INTO staging.dbo.product_summary_clean2
FROM staging.dbo.product_summary_clean1;
GO

-- ============================================================
-- PHẦN 1: CUSTOMERS - CLEAN 2
-- Mục đích:
-- - Chuẩn hóa avg_order_value_usd.
-- - Tính lại giá trị trung bình dựa trên tổng chi tiêu và số đơn hàng.
--
-- Công thức:
-- avg_order_value_usd =
-- total_spend_usd / total_orders
--
-- Ví dụ:
-- 286.63 / 4 = 71.6575
-- Làm tròn 2 chữ số = 71.66
-- ============================================================

INSERT INTO staging.dbo.customers_clean2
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
    customer_id,
    country,
    age,
    gender,
    membership_tier,
    registration_date,
    total_orders,
    total_spend_usd,
    CASE
        WHEN total_orders > 0
        THEN CAST(
            ROUND(
                total_spend_usd / total_orders,
                2
            ) AS DECIMAL(18,2)
        )
        ELSE NULL
    END,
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
FROM staging.dbo.customers_clean1;
GO

select * from customers_clean2;

-- ============================================================
-- PHẦN 2: ORDERS - CLEAN 2
-- Mục đích:
-- - Chuẩn hóa các trường ngày tháng.
-- - Tính lại year, month và quarter từ order_date.
-- - Tính lại subtotal.
-- - Tính lại discount_amount.
-- - Tính lại tax_amount.
-- - Tính lại total_amount.
-- - Chuẩn hóa returned dựa trên order_status.
--
-- Công thức:
-- subtotal = unit_price × quantity
--
-- discount_amount =
-- subtotal × discount_pct / 100
--
-- tax_amount =
-- (subtotal - discount_amount) × tax_pct / 100
--
-- total_amount =
-- subtotal - discount_amount + shipping_fee + tax_amount
--
-- ============================================================

INSERT INTO staging.dbo.orders_clean2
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
    order_id,
    customer_id,
    order_date,

    TRY_CAST(YEAR(order_date) AS SMALLINT),

    TRY_CAST(MONTH(order_date) AS TINYINT),

    CONCAT(
        'Q',
        DATEPART(QUARTER, order_date)
    ),

    day_of_week,
    product_name,
    category,

    TRY_CAST(unit_price_usd AS DECIMAL(18,2)),

    TRY_CAST(quantity AS INT),

    CAST(
        TRY_CAST(unit_price_usd AS DECIMAL(18,2))
        *
        TRY_CAST(quantity AS DECIMAL(18,2))
        AS DECIMAL(18,2)
    ),

    TRY_CAST(discount_pct AS DECIMAL(8,2)),

    CAST(
        TRY_CAST(unit_price_usd AS DECIMAL(18,2))
        *
        TRY_CAST(quantity AS DECIMAL(18,2))
        *
        TRY_CAST(discount_pct AS DECIMAL(8,2))
        / 100.0
        AS DECIMAL(18,2)
    ),

    TRY_CAST(shipping_fee_usd AS DECIMAL(18,2)),

    TRY_CAST(tax_pct AS DECIMAL(8,2)),

    CAST(
        (
            (
                TRY_CAST(unit_price_usd AS DECIMAL(18,2))
                *
                TRY_CAST(quantity AS DECIMAL(18,2))
            )
            -
            (
                TRY_CAST(unit_price_usd AS DECIMAL(18,2))
                *
                TRY_CAST(quantity AS DECIMAL(18,2))
                *
                TRY_CAST(discount_pct AS DECIMAL(8,2))
                / 100.0
            )
        )
        *
        TRY_CAST(tax_pct AS DECIMAL(8,2))
        / 100.0
        AS DECIMAL(18,2)
    ),

    CAST(
        (
            TRY_CAST(unit_price_usd AS DECIMAL(18,2))
            *
            TRY_CAST(quantity AS DECIMAL(18,2))
        )
        -
        (
            TRY_CAST(unit_price_usd AS DECIMAL(18,2))
            *
            TRY_CAST(quantity AS DECIMAL(18,2))
            *
            TRY_CAST(discount_pct AS DECIMAL(8,2))
            / 100.0
        )
        +
        TRY_CAST(shipping_fee_usd AS DECIMAL(18,2))
        +
        (
            (
                (
                    TRY_CAST(unit_price_usd AS DECIMAL(18,2))
                    *
                    TRY_CAST(quantity AS DECIMAL(18,2))
                )
                -
                (
                    TRY_CAST(unit_price_usd AS DECIMAL(18,2))
                    *
                    TRY_CAST(quantity AS DECIMAL(18,2))
                    *
                    TRY_CAST(discount_pct AS DECIMAL(8,2))
                    / 100.0
                )
            )
            *
            TRY_CAST(tax_pct AS DECIMAL(8,2))
            / 100.0
        )
        AS DECIMAL(18,2)
    ),

    payment_method,
    device_used,

    TRY_CAST(delivery_days AS INT),

    DATEADD(
        DAY,
        TRY_CAST(delivery_days AS INT),
        order_date
    ),

    order_status,

    CASE
        WHEN order_status = 'Returned'
        THEN CAST(1 AS BIT)
        ELSE CAST(0 AS BIT)
    END,

    TRY_CAST(customer_rating AS DECIMAL(5,2)),

    TRY_CAST(
        session_duration_minutes AS DECIMAL(10,2)
    ),

    TRY_CAST(
        pages_viewed_before_purchase AS INT
    ),

    TRY_CAST(
        is_repeat_customer AS BIT
    )

FROM staging.dbo.orders_clean1
WHERE order_id IS NOT NULL;
GO

select * from orders_clean2;

-- ============================================================
-- PHẦN 3: MONTHLY_REVENUE - CLEAN 2
--
-- Lấy dữ liệu từ monthly_revenue_clean1
-- và đưa vào monthly_revenue_clean2.
--
-- Mục đích:
-- - Giữ lại các thông tin tổng hợp đã có.
-- - Chuẩn bị bảng để chuẩn hóa return_rate.
-- ============================================================

INSERT INTO staging.dbo.monthly_revenue_clean2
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
FROM staging.dbo.monthly_revenue_clean1;
GO

-- ============================================================
-- PHẦN 3.1: MONTHLY_REVENUE - CLEAN 2
--
-- Tính lại return_rate trong monthly_revenue_clean2
-- dựa trên dữ liệu orders_clean2.
--
-- Mục đích:
-- - Khắc phục trường hợp return_rate bị lưu bằng 0.
-- - Tính đúng tỷ lệ đơn hàng bị trả lại theo từng tháng.
--
-- Công thức:
-- return_rate =
-- số đơn Returned / tổng số đơn × 100
--
-- ============================================================

UPDATE MR
SET MR.return_rate =
    CAST(
        ROUND(
            100.0 * O.returned_orders
            / NULLIF(O.total_orders, 0),
            2
        ) AS DECIMAL(8,2)
    )
FROM staging.dbo.monthly_revenue_clean2 AS MR
INNER JOIN
(
    SELECT
        YEAR(order_date) AS order_year,
        MONTH(order_date) AS order_month,
        COUNT(*) AS total_orders,
        SUM(
            CASE
                WHEN order_status = 'Returned'
                THEN 1
                ELSE 0
            END
        ) AS returned_orders
    FROM staging.dbo.orders_clean2
    GROUP BY
        YEAR(order_date),
        MONTH(order_date)
) AS O
ON MR.year = O.order_year
AND MR.month = O.order_month;
GO

select * from monthly_revenue_clean2;
select * from monthly_revenue_clean1;

-- ============================================================
-- PHẦN 4: PRODUCT_SUMMARY - CLEAN 2

-- Các thao tác thực hiện:
-- - Lấy dữ liệu từ product_summary_clean1
-- - và đưa vào product_summary_clean2.
--
-- ============================================================

INSERT INTO staging.dbo.product_summary_clean2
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
    category,
    product_name,
    total_orders,
    total_revenue_usd,
    avg_price,
    avg_rating,
    return_rate,
    avg_discount_pct,
    avg_delivery_days
FROM staging.dbo.product_summary_clean1;
GO

select * from product_summary_clean2;

