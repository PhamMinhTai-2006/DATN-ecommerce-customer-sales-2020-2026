# GIẢI THÍCH QUÁ TRÌNH THU THẬP, LÀM SẠCH VÀ TỔ CHỨC MÔ HÌNH DỮ LIỆU

## 1. Tổng quan luồng dữ liệu

Dự án sử dụng bộ dữ liệu thương mại điện tử dạng CSV để phân tích hành vi khách hàng và hiệu quả kinh doanh. Dữ liệu ban đầu được đặt trong thư mục `data/raw`, sau đó được xử lý bằng Python, tổ chức lại thành mô hình dữ liệu dạng Star Schema, lưu vào SQL Server và kết nối sang Power BI để xây dựng dashboard.

Luồng tổng quát:

```text
Dữ liệu CSV gốc
→ Đọc và kiểm tra dữ liệu bằng Python
→ Làm sạch dữ liệu
→ Chuyển đổi và tạo cột phân tích
→ Tạo bảng fact/dimension theo Star Schema
→ Lưu dữ liệu processed ra CSV
→ Import vào SQL Server
→ Power BI kết nối SQL Server để trực quan hóa
```

## 2. Thu thập dữ liệu

### 2.1 Nguồn dữ liệu

Dữ liệu dùng trong dự án là dữ liệu thương mại điện tử phục vụ mục đích học tập/mô phỏng, không gán cho một công ty thật cụ thể.

Dữ liệu gốc gồm 4 file chính:

| File | Số dòng | Vai trò |
|---|---:|---|
| `orders.csv` | 25,000 | Dữ liệu chi tiết đơn hàng, doanh thu, trạng thái đơn, hoàn trả, rating và hành vi mua |
| `customers.csv` | 8,000 | Thông tin khách hàng, quốc gia, tuổi, giới tính, hạng thành viên, churn và hành vi khách hàng |
| `product_summary.csv` | 140 | Thông tin tổng hợp theo sản phẩm và danh mục |
| `monthly_revenue.csv` | 75 | Dữ liệu doanh thu theo tháng, dùng để đối chiếu xu hướng |

### 2.2 Lý do giữ dữ liệu gốc

Nhóm giữ nguyên dữ liệu gốc trong `data/raw` và không chỉnh sửa trực tiếp. Việc này giúp:

- Có thể đối chiếu lại dữ liệu ban đầu khi cần.
- Có thể chạy lại toàn bộ pipeline xử lý.
- Tránh mất bằng chứng về dữ liệu đầu vào.
- Đảm bảo quy trình xử lý minh bạch khi báo cáo.

## 3. Làm sạch dữ liệu

Quá trình làm sạch được thực hiện bằng Python trong file:

```text
src/build_data_model.py
```

### 3.1 Nguyên tắc làm sạch

Nhóm áp dụng các nguyên tắc sau:

- Không sửa trực tiếp file gốc.
- Không xóa dữ liệu tùy tiện nếu chưa có lý do nghiệp vụ.
- Các bước xử lý được viết bằng code để có thể chạy lại.
- Các giá trị thiếu được ghi nhận, phân tích và giải thích.
- Các cột tiền, ngày tháng, trạng thái được chuẩn hóa trước khi đưa vào mô hình.

### 3.2 Làm sạch bảng đơn hàng

Bảng `orders.csv` là bảng quan trọng nhất vì chứa giao dịch bán hàng. Các bước xử lý chính gồm:

1. **Chuẩn hóa kiểu ngày tháng**
   - Chuyển `order_date` và `delivery_date` sang kiểu ngày.
   - Tạo `order_date_key` để liên kết với bảng thời gian `dim_date`.

2. **Chuẩn hóa kiểu số**
   - Chuyển các cột như `unit_price_usd`, `quantity`, `subtotal_usd`, `discount_amount_usd`, `shipping_fee_usd`, `tax_amount_usd`, `total_amount_usd` sang kiểu số.
   - Chuyển các cột hành vi như `session_duration_minutes`, `pages_viewed_before_purchase` sang kiểu số.

3. **Kiểm tra công thức tiền**
   - Kiểm tra thành tiền trước giảm giá:

```text
calculated_subtotal_usd = unit_price_usd * quantity
```

   - Kiểm tra tổng tiền cuối cùng:

```text
calculated_total_amount_usd = subtotal_usd - discount_amount_usd + shipping_fee_usd + tax_amount_usd
```

   - Tạo các cột audit như `subtotal_check` và `total_amount_check` để kiểm chứng.

4. **Xử lý rating thiếu**
   - Cột `customer_rating` thiếu 15,749 dòng, tương đương khoảng 63%.
   - Nhóm không xóa các dòng này vì khách hàng mua hàng nhưng không đánh giá là tình huống bình thường trong thương mại điện tử.
   - Nhóm tạo thêm:

