# Quy trình làm sạch và chuyển đổi dữ liệu

## 1. Mục đích

Tài liệu này mô tả quy trình làm sạch, kiểm tra chất lượng và chuyển đổi dữ liệu cho đề tài:

> Hành vi khách hàng và doanh số bán hàng trong thương mại điện tử giai đoạn 2020-2026

Quy trình được thực hiện bằng Python trong file:

```text
src/build_data_model.py
```

Dữ liệu đầu vào được giữ nguyên tại `data/raw`, dữ liệu sau xử lý được xuất ra `data/processed`, còn các báo cáo kiểm tra chất lượng được lưu trong `reports`.

## 2. Dữ liệu đầu vào

| File | Số dòng | Số cột | Vai trò |
|---|---:|---:|---|
| `data/raw/orders.csv` | 25,000 | 28 | Dữ liệu chi tiết đơn hàng, doanh thu, trạng thái giao hàng và hành vi mua |
| `data/raw/customers.csv` | 8,000 | 20 | Thông tin khách hàng, hành vi mua, phân khúc và trạng thái churn |
| `data/raw/product_summary.csv` | 140 | 9 | Thông tin tổng hợp theo sản phẩm và danh mục |
| `data/raw/monthly_revenue.csv` | 75 | 10 | Dữ liệu tổng hợp doanh thu theo tháng, dùng để đối chiếu xu hướng |

## 3. Nguyên tắc xử lý

- Không chỉnh sửa trực tiếp dữ liệu gốc trong `data/raw`.
- Tất cả bước xử lý được viết trong Python để có thể chạy lại.
- Các cột tiền quan trọng không bị ghi đè; thay vào đó tạo thêm cột kiểm tra/audit.
- Giá trị thiếu được ghi nhận và giải thích theo nghiệp vụ, không xóa tùy tiện.
- Dữ liệu đầu ra được tổ chức theo mô hình Star Schema để phục vụ Power BI và SQL Server.

## 4. Các bước xử lý chính

### 4.1 Đọc dữ liệu gốc

Hàm `read_raw()` đọc 4 file CSV từ thư mục `data/raw`:

```text
orders.csv
customers.csv
product_summary.csv
monthly_revenue.csv
```

### 4.2 Chuẩn hóa dữ liệu text

Hàm `standardize_text()` xử lý các cột dạng chữ:

- Xóa khoảng trắng thừa ở đầu/cuối chuỗi.
- Chuyển chuỗi rỗng thành giá trị thiếu.
- Chuẩn hóa các giá trị như `nan`, `None` thành missing value.

### 4.3 Làm sạch bảng đơn hàng

Hàm `clean_orders()` thực hiện:

- Chuyển `order_date`, `delivery_date` sang kiểu ngày tháng.
- Chuyển các cột số lượng, trạng thái, thời lượng phiên, số trang đã xem sang kiểu số.
- Kiểm tra công thức tiền:
  - `calculated_subtotal_usd = unit_price_usd * quantity`
  - `calculated_total_amount_usd = subtotal_usd - discount_amount_usd + shipping_fee_usd + tax_amount_usd`
- Tạo cột kiểm tra:
  - `subtotal_check`
  - `total_amount_check`
- Xử lý nghiệp vụ cho `customer_rating`:
  - `has_rating = 1` nếu có đánh giá
  - `has_rating = 0` nếu chưa có đánh giá
  - `rating_status = Rated / Not rated`
- Tạo các cột hỗ trợ phân tích:
  - `order_year_month`
  - `order_date_key`
  - `is_delivered`
  - `is_cancelled`
  - `is_processing`
  - `is_returned_order`

### 4.4 Làm sạch bảng khách hàng

Hàm `clean_customers()` thực hiện:

- Chuyển `registration_date` sang kiểu ngày tháng.
- Tạo `registration_date_key` để liên kết với bảng thời gian.
- Chuyển các cột số như tuổi, tổng đơn hàng, tổng chi tiêu, số lần hoàn trả sang kiểu số.
- Tạo nhóm tuổi `age_group`:
  - `18-24`
  - `25-34`
  - `35-44`
  - `45-54`
  - `55-64`
  - `65+`
- Tạo phân khúc chi tiêu `spend_segment`:
  - `Low`
  - `Medium`
  - `High`
  - `VIP`
- Tạo `customer_status`:
  - `Active`
  - `Churned`

### 4.5 Làm sạch bảng sản phẩm

Hàm `clean_products()` thực hiện:

- Chuẩn hóa text sản phẩm và danh mục.
- Chuyển các cột tổng đơn, doanh thu, giá trung bình, rating, tỷ lệ hoàn trả sang kiểu số.
- Tạo khóa thay thế `product_key` để dùng trong mô hình Fact/Dimension.

## 5. Thiết kế mô hình Star Schema

