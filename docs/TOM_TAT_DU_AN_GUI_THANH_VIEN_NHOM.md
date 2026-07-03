# TÓM TẮT DỰ ÁN DATN GỬI THÀNH VIÊN NHÓM

## 1. Thông tin chung

**Tên đề tài:** Phân tích hành vi khách hàng và hiệu quả kinh doanh trên nền tảng thương mại điện tử  
**Môn:** DATN  
**Lớp:** DP20302  
**Giảng viên:** Nguyễn Phạm Khánh Ngọc  

## 2. Mục tiêu dự án

Dự án dùng dữ liệu thương mại điện tử để phân tích:

- Doanh thu và đơn hàng.
- Khách hàng và phân khúc khách hàng.
- Sản phẩm và tỷ lệ hoàn trả.
- Hành vi mua hàng.
- Phương thức thanh toán và thiết bị mua hàng.

Luồng thực hiện chính:

```text
Dữ liệu CSV gốc
→ Làm sạch và xử lý bằng Python
→ Tạo mô hình Star Schema
→ Lưu trữ vào SQL Server
→ Kết nối Power BI
→ Xây dựng dashboard và báo cáo
```

## 3. Dữ liệu của dự án

Dữ liệu gốc gồm 4 file chính:

| File | Nội dung | Số dòng |
|---|---|---:|
| `orders.csv` | Dữ liệu đơn hàng, doanh thu, trạng thái, hành vi mua | 25,000 |
| `customers.csv` | Thông tin khách hàng | 8,000 |
| `product_summary.csv` | Thông tin sản phẩm và danh mục | 140 |
| `monthly_revenue.csv` | Doanh thu theo tháng | 75 |

Sau khi xử lý, dữ liệu được chia thành các bảng:

| Bảng | Vai trò |
|---|---|
| `fact_orders` | Bảng giao dịch trung tâm |
| `dim_customers` | Bảng khách hàng |
| `dim_products` | Bảng sản phẩm |
| `dim_date` | Bảng thời gian |
| `dim_payment` | Bảng phương thức thanh toán |
| `dim_device` | Bảng thiết bị mua hàng |

## 4. Mô hình dữ liệu

Dự án dùng mô hình **Star Schema**.

```text
fact_orders
 ├── dim_customers
 ├── dim_products
 ├── dim_date
 ├── dim_payment
 └── dim_device
```

Quan hệ chính:

| Fact table | Dimension table |
|---|---|
| `fact_orders[customer_id]` | `dim_customers[customer_id]` |
| `fact_orders[product_key]` | `dim_products[product_key]` |
| `fact_orders[order_date_key]` | `dim_date[date_key]` |
| `fact_orders[payment_key]` | `dim_payment[payment_key]` |
| `fact_orders[device_key]` | `dim_device[device_key]` |

## 5. Công cụ sử dụng

| Công cụ | Vai trò |
|---|---|
| Python | Làm sạch, xử lý, chuyển đổi dữ liệu |
| Pandas/NumPy | Xử lý dữ liệu bảng |
| SQL Server/SSMS | Lưu trữ dữ liệu đã xử lý |
| Power BI | Trực quan hóa dữ liệu và dashboard |
| Word/Markdown | Viết báo cáo |
| PowerPoint | Làm slide thuyết trình |

## 6. Các chỉ số chính đã kiểm tra

| Chỉ số | Giá trị |
|---|---:|
| Tổng đơn hàng | 25,000 |
| Tổng khách hàng | 8,000 |
| Tổng doanh thu | 3,136,404.66 USD |
| Giá trị đơn hàng trung bình | 125.46 USD |
| Đơn hoàn trả | 2,020 |
| Tỷ lệ hoàn trả | 8.08% |
| Đơn có đánh giá | 9,251 |
| Đơn chưa có đánh giá | 15,749 |
| Tỷ lệ thiếu đánh giá | 63.00% |
| Khoảng thời gian đơn hàng | 2020-01-01 đến 2026-03-30 |

## 7. Lưu ý quan trọng khi báo cáo

### 7.1 Dữ liệu là dữ liệu mô phỏng/học tập

