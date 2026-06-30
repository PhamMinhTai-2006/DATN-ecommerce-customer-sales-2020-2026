# DATN - Phân tích hành vi khách hàng và doanh số bán hàng TMĐT 2020-2026

## Tên đề tài

**Hành vi khách hàng và doanh số bán hàng trong thương mại điện tử giai đoạn 2020-2026**

Định hướng triển khai: **Data Engineering + Business Intelligence**. Dự án tập trung vào thu thập dữ liệu, kiểm tra chất lượng, làm sạch bằng Python, thiết kế lại mô hình dữ liệu dạng Star Schema và chuẩn bị dữ liệu phục vụ báo cáo Power BI.

## Mục tiêu

- Thu thập và tổ chức dữ liệu thương mại điện tử từ nhiều file CSV.
- Làm sạch và chuyển đổi dữ liệu hoàn toàn bằng Python.
- Kiểm tra chất lượng dữ liệu và các quy tắc nghiệp vụ.
- Thiết kế lại hệ thống dữ liệu theo mô hình Fact/Dimension.
- Chuẩn bị dữ liệu cho Power BI để phân tích doanh thu, đơn hàng, sản phẩm và hành vi khách hàng.

## Cấu trúc thư mục

```text
DATN-ecommerce-customer-sales-2020-2026/
├── data/
│   ├── raw/                 # Dữ liệu gốc
│   └── processed/           # Dữ liệu sau làm sạch và mô hình hóa
├── docs/                    # Tài liệu dự án
├── reports/                 # Báo cáo chất lượng dữ liệu/KPI
├── src/                     # Source code Python pipeline
├── powerbi/                 # File Power BI sẽ đặt tại đây
└── README.md
```

## Dữ liệu đầu vào

| File | Vai trò |
|---|---|
| `orders.csv` | Dữ liệu chi tiết đơn hàng |
| `customers.csv` | Dữ liệu khách hàng |
| `product_summary.csv` | Dữ liệu tổng hợp sản phẩm |
| `monthly_revenue.csv` | Dữ liệu tổng hợp doanh thu theo tháng |

## Pipeline xử lý dữ liệu

Chạy pipeline:

```bash
uv run --with pandas --with numpy python src/build_data_model.py
```

Pipeline thực hiện:

1. Đọc dữ liệu từ `data/raw`.
2. Chuẩn hóa text, ngày tháng, kiểu số, kiểu boolean.
3. Kiểm tra công thức tiền:
   - `subtotal = unit_price * quantity`
   - `total = subtotal - discount + shipping + tax`
4. Xử lý missing value ở `customer_rating` bằng cách tạo cột:
   - `has_rating`
   - `rating_status`
5. Tạo các bảng mô hình dữ liệu:
   - `fact_orders.csv`
   - `dim_customers.csv`
   - `dim_products.csv`
   - `dim_date.csv`
   - `dim_payment.csv`
   - `dim_device.csv`
6. Xuất báo cáo chất lượng dữ liệu trong thư mục `reports`.

## Mô hình dữ liệu

```text
FactOrders
 ├── DimCustomer
 ├── DimProduct
 ├── DimDate
 ├── DimPayment
 └── DimDevice
```

## Kết quả kiểm tra nhanh

- Tổng đơn hàng: **25,000**
- Tổng khách hàng: **8,000**
- Tổng doanh thu: **3,136,404.66 USD**
- Giá trị đơn hàng trung bình: **125.46 USD**
- Đơn hoàn trả: **2,020**
- Tỷ lệ hoàn trả: **8.08%**
- `customer_rating` bị thiếu: **15,749 dòng**, tương đương **63.00%**
- Khoảng thời gian đơn hàng: **2020-01-01 đến 2026-03-30**

## Ghi chú cho giai đoạn 1

Giai đoạn 1 tập trung vào phần nền tảng dữ liệu:

- Giới thiệu đề tài và mục tiêu.
- Mô tả dữ liệu đầu vào.
- Thu thập và tổ chức dữ liệu.
- Làm sạch/chuyển đổi dữ liệu bằng Python.
- Kiểm tra chất lượng dữ liệu.
- Thiết kế mô hình dữ liệu dạng Star Schema.
- Chuẩn bị dữ liệu cho Power BI.

Dashboard Power BI ở giai đoạn 1 chỉ cần ở mức demo sơ bộ để chứng minh mô hình dữ liệu đã dùng được.