```text
has_rating
rating_status = Rated / Not rated
```

   để phân tích riêng nhóm có đánh giá và chưa có đánh giá.

5. **Tạo cột trạng thái hỗ trợ phân tích**
   - `is_delivered`
   - `is_cancelled`
   - `is_processing`
   - `is_returned_order`
   - `order_year_month`

Các cột này giúp tính KPI và làm dashboard dễ hơn.

### 3.3 Làm sạch bảng khách hàng

Bảng `customers.csv` được xử lý để phục vụ phân tích khách hàng. Các bước chính:

- Chuyển `registration_date` sang kiểu ngày.
- Tạo `registration_date_key`.
- Chuyển các cột như `age`, `total_orders`, `total_spend_usd`, `avg_order_value_usd`, `returns_made` sang kiểu số.
- Tạo nhóm tuổi `age_group`:

```text
18-24, 25-34, 35-44, 45-54, 55-64, 65+
```

- Tạo phân khúc chi tiêu `spend_segment`:

```text
Low, Medium, High, VIP
```

- Tạo `customer_status`:

```text
Active / Churned
```

Các cột này giúp dashboard Customer Analysis dễ đọc hơn.

### 3.4 Làm sạch bảng sản phẩm

Bảng `product_summary.csv` được xử lý để phục vụ phân tích sản phẩm và hoàn trả:

- Chuẩn hóa tên sản phẩm và danh mục.
- Chuyển các cột doanh thu, số đơn, giá trung bình, rating, return rate sang kiểu số.
- Tạo khóa thay thế `product_key` để liên kết với bảng fact.

## 4. Chuyển đổi dữ liệu

Sau khi làm sạch, dữ liệu được chuyển đổi để phù hợp với phân tích BI.

Các chuyển đổi chính:

| Chuyển đổi | Mục đích |
|---|---|
| Tạo `order_date_key` | Liên kết đơn hàng với bảng thời gian |
| Tạo `product_key` | Liên kết đơn hàng với bảng sản phẩm |
| Tạo `payment_key` | Liên kết đơn hàng với bảng phương thức thanh toán |
| Tạo `device_key` | Liên kết đơn hàng với bảng thiết bị |
| Tạo `rating_status` | Phân tích đơn có/chưa có đánh giá |
| Tạo `age_group` | Phân tích khách hàng theo nhóm tuổi |
| Tạo `spend_segment` | Phân tích khách hàng theo mức chi tiêu |
| Tạo `customer_status` | Phân tích khách hàng active/churned |

## 5. Tổ chức mô hình dữ liệu

### 5.1 Lý do dùng Star Schema

Dự án dùng mô hình Star Schema vì đây là mô hình phù hợp cho phân tích BI và dashboard. Trong mô hình này:

- Bảng fact chứa giao dịch và số liệu đo lường.
- Các bảng dimension chứa thông tin mô tả để lọc, nhóm và phân tích.

Mô hình này giúp:

- Dễ tạo quan hệ trong Power BI/Tableau.
- Dễ tính KPI.
- Dễ mở rộng thêm dimension.
- Hạn chế trùng lặp dữ liệu.
- Giúp báo cáo rõ ràng hơn khi bảo vệ.

### 5.2 Bảng fact

Bảng trung tâm là:

```text
fact_orders
```

Vai trò:

- Lưu từng đơn hàng/giao dịch.
- Chứa doanh thu, số lượng, giảm giá, thuế, phí vận chuyển.
- Chứa trạng thái đơn hàng, hoàn trả, rating và hành vi mua.
- Là nguồn tính các KPI như Total Revenue, Total Orders, AOV, Return Rate.

### 5.3 Các bảng dimension

| Bảng | Vai trò |
|---|---|
| `dim_customers` | Phân tích theo khách hàng, quốc gia, tuổi, giới tính, membership, churn |
| `dim_products` | Phân tích theo sản phẩm, danh mục, giá, rating, return rate |
| `dim_date` | Phân tích theo ngày, tháng, quý, năm |
| `dim_payment` | Phân tích theo phương thức thanh toán |
| `dim_device` | Phân tích theo thiết bị mua hàng |

### 5.4 Quan hệ dữ liệu

```text
fact_orders.customer_id    → dim_customers.customer_id
fact_orders.product_key    → dim_products.product_key
fact_orders.order_date_key → dim_date.date_key
fact_orders.payment_key    → dim_payment.payment_key
fact_orders.device_key     → dim_device.device_key
```