Khi bị hỏi dữ liệu lấy từ công ty nào, trả lời:

> Bộ dữ liệu trong dự án là dữ liệu thương mại điện tử dùng cho mục đích học tập và mô phỏng nghiệp vụ bán hàng online. Dữ liệu không đại diện trực tiếp cho một công ty cụ thể.

Không nói dữ liệu là của Shopee, Lazada, Tiki, Amazon hoặc doanh nghiệp thật nếu không có bằng chứng.

### 7.2 Vì sao `customer_rating` thiếu nhiều?

`customer_rating` thiếu 15,749 dòng, tương đương 63%.

Giải thích:

> Trong thương mại điện tử, khách hàng mua hàng nhưng không để lại đánh giá là tình huống bình thường. Nhóm không xóa các dòng này vì sẽ làm mất dữ liệu đơn hàng và doanh thu. Nhóm tạo thêm `has_rating` và `rating_status` để phân tích riêng nhóm có đánh giá và chưa đánh giá.

### 7.3 Vì sao `dim_date` có từ năm 2011?

Giải thích:

> Bảng `dim_date` được tạo để bao phủ cả ngày đặt hàng, ngày giao hàng và ngày đăng ký khách hàng. Vì ngày đăng ký khách hàng có từ năm 2011 nên `dim_date` bắt đầu từ 2011. Tuy nhiên khi phân tích doanh thu, nhóm tập trung vào ngày đặt hàng từ 2020 đến 2026.

### 7.4 Công thức doanh thu đúng

Dùng:

```DAX
Total Revenue = SUM(fact_orders[total_amount_usd])
```

Không dùng `discount_amount_usd` vì đó là tiền giảm giá, không phải doanh thu.

## 8. Các trang Power BI

File PBIX hiện làm theo 5 trang chính:

| Page | Người phụ trách | Tên trang | Nội dung |
|---:|---|---|---|
| 1 | Phạm Minh Tài | Business Overview / Tổng quan kinh doanh | KPI tổng quan, doanh thu, đơn hàng, quốc gia, danh mục, trạng thái đơn |
| 2 | Nguyễn Đình Mai Vy | Customer Analysis / Phân tích khách hàng | Phân tích khách hàng theo quốc gia, nhóm tuổi, hạng thành viên, trạng thái |
| 3 | Nguyễn Thị Mỹ Huyền | Product Performance | Doanh thu theo danh mục/sản phẩm, top sản phẩm, rating, giá |
| 4 | Nguyễn Thị Mỹ Huyền | Return Analysis | Tỷ lệ hoàn trả theo danh mục/sản phẩm, bảng chi tiết sản phẩm |
| 5 | Nguyễn Bảo Thi | Behavior & Payment Analysis | Thiết bị, phương thức thanh toán, hành vi trước khi mua, rating status |

## 9. Phân công hiện tại

| Thành viên | Công việc |
|---|---|
| Phạm Minh Tài | Làm phần nền/base dự án, dashboard tổng quan, tổng hợp báo cáo và slide |
| Nguyễn Đình Mai Vy | Page 2 Customer Analysis, viết phần visualization/viz và mô tả trực quan |
| Nguyễn Thị Mỹ Huyền | Lưu trữ dữ liệu vào SQL Server, làm Product & Return Analysis thành 2 trang |
| Nguyễn Bảo Thi | Làm Page 5 Behavior & Payment Analysis |
| Lê Nhựt Thái | Hỗ trợ kiểm tra dữ liệu, đối chiếu KPI, rà soát báo cáo và chuẩn bị slide |
| Hồ Gia Huy | Hỗ trợ tổng hợp hình ảnh minh chứng, kiểm tra định dạng báo cáo và chuẩn bị nội dung trình bày |

## 10. Nội dung từng page để thành viên nắm

### Page 1 - Business Overview

Mục tiêu: Cho người xem nắm nhanh tình hình kinh doanh tổng thể.

Nên nói:

