# Hướng dẫn import dữ liệu processed vào SQL Server bằng SSMS

## 1. Mục đích

Tài liệu này hướng dẫn nạp các file CSV đã xử lý trong `data/processed` vào SQL Server bằng SSMS.

Luồng dữ liệu:

```text
Python cleaning pipeline
  ↓
data/processed/*.csv
  ↓
SQL Server DATN_Ecommerce
  ↓
Power BI
```

## 2. Chuẩn bị

Trước khi import, chạy lại pipeline Python để chắc chắn file CSV mới nhất:

```bash
uv run --with pandas --with numpy python src/build_data_model.py
```

Sau đó mở SSMS và chạy lần lượt:

```text
sql/sqlserver/01_create_database.sql
sql/sqlserver/02_create_tables.sql
```

Database được tạo:

```text
DATN_Ecommerce
```

## 3. Thứ tự import file CSV

Do bảng fact có khóa ngoại đến bảng dimension, cần import dimension trước, fact sau.

| Thứ tự | CSV nguồn | Bảng SQL Server |
|---:|---|---|
| 1 | `data/processed/dim_customers.csv` | `dbo.dim_customers` |
| 2 | `data/processed/dim_products.csv` | `dbo.dim_products` |
| 3 | `data/processed/dim_date.csv` | `dbo.dim_date` |
| 4 | `data/processed/dim_payment.csv` | `dbo.dim_payment` |
| 5 | `data/processed/dim_device.csv` | `dbo.dim_device` |
| 6 | `data/processed/fact_orders.csv` | `dbo.fact_orders` |

## 4. Cách import bằng SSMS Import Flat File

Làm từng file theo thứ tự ở trên:

1. Mở SSMS.
2. Kết nối SQL Server local.
3. Chuột phải vào database `DATN_Ecommerce`.
4. Chọn **Tasks → Import Flat File**.
5. Chọn file CSV tương ứng trong `data/processed`.
6. Đặt tên bảng đúng với bảng đã tạo, ví dụ `dim_customers`.
7. Kiểm tra preview dữ liệu.
8. Hoàn tất import.

Nếu SSMS tạo bảng mới thay vì nạp vào bảng có sẵn, có thể dùng cách:

- Import vào bảng tạm như `stg_dim_customers`.
- Sau đó dùng `INSERT INTO dbo.dim_customers SELECT ... FROM dbo.stg_dim_customers`.

Với DATN, cách đơn giản nhất là để SSMS import trực tiếp nếu mapping cột đúng.

## 5. Lưu ý khi import

- CSV có dòng header, cần để SSMS nhận dòng đầu là tên cột.
- Các cột ngày như `order_date`, `delivery_date`, `registration_date`, `date` nên map sang kiểu `date`.
- Các cột 0/1 như `returned`, `has_rating`, `is_delivered`, `newsletter_subscribed`, `churned` map sang kiểu `bit`.
- Các cột tiền như `total_amount_usd`, `subtotal_usd`, `unit_price_usd` map sang `decimal` hoặc `float`.
- Nếu lỗi encoding, thử mở file bằng UTF-8 hoặc import qua wizard của SSMS.
- Nếu lỗi khóa ngoại ở `fact_orders`, kiểm tra đã import đủ các bảng dimension chưa.

## 6. Kiểm tra sau import

Sau khi import xong, chạy:

```text
sql/sqlserver/04_validation_queries.sql
```

Số dòng kỳ vọng:

| Bảng | Số dòng |
|---|---:|
| `dbo.fact_orders` | 25,000 |
| `dbo.dim_customers` | 8,000 |
| `dbo.dim_products` | 140 |
| `dbo.dim_date` | 5,367 |
| `dbo.dim_payment` | 7 |
| `dbo.dim_device` | 3 |

Sau đó chạy tiếp:

```text
sql/sqlserver/05_business_kpi_queries.sql
```

để lấy KPI phục vụ báo cáo và Power BI.
