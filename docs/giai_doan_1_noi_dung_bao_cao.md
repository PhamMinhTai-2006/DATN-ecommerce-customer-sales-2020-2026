# Nội dung báo cáo giai đoạn 1

## 1. Giới thiệu dự án

### 1.1 Tên đề tài

**Hành vi khách hàng và doanh số bán hàng trong thương mại điện tử giai đoạn 2020-2026**

### 1.2 Lý do chọn đề tài

Trong bối cảnh thương mại điện tử phát triển mạnh, doanh nghiệp cần theo dõi doanh số bán hàng, hành vi khách hàng, hiệu quả sản phẩm và tỷ lệ hoàn trả để đưa ra quyết định kinh doanh phù hợp. Tuy nhiên, dữ liệu thường được lưu trữ ở nhiều file hoặc hệ thống khác nhau, gây khó khăn cho việc phân tích tổng thể. Vì vậy, dự án tập trung xây dựng hệ thống dữ liệu và báo cáo phân tích nhằm biến dữ liệu thô thành thông tin có giá trị phục vụ quản lý.

### 1.3 Mục tiêu dự án

- Thu thập và tổng hợp dữ liệu thương mại điện tử giai đoạn 2020-2026.
- Kiểm tra chất lượng dữ liệu đầu vào.
- Làm sạch và chuyển đổi dữ liệu hoàn toàn bằng Python.
- Thiết kế lại mô hình dữ liệu theo dạng Star Schema.
- Chuẩn bị dữ liệu sạch cho Power BI.
- Hỗ trợ phân tích doanh thu, khách hàng, sản phẩm và hành vi mua hàng.

## 2. Thu thập và mô tả dữ liệu

Dữ liệu đầu vào gồm 4 file CSV:

| File | Số dòng | Nội dung | Vai trò |
|---|---:|---|---|
| `orders.csv` | 25,000 | Chi tiết đơn hàng | Bảng giao dịch chính |
| `customers.csv` | 8,000 | Thông tin khách hàng | Phân tích khách hàng |
| `product_summary.csv` | 140 | Tổng hợp sản phẩm | Phân tích sản phẩm |
| `monthly_revenue.csv` | 75 | Doanh thu theo tháng | Đối chiếu xu hướng doanh thu |

## 3. Kiểm tra chất lượng dữ liệu

Các tiêu chí kiểm tra gồm:

- Kiểm tra thiếu dữ liệu.
- Kiểm tra trùng khóa chính.
- Kiểm tra đúng kiểu dữ liệu.
- Kiểm tra công thức tính tiền.
- Kiểm tra liên kết giữa đơn hàng và khách hàng.
- Kiểm tra liên kết giữa đơn hàng và sản phẩm.

Kết quả chính:

| Kiểm tra | Kết quả |
|---|---|
| `order_id` có duy nhất không | Đạt |
| `customer_id` có duy nhất không | Đạt |
| Công thức `subtotal = unit_price * quantity` | Đạt |
| Công thức `total = subtotal - discount + shipping + tax` | Đạt |
| Đơn hàng liên kết được với khách hàng | Đạt |
| Đơn hàng liên kết được với sản phẩm | Đạt |
| `customer_rating` bị thiếu | 15,749 dòng / 25,000 dòng |

### Vấn đề dữ liệu quan trọng

Trường `customer_rating` bị thiếu khoảng **63%**. Đây không phải lỗi nghiêm trọng mà là đặc điểm nghiệp vụ, vì không phải khách hàng nào cũng đánh giá sau khi mua hàng. Do đó, dự án không xóa các dòng này mà tạo thêm cột `has_rating` và `rating_status` để phân tích riêng nhóm đơn hàng có đánh giá.

## 4. Làm sạch và chuyển đổi dữ liệu bằng Python

Các bước xử lý chính:

1. Chuẩn hóa khoảng trắng trong các cột dạng text.
2. Chuyển `order_date`, `delivery_date`, `registration_date` về kiểu ngày tháng.
3. Chuyển các cột doanh thu, giá, thuế, giảm giá về kiểu số.
4. Chuyển các cột cờ như `returned`, `churned`, `is_repeat_customer` về dạng số nguyên 0/1.
5. Kiểm tra công thức tiền bằng Python.
6. Tạo cột `has_rating` để đánh dấu đơn hàng có đánh giá.
7. Tạo cột `rating_status` gồm `Rated` và `Not rated`.
8. Tạo các cột trạng thái đơn hàng như `is_delivered`, `is_cancelled`, `is_processing`, `is_returned_order`.
9. Tạo khóa ngày `order_date_key` để liên kết với bảng thời gian.
10. Tạo nhóm tuổi `age_group` và phân khúc chi tiêu `spend_segment` cho khách hàng.

## 5. Thiết kế lại hệ thống dữ liệu

Sau khi làm sạch, dữ liệu được thiết kế lại theo mô hình Star Schema:

```text
FactOrders
 ├── DimCustomer
 ├── DimProduct
 ├── DimDate
 ├── DimPayment
 └── DimDevice
```

### 5.1 FactOrders

Bảng trung tâm chứa thông tin giao dịch:

- order_id
- customer_id
- product_key
- order_date_key
- quantity
- unit_price_usd
- subtotal_usd
- discount_amount_usd
- shipping_fee_usd
- tax_amount_usd
- total_amount_usd
- payment_key
- device_key
- delivery_days
- order_status
- returned
- customer_rating
- has_rating

### 5.2 DimCustomer

Chứa thông tin khách hàng:

- customer_id
- country
- age
- age_group
- gender
- membership_tier
- registration_date
- preferred_category
- preferred_device
- preferred_payment_method
- acquisition_channel
- churned
- customer_status
- spend_segment

### 5.3 DimProduct

Chứa thông tin sản phẩm:

- product_key
- product_name
- category
- avg_price
- avg_rating
- return_rate
- avg_discount_pct
- avg_delivery_days

### 5.4 DimDate

Chứa thông tin ngày tháng:

- date_key
- date
- year
- quarter
- month
- month_name
- year_month
- day_of_week

### 5.5 DimPayment và DimDevice

Hai bảng này chuẩn hóa phương thức thanh toán và thiết bị mua hàng để dùng làm bộ lọc trong Power BI.

## 6. Kết quả giai đoạn 1

Sau giai đoạn 1, dự án đã hoàn thành:

- Tổ chức dữ liệu gốc trong thư mục `data/raw`.
- Xây dựng pipeline Python trong `src/build_data_model.py`.
- Làm sạch và chuẩn hóa dữ liệu bằng Python.
- Tạo bộ dữ liệu sạch trong `data/processed`.
- Tạo báo cáo chất lượng dữ liệu trong `reports`.
- Thiết kế mô hình dữ liệu Star Schema phục vụ Power BI.

## 7. Hướng phát triển giai đoạn tiếp theo

- Import các bảng đã xử lý vào Power BI.
- Thiết lập relationship giữa FactOrders và các bảng Dimension.
- Tạo các measure DAX như Total Revenue, Total Orders, Average Order Value, Return Rate, Churn Rate.
- Xây dựng dashboard tổng quan, dashboard khách hàng, dashboard sản phẩm và dashboard hành vi mua hàng.
- Hoàn thiện báo cáo Word và slide bảo vệ.