> Trang tổng quan kinh doanh hiển thị các KPI chính như tổng doanh thu, tổng đơn hàng, tổng khách hàng, giá trị đơn hàng trung bình và tỷ lệ hoàn trả. Các biểu đồ bên dưới giúp xem xu hướng doanh thu, doanh thu theo danh mục, thị trường đóng góp doanh thu, phương thức thanh toán, thiết bị và trạng thái đơn hàng.

Các điểm chính:

- Total Revenue: khoảng 3.14M USD.
- Total Orders: 25K.
- AOV: 125.46 USD.
- Return Rate: 8.08%.
- Electronics là danh mục doanh thu cao nhất.
- United States là quốc gia doanh thu cao nhất.

### Page 2 - Customer Analysis

Mục tiêu: Phân tích nhóm khách hàng.

Nên nói:

> Trang Customer Analysis giúp xem nhóm khách hàng nào đóng góp nhiều doanh thu, phân tích theo quốc gia, nhóm tuổi, hạng thành viên và trạng thái khách hàng. Trang này hỗ trợ nhận diện nhóm khách hàng có giá trị cao và nhóm cần theo dõi thêm.

Nội dung nên có:

- Doanh thu theo quốc gia.
- Doanh thu/số đơn theo nhóm tuổi.
- Membership tier.
- Customer status.
- Matrix chi tiết khách hàng.

### Page 3 - Product Performance

Mục tiêu: Phân tích hiệu quả sản phẩm theo doanh thu, rating và giá.

Nên nói:

> Trang Product Performance tập trung phân tích sản phẩm và danh mục theo doanh thu, giá trung bình và điểm đánh giá. Trang này giúp xem danh mục nào tạo doanh thu cao, sản phẩm nào nổi bật và mối quan hệ giữa giá với rating.

Nội dung đã thấy trong dashboard:

- Total Revenue.
- Total Orders.
- Return Rate.
- Average Rating.
- Price vs Rating by Product.
- Total Revenue by Category.
- Top Products by Revenue.

### Page 4 - Return Analysis

Mục tiêu: Phân tích hoàn trả sản phẩm.

Nên nói:

> Trang Return Analysis tập trung vào tỷ lệ hoàn trả theo danh mục và sản phẩm. Trang này giúp phát hiện các sản phẩm hoặc danh mục có tỷ lệ hoàn trả cao để kiểm tra thêm về chất lượng sản phẩm, đóng gói hoặc quá trình vận chuyển.

Nội dung đã thấy trong dashboard:

- Return Rate by Category.
- Top Products by Return Rate.
- Product Performance Details.
- Insight box.

Lưu ý: Không khẳng định nguyên nhân hoàn trả nếu dữ liệu không có trường lý do hoàn trả. Chỉ nói “cần kiểm tra thêm”.

### Page 5 - Behavior & Payment Analysis

Mục tiêu: Phân tích hành vi mua hàng và thanh toán.

Nên nói:

> Trang Behavior & Payment Analysis giúp xem khách hàng thường mua bằng thiết bị nào, thanh toán bằng phương thức nào, thời lượng phiên mua hàng ra sao, số trang đã xem trước khi mua và tỷ lệ khách hàng để lại đánh giá.

Nội dung nên có:

- Orders by Device.
- Revenue/Orders by Payment Method.
- Orders by Session Duration.
- Orders by Pages Viewed Before Purchase.
- Orders by Rating Status.
- Repeat Order Rate.

## 11. Insight chính có thể dùng khi thuyết trình

### Insight 1 - Doanh thu tổng quan

> Tổng doanh thu đạt khoảng 3.14 triệu USD từ 25,000 đơn hàng. Giá trị đơn hàng trung bình đạt khoảng 125.46 USD.

### Insight 2 - Danh mục sản phẩm

> Electronics là danh mục đóng góp doanh thu cao nhất, đạt khoảng 1.15 triệu USD, chiếm khoảng 36.63% tổng doanh thu.

### Insight 3 - Quốc gia

> United States là quốc gia đóng góp doanh thu lớn nhất, đạt khoảng 978 nghìn USD, chiếm khoảng 31.19% tổng doanh thu.

### Insight 4 - Trạng thái đơn hàng

