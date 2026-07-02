# Power BI

Thư mục này dùng để lưu file Power BI và tài liệu minh chứng dashboard.

## File chính

Khi hoàn thành dashboard, lưu file `.pbix` tại đây, ví dụ:

```text
powerbi/DATN_Ecommerce_Dashboard.pbix
```

## Nguồn dữ liệu

Khuyến nghị kết nối Power BI tới SQL Server:

```text
Server: MINH\MINHTAI_SQL_DEV
Database: DATN_Ecommerce
```

Nếu không kết nối được SQL Server trên máy khác, có thể import trực tiếp các file CSV đã xử lý từ:

```text
data/processed/
```

## Tài liệu hướng dẫn

Xem kế hoạch dashboard, relationship và DAX measures tại:

```text
docs/powerbi_dashboard_plan.md
```

## Ảnh minh chứng nên lưu

Sau khi làm dashboard, có thể tạo thư mục:

```text
powerbi/screenshots/
```

và lưu các ảnh:

1. `01_loaded_tables.png`
2. `02_model_relationships.png`
3. `03_overview_dashboard.png`
4. `04_customer_dashboard.png`
5. `05_product_dashboard.png`
6. `06_behavior_dashboard.png`
7. `07_dax_measures.png`
