# Nội dung báo cáo hiện tại

## 1. Giới thiệu dự án

### 1.1 Tên đề tài

**Hành vi khách hàng và doanh số bán hàng trong thương mại điện tử**

### 1.2 Lý do chọn đề tài

Doanh nghiệp thương mại điện tử cần theo dõi doanh thu, đơn hàng, khách hàng, sản phẩm và tỷ lệ hoàn trả. Nếu dữ liệu nằm rời rạc ở nhiều file, việc tổng hợp và phân tích sẽ mất thời gian, dễ sai số và khó kiểm chứng.

Dự án này xây dựng một quy trình xử lý dữ liệu từ CSV ban đầu đến bộ dữ liệu sạch. Sau đó dữ liệu được tổ chức lại theo mô hình Fact/Dimension để dùng cho SQL Server và Power BI.

### 1.3 Mục tiêu dự án

- Thu thập và tổ chức dữ liệu thương mại điện tử từ các file CSV.
- Kiểm tra chất lượng dữ liệu đầu vào.
- Làm sạch và chuyển đổi dữ liệu bằng Python.
- Thiết kế lại dữ liệu theo mô hình Star Schema.
- Lưu trữ dữ liệu đã xử lý trong SQL Server.
- Chuẩn bị dữ liệu cho Power BI.
- Phân tích doanh thu, khách hàng, sản phẩm và hành vi mua hàng.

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

- Thiếu dữ liệu.
- Trùng khóa chính.
- Sai kiểu dữ liệu.
- Sai công thức tính tiền.
- Đơn hàng không liên kết được với khách hàng.
- Đơn hàng không liên kết được với sản phẩm.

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

### Vấn đề dữ liệu cần xử lý

Trường `customer_rating` bị thiếu khoảng **63%**. Nhóm không xóa các dòng này vì đây là trường hợp có thể gặp trong thực tế: nhiều khách hàng mua hàng nhưng không để lại đánh giá.

Cách xử lý là giữ nguyên dữ liệu đơn hàng, sau đó tạo thêm:

- `has_rating`: đánh dấu đơn hàng có hoặc không có đánh giá.
- `rating_status`: phân nhóm `Rated` và `Not rated` để dùng khi phân tích.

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

Sau khi làm sạch, dữ liệu được đưa về mô hình Star Schema:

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

Hai bảng này chuẩn hóa phương thức thanh toán và thiết bị mua hàng để dùng làm bộ lọc trong báo cáo.

## 6. Lưu trữ dữ liệu trong SQL Server

Dữ liệu đã xử lý được nạp vào SQL Server với database `DATN_Ecommerce`.

Các bảng trong database:

- `fact_orders`
- `dim_customers`
- `dim_products`
- `dim_date`
- `dim_payment`
- `dim_device`

Sau khi nạp dữ liệu, nhóm kiểm tra lại số dòng, khóa chính, khóa ngoại và một số KPI chính bằng SQL.

## 7. Chuẩn bị dashboard Power BI

Dữ liệu từ SQL Server hoặc file CSV đã xử lý được dùng để dựng dashboard Power BI.

Các trang dashboard dự kiến:

- Tổng quan kinh doanh.
- Phân tích khách hàng.
- Phân tích sản phẩm và hoàn trả.
- Phân tích hành vi mua hàng.

Các chỉ số cần có:

- Total Revenue.
- Total Orders.
- Total Customers.
- Average Order Value.
- Return Rate.
- Rating Coverage.
- Repeat Order Rate.

## 8. Kết quả đã hoàn thành

Dự án hiện có các phần sau:

- Dữ liệu gốc trong `data/raw`.
- Pipeline Python trong `src/build_data_model.py`.
- Dữ liệu đã xử lý trong `data/processed`.
- Báo cáo kiểm tra chất lượng dữ liệu trong `reports`.
- Tài liệu quy trình làm sạch dữ liệu.
- Script tạo database và bảng trong SQL Server.
- Script nạp dữ liệu đã xử lý vào SQL Server.
- Tài liệu chuẩn bị Power BI dashboard và DAX measures.

## 9. Phần tiếp tục thực hiện

- Hoàn thiện file Power BI `.pbix`.
- Chụp ảnh minh chứng dashboard và relationship trong Power BI.
- Đưa hình ảnh kết quả vào báo cáo Word.
- Hoàn thiện slide bảo vệ.
- Kiểm tra lại toàn bộ repo trước khi nộp.
