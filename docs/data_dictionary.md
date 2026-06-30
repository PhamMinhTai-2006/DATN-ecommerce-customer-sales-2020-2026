# Data Dictionary

## Raw datasets

### orders.csv

| Cột | Ý nghĩa |
|---|---|
| order_id | Mã đơn hàng |
| customer_id | Mã khách hàng |
| order_date | Ngày đặt hàng |
| year, month, quarter, day_of_week | Thông tin thời gian |
| product_name | Tên sản phẩm |
| category | Danh mục sản phẩm |
| unit_price_usd | Đơn giá USD |
| quantity | Số lượng |
| subtotal_usd | Thành tiền trước giảm giá/thuế/phí |
| discount_pct | Phần trăm giảm giá |
| discount_amount_usd | Số tiền giảm giá |
| shipping_fee_usd | Phí vận chuyển |
| tax_pct | Phần trăm thuế |
| tax_amount_usd | Số tiền thuế |
| total_amount_usd | Tổng tiền thanh toán |
| payment_method | Phương thức thanh toán |
| device_used | Thiết bị mua hàng |
| delivery_days | Số ngày giao hàng |
| delivery_date | Ngày giao hàng |
| order_status | Trạng thái đơn hàng |
| returned | Đơn hàng có hoàn trả hay không |
| customer_rating | Đánh giá của khách hàng |
| session_duration_minutes | Thời lượng phiên mua hàng |
| pages_viewed_before_purchase | Số trang đã xem trước khi mua |
| is_repeat_customer | Khách hàng mua lặp lại hay không |

### customers.csv

| Cột | Ý nghĩa |
|---|---|
| customer_id | Mã khách hàng |
| country | Quốc gia |
| age | Tuổi |
| gender | Giới tính |
| membership_tier | Hạng thành viên |
| registration_date | Ngày đăng ký |
| total_orders | Tổng số đơn hàng của khách hàng |
| total_spend_usd | Tổng chi tiêu USD |
| avg_order_value_usd | Giá trị đơn hàng trung bình |
| days_since_last_purchase | Số ngày từ lần mua gần nhất |
| preferred_category | Danh mục ưa thích |
| preferred_device | Thiết bị ưa thích |
| preferred_payment_method | Phương thức thanh toán ưa thích |
| acquisition_channel | Kênh thu hút khách hàng |
| reviews_given | Số lượt đánh giá đã viết |
| avg_review_score | Điểm đánh giá trung bình |
| returns_made | Số lần hoàn trả |
| wishlist_items | Số sản phẩm trong wishlist |
| newsletter_subscribed | Có đăng ký nhận tin hay không |
| churned | Khách hàng đã rời bỏ hay chưa |

## Processed model

### fact_orders.csv

Bảng giao dịch trung tâm, dùng để tính doanh thu, đơn hàng, hoàn trả, giao hàng và hành vi mua.

### dim_customers.csv

Bảng chiều khách hàng, dùng để phân tích theo quốc gia, giới tính, nhóm tuổi, hạng thành viên, kênh thu hút và churn.

### dim_products.csv

Bảng chiều sản phẩm, dùng để phân tích theo sản phẩm và danh mục.

### dim_date.csv

Bảng chiều thời gian, dùng để phân tích theo ngày, tháng, quý, năm.

### dim_payment.csv

Bảng chiều phương thức thanh toán.

### dim_device.csv

Bảng chiều thiết bị mua hàng.
