# Đánh giá toàn diện dự án DATN

## 1. Kết luận nhanh

Dự án hiện đã đạt mức **khá hoàn chỉnh** cho hướng Data Engineering + Business Intelligence: có dữ liệu gốc, pipeline xử lý bằng Python, dữ liệu processed theo Star Schema, báo cáo kiểm tra chất lượng dữ liệu, SQL Server scripts, tài liệu Power BI, file PBIX, báo cáo Word và slide thuyết trình.

Mức độ sẵn sàng hiện tại:

| Hạng mục | Đánh giá |
|---|---:|
| Dữ liệu và pipeline xử lý | 8.5/10 |
| Kiểm tra chất lượng dữ liệu | 8.5/10 |
| SQL Server storage layer | 8/10 |
| Power BI dashboard | 7.5/10 |
| Báo cáo Word | 8/10 |
| Slide thuyết trình | 7.5/10 |
| Mức sẵn sàng để bảo vệ | 7.5-8/10 |

Nếu chèn đủ ảnh minh chứng vào báo cáo/slide, rà lại giao diện dashboard và điền đầy đủ MSSV, dự án có thể đạt mức **8.5/10**.

## 2. Điểm mạnh của dự án

### 2.1. Có quy trình xử lý dữ liệu rõ ràng

Dự án không chỉ làm dashboard trực tiếp từ file CSV mà đã có pipeline xử lý bằng Python:

```bash
uv run --with pandas --with numpy python src/build_data_model.py
```

Pipeline đã chạy lại thành công và tạo dữ liệu processed/report với kết quả:

| Bảng | Số dòng |
|---|---:|
| fact_orders | 25,000 |
| dim_customers | 8,000 |
| dim_products | 140 |
| dim_date | 5,367 |
| dim_payment | 7 |
| dim_device | 3 |

### 2.2. Mô hình dữ liệu phù hợp cho Power BI

Dữ liệu đã được tổ chức theo mô hình Star Schema:

- `fact_orders` là bảng giao dịch trung tâm.
- `dim_customers` dùng phân tích khách hàng.
- `dim_products` dùng phân tích sản phẩm/danh mục.
- `dim_date` dùng phân tích thời gian.
- `dim_payment` dùng phân tích phương thức thanh toán.
- `dim_device` dùng phân tích thiết bị mua hàng.

Mô hình này phù hợp với báo cáo BI vì dễ tạo relationship, slicer và DAX measure.

### 2.3. Số liệu chính đã được kiểm tra

Các KPI nền đã được đối chiếu:

| KPI | Giá trị |
|---|---:|
| Tổng đơn hàng | 25,000 |
| Tổng khách hàng trong dimension | 8,000 |
| Tổng doanh thu | 3,136,404.66 USD |
| AOV | 125.46 USD |
| Returned Orders | 2,020 |
| Return Rate | 8.08% |
| Missing customer_rating | 15,749 dòng / 63.00% |
| Order date range | 2020-01-01 đến 2026-03-30 |

Các kiểm tra rule đều đạt:

- `order_id` unique.
- `customer_id` unique trong bảng khách hàng.
- Công thức subtotal đúng.
- Công thức total amount đúng.
- Đơn hàng liên kết được với khách hàng.
- Đơn hàng liên kết được với sản phẩm.
- Missing rating được xem là tình huống nghiệp vụ hợp lý, không phải lỗi cần xóa.

### 2.4. Cách xử lý `customer_rating` hợp lý

Trường `customer_rating` thiếu 63%. Nhóm xử lý đúng hướng:

- Không xóa các dòng thiếu rating.
- Giữ dữ liệu đơn hàng để không làm sai doanh thu/số đơn.
- Tạo `has_rating` để đánh dấu có/không có đánh giá.
- Tạo `rating_status` để phân tích Rated/Not rated.
- Khi tính điểm rating trung bình, chỉ tính trên nhóm có đánh giá.

Đây là điểm nên nhấn mạnh khi bảo vệ.

### 2.5. Báo cáo và slide đã có nội dung nền tốt

Dự án đã có:

- Báo cáo Word hoàn chỉnh dạng nháp.
- Slide thuyết trình chi tiết.
- Tài liệu tóm tắt gửi thành viên nhóm.
- Tài liệu giải thích từng file data.
- Tài liệu giải thích thu thập, làm sạch và mô hình data.
- Tài liệu Power BI dashboard plan.

## 3. Các điểm đã cập nhật trong lần rà soát này

### 3.1. Sửa tên và vai trò thành viên

Đã cập nhật tên đúng:

```text
Nguyễn Thành Thái -> Lê Nhựt Thái
```

Vai trò đề xuất cho Lê Nhựt Thái:

> Hỗ trợ kiểm tra dữ liệu sau xử lý, đối chiếu các KPI chính giữa SQL Server, Power BI và báo cáo; rà soát nội dung báo cáo, hỗ trợ chuẩn bị slide và kiểm tra tính thống nhất của số liệu trước khi trình bày.

Vai trò Hồ Gia Huy được bổ sung theo hướng hỗ trợ minh chứng/định dạng:

> Hỗ trợ tổng hợp hình ảnh minh chứng, kiểm tra định dạng báo cáo và chuẩn bị nội dung trình bày.

