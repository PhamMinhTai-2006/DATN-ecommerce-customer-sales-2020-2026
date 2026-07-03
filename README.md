# DATN - Phân tích hành vi khách hàng và doanh số bán hàng TMĐT

## Tên đề tài

**Hành vi khách hàng và doanh số bán hàng trong thương mại điện tử**

Dự án được làm theo hướng Data Engineering + Business Intelligence. Phần hiện tại tập trung vào việc gom dữ liệu, kiểm tra lỗi, làm sạch bằng Python, đưa dữ liệu về mô hình Fact/Dimension và chuẩn bị dữ liệu để làm báo cáo Power BI.

## Mục tiêu

- Tổ chức dữ liệu thương mại điện tử từ các file CSV ban đầu.
- Làm sạch và chuyển đổi dữ liệu bằng Python để có thể chạy lại khi cần.
- Kiểm tra các lỗi thường gặp như thiếu dữ liệu, sai kiểu dữ liệu, trùng khóa và sai công thức tiền.
- Thiết kế bộ dữ liệu theo mô hình Fact/Dimension.
- Chuẩn bị dữ liệu cho Power BI để phân tích doanh thu, đơn hàng, sản phẩm và khách hàng.

## Cấu trúc thư mục

```text
DATN-ecommerce-customer-sales-2020-2026/
├── data/
│   ├── raw/                 # Dữ liệu gốc
│   └── processed/           # Dữ liệu sau xử lý
├── docs/                    # Tài liệu dự án
├── reports/                 # Báo cáo kiểm tra dữ liệu và KPI
├── src/                     # Code Python xử lý dữ liệu
├── sql/                     # Script SQL Server
├── powerbi/                 # Tài liệu và file Power BI
└── README.md
```

## Dữ liệu đầu vào

| File | Vai trò |
|---|---|
| `orders.csv` | Chi tiết đơn hàng |
| `customers.csv` | Thông tin khách hàng |
| `product_summary.csv` | Thông tin tổng hợp sản phẩm |
| `monthly_revenue.csv` | Doanh thu theo tháng, dùng để đối chiếu xu hướng |

## Pipeline xử lý dữ liệu

Chạy pipeline:

```bash
uv run --with pandas --with numpy python src/build_data_model.py
```

Pipeline hiện xử lý các việc sau:

1. Đọc dữ liệu trong thư mục `data/raw`.
2. Chuẩn hóa text, ngày tháng, kiểu số và kiểu boolean.
3. Kiểm tra công thức tiền:
   - `subtotal = unit_price * quantity`
   - `total = subtotal - discount + shipping + tax`
4. Giữ lại các dòng chưa có `customer_rating`, đồng thời tạo thêm cột:
   - `has_rating`
   - `rating_status`
5. Tạo các bảng dữ liệu đã xử lý:
   - `fact_orders.csv`
   - `dim_customers.csv`
   - `dim_products.csv`
   - `dim_date.csv`
   - `dim_payment.csv`
   - `dim_device.csv`
6. Xuất các file kiểm tra chất lượng dữ liệu trong thư mục `reports`.

## Mô hình dữ liệu

```text
FactOrders
 ├── DimCustomer
 ├── DimProduct
 ├── DimDate
 ├── DimPayment
 └── DimDevice
```

Bảng `fact_orders` lưu dữ liệu giao dịch. Các bảng `dim_*` lưu thông tin khách hàng, sản phẩm, ngày tháng, phương thức thanh toán và thiết bị mua hàng.

## Kết quả kiểm tra nhanh

- Tổng đơn hàng: **25,000**
- Tổng khách hàng: **8,000**
- Tổng doanh thu: **3,136,404.66 USD**
- Giá trị đơn hàng trung bình: **125.46 USD**
- Đơn hoàn trả: **2,020**
- Tỷ lệ hoàn trả: **8.08%**
- `customer_rating` bị thiếu: **15,749 dòng**, tương đương **63.00%**
- Khoảng thời gian đơn hàng trong dữ liệu: **2020-01-01 đến 2026-03-30**

## SQL Server

Dữ liệu đã xử lý có thể nạp vào SQL Server để lưu trữ và kiểm tra bằng truy vấn SQL.

Thông tin môi trường đang dùng:

```text
Server: MINH\MINHTAI_SQL_DEV
Database: DATN_Ecommerce
```

Các script nằm trong thư mục:

```text
sql/sqlserver/
```

## Power BI

Phần Power BI dùng bộ dữ liệu đã xử lý để dựng dashboard. Có thể kết nối trực tiếp SQL Server hoặc import các file CSV trong `data/processed`.

Tài liệu liên quan:

- `docs/powerbi_dashboard_plan.md`
- `powerbi/dax_measures.md`
- `powerbi/README.md`

Dashboard dự kiến gồm các trang chính:

- Tổng quan kinh doanh
- Phân tích khách hàng
- Phân tích sản phẩm
- Hành vi mua hàng và hoàn trả
