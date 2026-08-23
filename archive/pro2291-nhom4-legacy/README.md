# Phân tích hành vi khách hàng và hiệu quả kinh doanh trên nền tảng thương mại điện tử

> **PRO2291 – Nhóm 04 | FPT Polytechnic**

Repository lưu trữ mã nguồn, dữ liệu, dashboard Tableau và tài liệu của dự án phân tích dữ liệu thương mại điện tử. Phiên bản hiện tại được cập nhật trực tiếp trên nhánh `main`; trạng thái trước khi chuẩn hóa repository được lưu tại nhánh và tag `backup-before-professional-update`.

## Mục tiêu

Dự án phân tích hành vi khách hàng và hiệu quả kinh doanh của nền tảng thương mại điện tử NOVACART.INC, tập trung vào:

- Phân tích đặc điểm, mức chi tiêu và nguy cơ rời bỏ của khách hàng.
- Theo dõi doanh thu, đơn hàng, tỷ lệ hoàn trả và giá trị đơn hàng.
- Đánh giá hiệu quả theo sản phẩm, danh mục, thị trường và thời gian.
- Chuẩn hóa dữ liệu phục vụ trực quan hóa và báo cáo.

## Bộ dữ liệu

| Tệp | Nội dung |
|---|---|
| `dataset/raw/customers.csv` | Thông tin khách hàng, hành vi, chi tiêu và churn. |
| `dataset/raw/orders.csv` | Đơn hàng, doanh thu, giảm giá, giao hàng, hoàn trả và đánh giá. |
| `dataset/raw/monthly_revenue.csv` | Chỉ số doanh thu tổng hợp theo tháng. |
| `dataset/raw/product_summary.csv` | Thống kê theo sản phẩm và danh mục. |
| `dataset/transformed/*_clean2.csv` | Dữ liệu sau bước làm sạch/chuyển đổi lần 2. |

Theo báo cáo dự án, dữ liệu gồm 8.000 khách hàng, 25.000 đơn hàng, 140 sản phẩm và 75 bản ghi doanh thu theo tháng.

## Quy trình xử lý dữ liệu

```text
Raw CSV → CLEAN 1 (SQL Server) → CLEAN 2 (SQL Server) → Dữ liệu transformed → Tableau dashboard / báo cáo
```

- `scripts/SQL/CLEAN_1.sql`: tạo cấu trúc và làm sạch dữ liệu ban đầu.
- `scripts/SQL/CLEAN_2.sql`: chuẩn hóa dữ liệu từ lớp CLEAN 1 sang CLEAN 2.
- Các script sử dụng cú pháp SQL Server và schema `staging`.

## Cấu trúc thư mục

```text
├── dashboard/
│   └── PRO2291_DASHBOARD.twbx       # Tableau packaged workbook
├── dataset/
│   ├── raw/                         # Dữ liệu gốc
│   └── transformed/                 # Dữ liệu đã làm sạch/chuyển đổi
├── document/
│   └── *.docx                       # Báo cáo dự án
├── scripts/
│   └── SQL/                         # Script làm sạch dữ liệu SQL Server
├── CHANGELOG.md                     # Lịch sử cập nhật repository
└── README.md
```

## Hướng dẫn sử dụng

1. Chuẩn bị SQL Server và các database/schema phù hợp. Các script hiện tham chiếu đến `sample` và `staging`.
2. Chuẩn bị các bảng nguồn trong database `sample` theo cấu trúc dữ liệu của dự án.
3. Chạy lần lượt `scripts/SQL/CLEAN_1.sql` và `scripts/SQL/CLEAN_2.sql`.
4. Mở `dashboard/PRO2291_DASHBOARD.twbx` bằng Tableau Desktop để xem dashboard.
5. Nếu Tableau không tìm thấy nguồn dữ liệu, cập nhật lại đường dẫn/relink các tệp CSV trong phần Data Source.
6. Đối chiếu chi tiết nghiệp vụ, mô hình dữ liệu và các visual trong tài liệu tại `document/`.

> Lưu ý: repository chưa có script import CSV vào SQL Server. Kiểm tra tên database, schema và bảng nguồn trước khi chạy script trên môi trường của bạn.

## Công nghệ và công cụ

- SQL Server / T-SQL
- Tableau Desktop
- CSV
- Microsoft Word

## Nhóm thực hiện

- Nguyễn Đình Mai Vy – PS46145
- Lê Nhựt Thái – PS43237
- Phạm Nguyễn Bảo Thi – PS46202
- Nguyễn Thị Mỹ Huyền – PS46259
- Phạm Minh Tài – PS46591
- Hồ Gia Huy – PS46847

**Giảng viên hướng dẫn:** Thầy Nguyễn Phạm Khánh Ngọc  
**Chuyên ngành:** Xử Lý Dữ Liệu – FPT Polytechnic

## Trạng thái repository

Repository được chuẩn hóa để quản lý phiên bản và trình bày dự án rõ ràng hơn. Các thay đổi tài liệu/cấu trúc repository được ghi nhận tại [CHANGELOG.md](CHANGELOG.md); mã nguồn và dữ liệu cũ vẫn có thể truy xuất qua tag `backup-before-professional-update`.