### 3.2. Sửa đánh số phụ lục báo cáo

Phần phụ lục trong báo cáo Word đã được chỉnh từ `20.x` thành `21.x` để khớp với chương:

- `21.1 Dữ liệu lấy từ đâu?`
- `21.2 Vì sao dùng Star Schema?`
- `21.3 Vì sao dim_date có từ năm 2011?`
- `21.4 Vì sao không xóa customer_rating?`
- `21.5 Công thức Total Revenue là gì?`
- `21.6 Vì sao năm 2026 không nên kết luận mạnh?`
- `21.7 Dashboard phục vụ mục đích gì?`

### 3.3. Sửa warning trong pipeline Python

Pipeline trước đó chạy được nhưng có cảnh báo `Pandas4Warning` ở bước chọn cột text. Đã chỉnh `standardize_text()` để chọn cột text bằng `is_object_dtype` / `is_string_dtype`, giúp code sạch hơn khi chạy với pandas mới.

## 4. Điểm cần làm tiếp trước khi nộp/bảo vệ

### 4.1. Bắt buộc: chèn ảnh minh chứng

Báo cáo và slide vẫn cần ảnh thực tế từ Power BI/SQL Server. Nên có ít nhất:

1. SQL Server hoặc Power BI đã load đủ bảng.
2. Model View Star Schema.
3. Dashboard Business Overview.
4. Dashboard Customer Analysis.
5. Dashboard Product Performance.
6. Dashboard Return Analysis.
7. Dashboard Behavior & Payment.
8. Ảnh DAX measures hoặc KPI validation.

### 4.2. Bắt buộc: điền MSSV

Bảng thành viên trong báo cáo vẫn cần MSSV thật. Nếu chưa có, để trống được ở bản nháp nhưng không nên để trống ở bản nộp cuối.

### 4.3. Nên kiểm tra lại file PBIX

Cần mở file Power BI và xác nhận:

- Các relationship đang Active.
- Cardinality là Many-to-one từ fact sang dimension.
- `Total Revenue = SUM(fact_orders[total_amount_usd])`.
- `Return Rate` hiển thị khoảng 8.08% khi không lọc.
- `Total Orders` hiển thị 25K.
- Dashboard không bị chồng chữ, rối màu hoặc chart trùng ý nghĩa.

### 4.4. Nên thống nhất số trang slide

Hiện có slide chi tiết và slide gọn. Khuyến nghị:

- Dùng bản chi tiết nếu thuyết trình DATN cần đầy đủ.
- Rút về khoảng 20-22 slide nếu thời gian trình bày ngắn.
- Không nên trình bày quá nhiều chữ trên mỗi slide; phần giải thích dài nên để người thuyết trình nói.

## 5. Rủi ro khi bảo vệ và cách trả lời

### 5.1. Nếu hỏi dữ liệu lấy từ công ty nào

Trả lời:

> Bộ dữ liệu trong dự án là dữ liệu thương mại điện tử dùng cho mục đích học tập và mô phỏng nghiệp vụ bán hàng online. Dữ liệu không đại diện trực tiếp cho một công ty cụ thể, mà được xây dựng theo cấu trúc gần với dữ liệu vận hành của hệ thống ecommerce.

### 5.2. Nếu hỏi vì sao không xóa customer_rating thiếu

Trả lời:

> Vì khách hàng mua hàng nhưng không để lại đánh giá là tình huống bình thường trong thương mại điện tử. Nếu xóa các dòng thiếu rating thì mất 63% dữ liệu đơn hàng, làm sai doanh thu và số đơn. Nhóm giữ nguyên dữ liệu, tạo thêm `has_rating` và `rating_status` để phân tích riêng nhóm có đánh giá và chưa đánh giá.

### 5.3. Nếu hỏi vì sao dim_date có từ 2011

Trả lời:

> `dim_date` là bảng thời gian dùng chung, bao phủ cả ngày đặt hàng, ngày giao hàng và ngày đăng ký khách hàng. Vì registration_date có từ năm 2011 nên dim_date bắt đầu từ 2011. Khi phân tích doanh thu, nhóm tập trung vào giai đoạn có đơn hàng từ 2020 đến 2026.

### 5.4. Nếu hỏi vì sao năm 2026 giảm

Trả lời:

> Dữ liệu năm 2026 chỉ có đến 2026-03-30, chưa đủ cả năm, nên nhóm không kết luận doanh thu cả năm 2026 tăng hoặc giảm. Đây chỉ là dữ liệu trong phạm vi hiện có.

## 6. Đánh giá cuối

Dự án đã có nền tốt và đủ các thành phần chính của một bài DATN về BI:

- Có xử lý dữ liệu.
- Có kiểm tra chất lượng dữ liệu.
- Có mô hình Star Schema.
- Có SQL Server.
- Có Power BI dashboard.
- Có báo cáo và slide.
- Có phân công nhóm.
- Có câu trả lời bảo vệ cho các điểm dễ bị hỏi.

Việc quan trọng nhất còn lại là **hoàn thiện phần minh chứng bằng hình ảnh và rà giao diện Power BI**. Nếu làm tốt hai phần này, dự án có thể trình bày tự tin hơn và tránh bị hỏi ngược về việc báo cáo có khớp với sản phẩm thực tế hay không.