> Phần lớn đơn hàng ở trạng thái Delivered với 20,497 đơn, tương ứng 81.99%. Tỷ lệ hoàn trả là 8.08%, đây là chỉ số cần theo dõi thêm.

### Insight 5 - Rating

> Chỉ khoảng 37% đơn hàng có đánh giá, trong khi 63% chưa có đánh giá. Vì vậy nhóm tách riêng Rated và Not rated để tránh kết luận sai.

### Insight 6 - Thiết bị

> Mobile là thiết bị có số đơn hàng cao nhất, chiếm khoảng 55.96% số đơn. Điều này cho thấy trong bộ dữ liệu, hành vi mua hàng qua thiết bị di động chiếm tỷ trọng lớn.

## 12. File đã tạo trong dự án

Các file quan trọng hiện có:

```text
docs/bao_cao_DATN_ban_nhap_can_bo_sung_anh.md
docs/Bao_cao_DATN_Phan_tich_hanh_vi_khach_hang_va_hieu_qua_kinh_doanh.docx
docs/DATN_Ecommerce_Presentation_Draft.pptx
docs/DATN_Ecommerce_Presentation_Detailed_26slides.pptx
docs/TOM_TAT_DU_AN_GUI_THANH_VIEN_NHOM.md
powerbi/datn_ecommerce_blue_teal_theme.json
```

Trong đó:

- File `.docx` là báo cáo Word bản nháp đã xuất.
- File `DATN_Ecommerce_Presentation_Detailed_26slides.pptx` là slide chi tiết để thuyết trình.
- File `TOM_TAT_DU_AN_GUI_THANH_VIEN_NHOM.md` là file tóm tắt này để gửi thành viên nhóm.

## 13. Việc mỗi thành viên cần làm tiếp

1. Kiểm tra lại dashboard/page của mình.
2. Chụp ảnh dashboard rõ nét gửi cho Tai để chèn vào báo cáo và slide.
3. Viết 3–5 insight ngắn cho page mình phụ trách.
4. Không xóa measure, không đổi relationship, không đổi tên bảng/cột nếu không báo trước.
5. Khi thuyết trình, chỉ nói theo dữ liệu đã có, không bịa nguồn dữ liệu hoặc công ty thật.

## 14. Câu hỏi bảo vệ dễ gặp

### Dữ liệu lấy từ đâu?

> Dữ liệu dùng cho mục đích học tập và mô phỏng nghiệp vụ thương mại điện tử, không đại diện trực tiếp cho một công ty cụ thể.

### Vì sao dùng Star Schema?

> Vì đơn hàng là bảng giao dịch trung tâm, còn khách hàng, sản phẩm, thời gian, thanh toán và thiết bị là các chiều phân tích. Mô hình này phù hợp để làm dashboard BI.

### Vì sao không xóa rating thiếu?

> Vì khách hàng mua hàng nhưng không đánh giá là bình thường. Nếu xóa sẽ mất nhiều đơn hàng và làm sai doanh thu. Nhóm tạo thêm `has_rating` và `rating_status` để phân tích riêng.

### Vì sao dùng Power BI?

> Nhóm dùng Power BI vì dữ liệu đã được lưu trong SQL Server và Power BI hỗ trợ kết nối SQL Server, xây dựng dashboard tương tác, phù hợp với mục tiêu báo cáo phân tích kinh doanh.

### Vì sao năm 2026 không kết luận mạnh?

> Dữ liệu năm 2026 chỉ có đến 2026-03-30, chưa đủ cả năm nên không thể kết luận xu hướng cho toàn bộ năm 2026.

## 15. Tin nhắn ngắn gửi nhóm

Có thể gửi kèm file này với nội dung:

```text
Mọi người đọc file tóm tắt dự án này để nắm toàn bộ luồng DATN, dữ liệu, dashboard, phân công và nội dung cần nói khi báo cáo. Ai phụ trách page nào thì kiểm tra lại page đó, chụp ảnh rõ nét và viết giúp 3–5 insight ngắn gửi lại để tổng hợp vào báo cáo/slide.
```