Trong Power BI, các quan hệ này nên để dạng many-to-one từ `fact_orders` sang các bảng dimension.

## 6. Dữ liệu đầu ra

Sau khi chạy pipeline, dữ liệu processed nằm trong:

```text
data/processed
```

Các file chính:

| File | Số dòng | Vai trò |
|---|---:|---|
| `fact_orders.csv` | 25,000 | Bảng giao dịch trung tâm |
| `dim_customers.csv` | 8,000 | Bảng khách hàng |
| `dim_products.csv` | 140 | Bảng sản phẩm |
| `dim_date.csv` | 5,367 | Bảng thời gian |
| `dim_payment.csv` | 7 | Bảng phương thức thanh toán |
| `dim_device.csv` | 3 | Bảng thiết bị |

Ngoài ra có các file audit:

```text
cleaned_orders_audit.csv
cleaned_customers_audit.csv
cleaned_products_audit.csv
```

Các file audit dùng để đối chiếu quá trình xử lý, nhưng không nhất thiết phải đưa vào Power BI.

## 7. Kiểm tra chất lượng sau xử lý

Pipeline tạo các báo cáo trong thư mục:

```text
reports
```

| File | Nội dung |
|---|---|
| `data_quality_summary.csv` | Tổng hợp số dòng, số cột, dòng trùng, missing values |
| `missing_values_report.csv` | Thống kê các cột có giá trị thiếu |
| `business_rule_checks.csv` | Kiểm tra khóa, công thức doanh thu và quan hệ |
| `kpi_snapshot.csv` | Snapshot KPI tổng quan phục vụ báo cáo/demo |

KPI chính sau kiểm tra:

| Chỉ số | Giá trị |
|---|---:|
| Tổng doanh thu | 3,136,404.66 USD |
| Tổng đơn hàng | 25,000 |
| Tổng khách hàng | 8,000 |
| AOV | 125.46 USD |
| Đơn hoàn trả | 2,020 |
| Return Rate | 8.08% |
| Đơn có rating | 9,251 |
| Đơn thiếu rating | 15,749 |

## 8. Lưu trữ vào SQL Server

Sau khi có dữ liệu processed, nhóm lưu dữ liệu vào SQL Server với database:

```text
DATN_Ecommerce
```

Các script nằm trong:

```text
sql/sqlserver
```

| File | Vai trò |
|---|---|
| `01_create_database.sql` | Tạo database |
| `02_create_tables.sql` | Tạo bảng fact/dimension |
| `03_import_processed_csv_guide.md` | Hướng dẫn import CSV vào SQL Server |
| `04_validation_queries.sql` | Query kiểm tra dữ liệu |
| `05_business_kpi_queries.sql` | Query KPI phục vụ báo cáo |

Power BI kết nối vào SQL Server để lấy dữ liệu và xây dựng dashboard.

## 9. Cách giải thích ngắn khi bảo vệ

Có thể nói:

> Dữ liệu ban đầu của nhóm gồm các file CSV về đơn hàng, khách hàng, sản phẩm và doanh thu theo tháng. Nhóm không chỉnh sửa trực tiếp dữ liệu gốc mà dùng Python để đọc, kiểm tra, làm sạch và chuyển đổi dữ liệu. Sau đó nhóm tổ chức lại dữ liệu theo mô hình Star Schema, trong đó `fact_orders` là bảng trung tâm, liên kết với các bảng chiều như khách hàng, sản phẩm, thời gian, thanh toán và thiết bị. Dữ liệu sau xử lý được lưu vào SQL Server và Power BI kết nối đến SQL Server để xây dựng dashboard phân tích.

## 10. Câu hỏi dễ gặp

### Vì sao không xóa dòng thiếu rating?

Vì khách hàng không đánh giá sau khi mua hàng là hiện tượng bình thường. Nếu xóa các dòng này sẽ làm mất đơn hàng và làm sai doanh thu.

### Vì sao dùng Star Schema?

Vì Star Schema phù hợp cho dashboard BI, dễ tính KPI, dễ lọc theo các chiều như khách hàng, sản phẩm, thời gian, thanh toán và thiết bị.

### Vì sao dùng `total_amount_usd` cho doanh thu?

Vì `total_amount_usd` là tổng tiền cuối cùng của đơn hàng sau khi tính subtotal, giảm giá, phí vận chuyển và thuế. `discount_amount_usd` chỉ là tiền giảm giá, không phải doanh thu.

### Vì sao `dim_date` có từ năm 2011?

Vì bảng thời gian bao phủ cả ngày đăng ký khách hàng, mà ngày đăng ký có từ năm 2011. Tuy nhiên doanh thu đơn hàng được phân tích chủ yếu trong giai đoạn 2020–2026.