Sau khi làm sạch, pipeline tạo mô hình dữ liệu dạng Star Schema:

```text
FactOrders
 ├── DimCustomer
 ├── DimProduct
 ├── DimDate
 ├── DimPayment
 └── DimDevice
```

### 5.1 Bảng fact

| File | Vai trò |
|---|---|
| `data/processed/fact_orders.csv` | Bảng giao dịch trung tâm, chứa số lượng, doanh thu, giảm giá, thuế, phí vận chuyển, trạng thái đơn hàng và các chỉ số hành vi |

### 5.2 Bảng dimension

| File | Vai trò |
|---|---|
| `data/processed/dim_customers.csv` | Phân tích theo quốc gia, tuổi, giới tính, hạng thành viên, kênh thu hút, churn và phân khúc chi tiêu |
| `data/processed/dim_products.csv` | Phân tích theo sản phẩm, danh mục, giá trung bình, rating và tỷ lệ hoàn trả |
| `data/processed/dim_date.csv` | Phân tích theo ngày, tháng, quý, năm |
| `data/processed/dim_payment.csv` | Phân tích theo phương thức thanh toán |
| `data/processed/dim_device.csv` | Phân tích theo thiết bị mua hàng |

## 6. Dữ liệu đầu ra

| File | Số dòng | Số cột |
|---|---:|---:|
| `fact_orders.csv` | 25,000 | 32 |
| `dim_customers.csv` | 8,000 | 16 |
| `dim_products.csv` | 140 | 8 |
| `dim_date.csv` | 5,367 | 9 |
| `dim_payment.csv` | 7 | 2 |
| `dim_device.csv` | 3 | 2 |
| `cleaned_orders_audit.csv` | 25,000 | 40 |
| `cleaned_customers_audit.csv` | 8,000 | 24 |
| `cleaned_products_audit.csv` | 140 | 10 |

Các file `cleaned_*_audit.csv` được giữ lại để đối chiếu quá trình xử lý, bao gồm cả cột gốc và cột kiểm tra được tạo thêm.

## 7. Báo cáo kiểm tra chất lượng dữ liệu

Pipeline xuất các báo cáo trong thư mục `reports`:

| File | Nội dung |
|---|---|
| `data_quality_summary.csv` | Tổng hợp số dòng, số cột, số dòng trùng lặp và tổng giá trị thiếu |
| `missing_values_report.csv` | Liệt kê cột có giá trị thiếu và tỷ lệ thiếu |
| `business_rule_checks.csv` | Kiểm tra khóa, công thức doanh thu và quan hệ giữa các bảng |
| `kpi_snapshot.csv` | Snapshot KPI tổng quan phục vụ báo cáo/demo |

## 8. Kết quả kiểm tra nổi bật

| Chỉ số | Giá trị |
|---|---:|
| Tổng đơn hàng | 25,000 |
| Tổng khách hàng | 8,000 |
| Tổng doanh thu | 3,136,404.66 USD |
| Giá trị đơn hàng trung bình | 125.46 USD |
| Đơn hoàn trả | 2,020 |
| Tỷ lệ hoàn trả | 8.08% |
| `customer_rating` bị thiếu | 15,749 dòng / 63.00% |
| Khoảng thời gian đơn hàng | 2020-01-01 đến 2026-03-30 |

## 9. Giải thích nghiệp vụ cho giá trị thiếu

Cột `customer_rating` có tỷ lệ thiếu cao, nhưng không được xem là lỗi bắt buộc phải xóa vì trong thương mại điện tử không phải khách hàng nào cũng đánh giá sau khi mua hàng.

Cách xử lý:

- Giữ nguyên giá trị thiếu ở `customer_rating` để phản ánh đúng thực tế.
- Tạo thêm `has_rating` để phân biệt đơn hàng có/không có đánh giá.
- Tạo thêm `rating_status` để dễ lọc và trực quan hóa trong Power BI.

## 10. Cách chạy lại pipeline

Từ thư mục gốc dự án, chạy:

```bash
uv run --with pandas --with numpy python src/build_data_model.py
```

Kết quả mong đợi:

```text
Pipeline completed
Processed tables: .../data/processed
Reports: .../reports
fact_orders rows: 25,000
dim_customers rows: 8,000
dim_products rows: 140
dim_date rows: 5,367
```

## 11. Vai trò trong luồng DATN

Tài liệu này chứng minh phần cốt lõi của dự án:

```text
Raw CSV
  ↓
Python cleaning and transformation
  ↓
Processed Star Schema CSV
  ↓
SQL Server / Power BI
```

Ở bước tiếp theo, các bảng đã xử lý trong `data/processed` sẽ được nạp vào SQL Server bằng SSMS để lưu trữ và phục vụ truy vấn/Power BI.
