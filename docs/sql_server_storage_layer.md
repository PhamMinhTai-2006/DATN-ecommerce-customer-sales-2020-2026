# SQL Server Storage Layer

## 1. Mục đích

Sau khi dữ liệu được làm sạch và mô hình hóa bằng Python, dự án sử dụng SQL Server để lưu trữ dữ liệu đã xử lý theo mô hình Star Schema.

Luồng triển khai:

```text
Raw CSV
  ↓
Python cleaning: src/build_data_model.py
  ↓
Processed CSV: data/processed
  ↓
SQL Server: DATN_Ecommerce
  ↓
Power BI dashboard
```

## 2. Công cụ sử dụng

| Công cụ | Vai trò |
|---|---|
| Python | Làm sạch, chuẩn hóa, kiểm tra dữ liệu, tạo bảng fact/dimension |
| SQL Server | Lưu trữ dữ liệu đã xử lý |
| SSMS | Tạo database, quản lý bảng, import CSV và chạy query kiểm tra |
| Power BI | Kết nối SQL Server và xây dựng dashboard |

## 3. Database

Database sử dụng trong dự án:

```text
DATN_Ecommerce
```

Script tạo database:

```text
sql/sqlserver/01_create_database.sql
```

## 4. Các bảng trong SQL Server

| Bảng | Loại | Nguồn CSV | Vai trò |
|---|---|---|---|
| `dbo.fact_orders` | Fact | `data/processed/fact_orders.csv` | Bảng giao dịch trung tâm |
| `dbo.dim_customers` | Dimension | `data/processed/dim_customers.csv` | Phân tích khách hàng |
| `dbo.dim_products` | Dimension | `data/processed/dim_products.csv` | Phân tích sản phẩm |
| `dbo.dim_date` | Dimension | `data/processed/dim_date.csv` | Phân tích thời gian |
| `dbo.dim_payment` | Dimension | `data/processed/dim_payment.csv` | Phân tích phương thức thanh toán |
| `dbo.dim_device` | Dimension | `data/processed/dim_device.csv` | Phân tích thiết bị mua hàng |

## 5. Quan hệ dữ liệu

```text
fact_orders.customer_id    -> dim_customers.customer_id
fact_orders.product_key    -> dim_products.product_key
fact_orders.order_date_key -> dim_date.date_key
fact_orders.payment_key    -> dim_payment.payment_key
fact_orders.device_key     -> dim_device.device_key
```

## 6. Các file SQL

| File | Nội dung |
|---|---|
| `01_create_database.sql` | Tạo database `DATN_Ecommerce` |
| `02_create_tables.sql` | Tạo bảng fact/dimension và khóa ngoại |
| `03_import_processed_csv_guide.md` | Hướng dẫn import CSV vào SQL Server bằng SSMS |
| `04_validation_queries.sql` | Query kiểm tra số dòng, khóa, công thức và quan hệ |
| `05_business_kpi_queries.sql` | Query KPI doanh thu, đơn hàng, hoàn trả, khách hàng, thiết bị, thanh toán |

## 7. Cách triển khai trên SSMS

1. Chạy lại pipeline Python để tạo dữ liệu mới nhất:

```bash
uv run --with pandas --with numpy python src/build_data_model.py
```

2. Mở SSMS và chạy:

```text
sql/sqlserver/01_create_database.sql
sql/sqlserver/02_create_tables.sql
```

3. Import CSV theo hướng dẫn:

```text
sql/sqlserver/03_import_processed_csv_guide.md
```

4. Kiểm tra dữ liệu:

```text
sql/sqlserver/04_validation_queries.sql
```

5. Chạy các truy vấn KPI:

```text
sql/sqlserver/05_business_kpi_queries.sql
```

## 8. Lý do không lưu file database SQL Server lên GitHub

SQL Server thường lưu database bằng các file hệ thống như `.mdf` và `.ldf`. Các file này phụ thuộc máy local/server, dung lượng lớn và không phù hợp để quản lý bằng Git.

Vì vậy, GitHub chỉ lưu:

- script tạo database;
- script tạo bảng;
- hướng dẫn import dữ liệu;
- query kiểm tra dữ liệu;
- query KPI phục vụ báo cáo.

Cách này giúp người khác có thể tái tạo database trên máy của họ bằng SSMS.

## 9. Câu mô tả dùng trong báo cáo

> Sau khi hoàn tất bước làm sạch và chuyển đổi dữ liệu bằng Python, nhóm sử dụng SQL Server để lưu trữ dữ liệu đã xử lý. Các bảng được thiết kế theo mô hình Star Schema, bao gồm bảng sự kiện `fact_orders` và các bảng chiều như `dim_customers`, `dim_products`, `dim_date`, `dim_payment`, `dim_device`. Công cụ SSMS được sử dụng để tạo cơ sở dữ liệu, quản lý bảng và kiểm tra dữ liệu bằng các câu lệnh SQL. Power BI kết nối đến SQL Server để xây dựng báo cáo trực quan.
