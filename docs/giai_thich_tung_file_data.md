# Giải thích từng file data trong dự án DATN Ecommerce

Tài liệu này dùng để giải thích vai trò của từng file dữ liệu trong dự án, các cột chính, điểm cần chú ý và những điểm có vẻ lạ/bất thường. Nội dung viết theo hướng dễ trình bày trong báo cáo và khi bảo vệ.

## 1. Tổng quan thư mục dữ liệu

Dự án hiện có 3 nhóm file chính:

| Nhóm file | Vị trí | Ý nghĩa |
|---|---|---|
| Dữ liệu gốc | `data/raw/` | Dữ liệu ban đầu dùng làm đầu vào để xử lý. |
| Dữ liệu đã xử lý | `data/processed/` | Dữ liệu sau khi làm sạch, bổ sung cột, chuẩn hóa và tách theo mô hình Star Schema. |
| Báo cáo kiểm tra | `reports/` | Các file tổng hợp KPI, missing value, kiểm tra quy tắc nghiệp vụ và chất lượng dữ liệu. |

Các chỉ số tổng quan đã kiểm tra:

| Chỉ số | Giá trị |
|---|---:|
| Tổng đơn hàng | 25,000 |
| Tổng khách hàng | 8,000 |
| Tổng sản phẩm | 140 |
| Tổng doanh thu | 3,136,404.66 USD |
| Giá trị đơn hàng trung bình | 125.46 USD |
| Đơn hàng hoàn trả | 2,020 |
| Tỷ lệ hoàn trả | 8.08% |
| Đơn hàng thiếu đánh giá | 15,749 đơn, chiếm 63.00% |
| Khoảng ngày đặt hàng | 2020-01-01 đến 2026-03-30 |
| Khoảng ngày giao hàng | 2020-01-03 đến 2026-04-12 |
| Khoảng ngày đăng ký khách hàng | 2011-08-03 đến 2026-04-01 |

---

# 2. Nhóm dữ liệu gốc `data/raw/`

## 2.1. `data/raw/orders.csv`

### Vai trò

Đây là file dữ liệu đơn hàng gốc. File này là nguồn chính để phân tích doanh thu, số lượng đơn hàng, trạng thái đơn, hoàn trả, phương thức thanh toán, thiết bị mua hàng và hành vi trước khi mua.

### Quy mô dữ liệu

| Thông tin | Giá trị |
|---|---:|
| Số dòng | 25,000 |
| Số cột | 28 |
| Mã đơn hàng duy nhất | 25,000 |
| Dòng trùng lặp | 0 |
| Khoảng ngày đặt hàng | 2020-01-01 đến 2026-03-30 |
| Khoảng ngày giao hàng | 2020-01-03 đến 2026-04-12 |

### Các nhóm cột chính

| Nhóm cột | Cột tiêu biểu | Ý nghĩa |
|---|---|---|
| Định danh | `order_id`, `customer_id` | Xác định đơn hàng và khách hàng đặt đơn. |
| Thời gian | `order_date`, `year`, `month`, `quarter`, `day_of_week`, `delivery_date` | Dùng để phân tích xu hướng theo thời gian. |
| Sản phẩm | `product_name`, `category`, `unit_price_usd`, `quantity` | Thông tin sản phẩm và số lượng mua. |
| Tài chính | `subtotal_usd`, `discount_pct`, `discount_amount_usd`, `shipping_fee_usd`, `tax_pct`, `tax_amount_usd`, `total_amount_usd` | Dùng tính doanh thu, chiết khấu, thuế, phí vận chuyển. |
| Thanh toán/hành vi | `payment_method`, `device_used`, `session_duration_minutes`, `pages_viewed_before_purchase` | Phân tích cách khách hàng mua hàng. |
| Trạng thái | `order_status`, `returned`, `customer_rating`, `is_repeat_customer` | Theo dõi đơn giao thành công, hoàn trả, hủy, đang xử lý và đánh giá. |

### Điểm lạ/bất thường cần giải thích

1. **Thiếu `customer_rating` khá nhiều**
   - Có 15,749 đơn thiếu đánh giá, chiếm 63.00%.
   - Đây không phải lỗi nghiêm trọng vì trong thực tế nhiều khách hàng mua hàng nhưng không để lại đánh giá.
   - Nhóm không xóa các đơn này vì nếu xóa sẽ mất phần lớn dữ liệu doanh thu.
   - Cách xử lý: tạo thêm cột `has_rating` và `rating_status` ở dữ liệu đã xử lý để phân biệt đơn có đánh giá và chưa đánh giá.

2. **Dữ liệu năm 2026 chỉ có một phần**
   - Năm 2026 chỉ có đơn đến ngày 2026-03-30, tức chỉ khoảng 3 tháng đầu năm.
   - Khi làm biểu đồ doanh thu theo năm, năm 2026 có thể thấp hơn các năm trước. Điều này không nên hiểu là kinh doanh giảm mạnh, mà là do năm 2026 chưa đủ 12 tháng dữ liệu.

3. **Ngày giao hàng kéo dài sang 2026-04-12**
   - Một số đơn đặt cuối tháng 3/2026 có ngày giao sau đó nên `delivery_date` vượt qua `order_date` tối đa.
   - Đây là hợp lý vì giao hàng thường diễn ra sau ngày đặt hàng.

4. **Có đơn trạng thái `Processing` và `Cancelled`**
   - Dữ liệu không chỉ gồm đơn đã giao thành công. Có 1,027 đơn đang xử lý và 1,456 đơn bị hủy.
   - Khi tính doanh thu thực nhận, cần cân nhắc có lấy toàn bộ đơn hay chỉ lấy đơn `Delivered`. Trong dashboard tổng quan hiện đang dùng tổng tiền theo toàn bộ `fact_orders`, còn nếu giáo viên hỏi thì có thể giải thích đây là doanh thu ghi nhận theo đơn hàng trong dataset.

5. **`session_duration_minutes` có giá trị cao nhất 361.2 phút**
   - Đây là phiên truy cập rất dài so với trung bình 16.78 phút.
   - Có thể xem là outlier hành vi người dùng, ví dụ khách mở trang lâu, để tab trình duyệt, hoặc cân nhắc lâu trước khi mua.
   - Không cần xóa nếu mục tiêu là phân tích hành vi tổng thể, nhưng khi trực quan hóa nên dùng biểu đồ phù hợp hoặc lọc outlier nếu biểu đồ bị méo.

---

## 2.2. `data/raw/customers.csv`

### Vai trò

Đây là file dữ liệu khách hàng gốc. File này dùng để phân tích đặc điểm khách hàng như quốc gia, tuổi, giới tính, hạng thành viên, kênh tiếp cận, thiết bị/thanh toán ưa thích và trạng thái rời bỏ.

### Quy mô dữ liệu

| Thông tin | Giá trị |
|---|---:|
| Số dòng | 8,000 |
| Số cột | 20 |
| Mã khách hàng duy nhất | 8,000 |
| Dòng trùng lặp | 0 |
| Missing value | 0 |
| Khoảng ngày đăng ký | 2011-08-03 đến 2026-04-01 |

### Các nhóm cột chính

| Nhóm cột | Cột tiêu biểu | Ý nghĩa |
|---|---|---|
| Định danh | `customer_id` | Mã khách hàng. |
| Nhân khẩu học | `country`, `age`, `gender` | Phân tích chân dung khách hàng. |
| Thành viên | `membership_tier`, `registration_date` | Theo dõi hạng thành viên và thời điểm đăng ký. |
| Giá trị khách hàng | `total_orders`, `total_spend_usd`, `avg_order_value_usd`, `days_since_last_purchase` | Đánh giá mức độ mua hàng và giá trị khách hàng. |
| Sở thích | `preferred_category`, `preferred_device`, `preferred_payment_method` | Hiểu hành vi và lựa chọn phổ biến của khách. |
| Marketing | `acquisition_channel`, `newsletter_subscribed` | Phân tích kênh thu hút khách hàng. |
| Chăm sóc khách hàng | `reviews_given`, `avg_review_score`, `returns_made`, `wishlist_items`, `churned` | Theo dõi đánh giá, hoàn trả, wishlist và rời bỏ. |

### Điểm lạ/bất thường cần giải thích

1. **Ngày đăng ký khách hàng bắt đầu từ năm 2011, trong khi đơn hàng chỉ từ 2020**
   - Đây là điểm dễ gây thắc mắc.
   - Có thể hiểu là hệ thống đã có khách hàng đăng ký từ trước, nhưng dữ liệu đơn hàng trong phạm vi dự án chỉ lấy giai đoạn 2020-2026.
   - Vì vậy khách hàng có thể đăng ký trước năm 2020 nhưng đơn hàng phân tích chỉ nằm từ năm 2020 trở đi.

2. **Có khách hàng đăng ký đến 2026-04-01, sau ngày đặt hàng cuối cùng 2026-03-30**
   - Đây không nhất thiết là lỗi. File khách hàng có thể chứa danh sách khách mới đăng ký, kể cả chưa phát sinh đơn hàng trong khoảng dữ liệu đơn hàng.
   - Khi tính số khách hàng trên dashboard kinh doanh, nếu muốn phản ánh khách có mua hàng thì nên đếm khách trong `fact_orders`; nếu muốn phản ánh tổng tệp khách hàng thì đếm trong `dim_customers`.

3. **Một số khách có `total_spend_usd` và `total_orders` rất cao**
   - `total_orders` cao nhất là 79, `total_spend_usd` cao nhất là 61,282.48 USD.
   - Đây có thể là nhóm khách VIP/khách mua nhiều, không nên xóa. Nên dùng để phân nhóm giá trị khách hàng.

4. **Có giới tính `Other`**
   - Có 239 khách thuộc nhóm `Other`.
   - Đây là giá trị hợp lệ trong dữ liệu khách hàng hiện đại, không phải lỗi nhập liệu.

5. **Có khách hàng `Churned`**
   - Có 715 khách hàng rời bỏ, tương ứng khoảng 8.94%.
   - Đây là biến tốt để phân tích giữ chân khách hàng.

---

## 2.3. `data/raw/product_summary.csv`

### Vai trò

Đây là file tổng hợp theo sản phẩm. File này dùng để phân tích hiệu quả sản phẩm/danh mục: tổng đơn, doanh thu, giá trung bình, điểm đánh giá, tỷ lệ hoàn trả, chiết khấu và thời gian giao hàng.

### Quy mô dữ liệu

| Thông tin | Giá trị |
|---|---:|
| Số dòng | 140 |
| Số cột | 9 |
| Số sản phẩm | 140 |
| Số danh mục | 14 |
| Missing value | 0 |

### Các cột chính

| Cột | Ý nghĩa |
|---|---|
| `category` | Danh mục sản phẩm. |
| `product_name` | Tên sản phẩm. |
| `total_orders` | Tổng số đơn liên quan đến sản phẩm. |
| `total_revenue_usd` | Tổng doanh thu theo sản phẩm. |
| `avg_price` | Giá trung bình. |
| `avg_rating` | Điểm đánh giá trung bình. |
| `return_rate` | Tỷ lệ hoàn trả theo sản phẩm. |
| `avg_discount_pct` | Tỷ lệ giảm giá trung bình. |
| `avg_delivery_days` | Số ngày giao hàng trung bình. |

### Điểm lạ/bất thường cần giải thích

1. **`return_rate` theo sản phẩm dao động từ 3% đến 17%**
   - Một số sản phẩm có tỷ lệ hoàn trả cao hơn trung bình.
   - Đây là điểm cần phân tích trong dashboard sản phẩm để phát hiện nhóm sản phẩm cần kiểm tra chất lượng, mô tả, giá hoặc vận chuyển.

2. **Điểm đánh giá trung bình khá tập trung**
   - `avg_rating` dao động từ 3.60 đến 4.23, trung bình khoảng 4.00.
   - Khoảng dao động không quá rộng, nên khi vẽ biểu đồ rating cần chú ý trục biểu đồ để tránh làm chênh lệch nhìn quá lớn.

3. **Có sản phẩm doanh thu rất cao so với sản phẩm khác**
   - Doanh thu sản phẩm cao nhất là 124,113.88 USD, thấp nhất là 3,231.83 USD.
   - Đây không phải lỗi mà là sự khác biệt hiệu suất bán hàng giữa sản phẩm bán chạy và sản phẩm bán chậm.

---

## 2.4. `data/raw/monthly_revenue.csv`

### Vai trò

Đây là file tổng hợp doanh thu theo tháng. File này phù hợp để xem xu hướng nhanh theo tháng/năm mà không cần tính lại từ từng đơn hàng.

### Quy mô dữ liệu

| Thông tin | Giá trị |
|---|---:|
| Số dòng | 75 |
| Số cột | 10 |
| Khoảng thời gian | 2020-01 đến 2026-03 |
| Missing value | 0 |

### Các cột chính

| Cột | Ý nghĩa |
|---|---|
| `year`, `month`, `quarter` | Thời gian tổng hợp. |
| `orders` | Số đơn trong tháng. |
| `revenue_usd` | Doanh thu trong tháng. |
| `avg_order_value` | Giá trị đơn hàng trung bình trong tháng. |
| `avg_discount_pct` | Tỷ lệ giảm giá trung bình. |
| `return_rate` | Tỷ lệ hoàn trả theo tháng. |
| `unique_customers` | Số khách hàng duy nhất trong tháng. |
| `new_customers` | Số khách hàng mới trong tháng. |

### Điểm lạ/bất thường cần giải thích

1. **Năm 2026 chỉ có 3 tháng**
   - File có đủ 12 tháng cho các năm 2020-2025, nhưng năm 2026 chỉ có tháng 1 đến tháng 3.
   - Khi so sánh doanh thu theo năm, cần ghi chú rằng năm 2026 là dữ liệu chưa đủ năm.

2. **Cột `return_rate` trong file này đang toàn 0.0**
   - Đây là điểm cần chú ý vì file đơn hàng thực tế có 2,020 đơn hoàn trả, tỷ lệ 8.08%.
   - Có thể file `monthly_revenue.csv` là bảng tổng hợp thô ban đầu chưa tính đúng tỷ lệ hoàn trả, hoặc logic tạo file này chưa cập nhật theo cột `returned`.
   - Khi làm dashboard chính, nên ưu tiên tính tỷ lệ hoàn trả từ `fact_orders` thay vì dùng `return_rate` trong file này.

---

# 3. Nhóm dữ liệu đã xử lý `data/processed/`

## 3.1. `data/processed/fact_orders.csv`

### Vai trò

Đây là bảng fact chính của mô hình Star Schema. Mỗi dòng tương ứng với một đơn hàng. File này dùng để tính KPI chính: doanh thu, số đơn, AOV, tỷ lệ hoàn trả, trạng thái đơn, rating coverage và hành vi mua hàng.

### Quy mô dữ liệu

| Thông tin | Giá trị |
|---|---:|
| Số dòng | 25,000 |
| Số cột | 32 |
| Mã đơn hàng duy nhất | 25,000 |
| Missing value | Chỉ thiếu `customer_rating`: 15,749 dòng |

### Các khóa liên kết

| Cột trong `fact_orders` | Liên kết tới bảng | Ý nghĩa |
|---|---|---|
| `customer_id` | `dim_customers[customer_id]` | Liên kết đơn hàng với khách hàng. |
| `product_key` | `dim_products[product_key]` | Liên kết đơn hàng với sản phẩm. |
| `order_date_key` | `dim_date[date_key]` | Liên kết đơn hàng với thời gian đặt hàng. |
| `payment_key` | `dim_payment[payment_key]` | Liên kết đơn hàng với phương thức thanh toán. |
| `device_key` | `dim_device[device_key]` | Liên kết đơn hàng với thiết bị mua hàng. |

### Điểm lạ/bất thường cần giải thích

1. **`customer_rating` thiếu 63%**
   - Giống file gốc, đây là missing value có thể giải thích bằng hành vi khách hàng không đánh giá sau khi mua.
   - Không xóa dữ liệu; sử dụng `has_rating` và `rating_status` để phân tích riêng.

2. **Các cột kiểm tra công thức đều đúng**
   - `subtotal_check` = True cho 25,000 dòng.
   - `total_amount_check` = True cho 25,000 dòng.
   - Điều này chứng minh công thức tính tiền hàng và tổng tiền sau thuế/phí/giảm giá đã được kiểm tra.

3. **Có nhiều cột dạng cờ 0/1**
   - Ví dụ: `returned`, `is_delivered`, `is_cancelled`, `is_processing`, `is_returned_order`, `has_rating`, `is_repeat_customer`.
   - Khi đưa vào Power BI, các cột này có thể được hiểu là số 0/1 hoặc True/False tùy kiểu dữ liệu. Nếu DAX lỗi khi so sánh `= 1`, có thể đổi sang `= TRUE()`.

4. **Có 337 khách hàng trong `dim_customers` chưa có đơn trong `fact_orders`**
   - `dim_customers` có 8,000 khách, nhưng `fact_orders` chỉ có 7,663 khách phát sinh đơn.
   - Đây là bình thường vì có khách hàng đăng ký nhưng chưa mua hàng trong giai đoạn phân tích.

---

## 3.2. `data/processed/dim_customers.csv`

### Vai trò

Đây là bảng dimension khách hàng. Bảng này chứa thông tin mô tả khách hàng để phân tích doanh thu/đơn hàng theo quốc gia, tuổi, giới tính, hạng thành viên, kênh tiếp cận và phân khúc chi tiêu.

### Quy mô dữ liệu

| Thông tin | Giá trị |
|---|---:|
| Số dòng | 8,000 |
| Số cột | 16 |
| Missing value | 0 |
| Khoảng ngày đăng ký | 2011-08-03 đến 2026-04-01 |

### Điểm đáng chú ý

- Độ tuổi từ 18 đến 75, trung bình khoảng 35.62.
- Nhóm tuổi nhiều nhất là `35-44` và `25-34`.
- Hạng thành viên nhiều nhất là `Free`, sau đó là `Silver`, `Gold`, `Platinum`.
- Có phân khúc chi tiêu `Low`, `Medium`, `High`, `VIP` giúp phân tích giá trị khách hàng.

### Điểm lạ/bất thường cần giải thích

1. **Ngày đăng ký có từ 2011**
   - Đây là nguyên nhân làm bảng `dim_date` bắt đầu từ năm 2011.
   - Khi phân tích doanh thu, nên dùng quan hệ từ `fact_orders[order_date_key]` sang `dim_date[date_key]`, doanh thu vẫn chỉ xuất hiện từ 2020 trở đi.

2. **Có khách đăng ký nhưng chưa có đơn hàng**
   - Không phải tất cả 8,000 khách đều xuất hiện trong `fact_orders`.
   - Đây là tình huống thực tế: khách có tài khoản nhưng chưa mua hàng, hoặc không mua trong giai đoạn 2020-2026.

---

## 3.3. `data/processed/dim_products.csv`

### Vai trò

Đây là bảng dimension sản phẩm. Bảng này dùng để phân tích doanh thu, đơn hàng, tỷ lệ hoàn trả và đánh giá theo sản phẩm/danh mục.

### Quy mô dữ liệu

| Thông tin | Giá trị |
|---|---:|
| Số dòng | 140 |
| Số cột | 8 |
| Số danh mục | 14 |
| Missing value | 0 |

### Điểm đáng chú ý

- Mỗi sản phẩm có một `product_key` riêng để liên kết với `fact_orders`.
- Có các chỉ số tổng hợp sẵn như `avg_price`, `avg_rating`, `return_rate`, `avg_discount_pct`, `avg_delivery_days`.

### Điểm lạ/bất thường cần giải thích

- `return_rate` cao nhất đạt 17%, cao hơn mức trung bình toàn bộ đơn hàng là 8.08%.
- Điều này giúp phát hiện sản phẩm/danh mục có khả năng bị hoàn trả nhiều hơn, nhưng không nên kết luận ngay là lỗi sản phẩm nếu chưa phân tích thêm số lượng đơn, giá, đánh giá và thời gian giao hàng.

---

## 3.4. `data/processed/dim_date.csv`

### Vai trò

Đây là bảng dimension thời gian, dùng để phân tích dữ liệu theo ngày, tháng, quý, năm trong Power BI/SQL.

### Quy mô dữ liệu

| Thông tin | Giá trị |
|---|---:|
| Số dòng | 5,367 |
| Số cột | 9 |
| Khoảng ngày | 2011-08-03 đến 2026-04-12 |
| Số năm xuất hiện | 2011 đến 2026 |

### Điểm lạ/bất thường cần giải thích

**Vì sao `dim_date` có năm 2011-2019 trong khi đơn hàng chỉ từ 2020?**

Bảng `dim_date` được tạo để bao phủ nhiều loại ngày trong dữ liệu, gồm:

- Ngày đặt hàng: 2020-01-01 đến 2026-03-30.
- Ngày giao hàng: 2020-01-03 đến 2026-04-12.
- Ngày đăng ký khách hàng: 2011-08-03 đến 2026-04-01.

Vì ngày đăng ký khách hàng bắt đầu từ 2011 nên bảng ngày bắt đầu từ 2011. Đây là hợp lệ nếu `dim_date` được dùng như bảng thời gian dùng chung. Tuy nhiên khi làm dashboard doanh thu, cần lưu ý doanh thu chỉ phát sinh từ năm 2020.

Cách trình bày nếu giáo viên hỏi:

> `dim_date` là bảng thời gian dùng chung cho cả ngày đặt hàng, ngày giao hàng và ngày đăng ký khách hàng. Do khách hàng có ngày đăng ký từ năm 2011 nên bảng ngày bắt đầu từ 2011. Khi phân tích doanh thu, nhóm liên kết theo ngày đặt hàng nên doanh thu chỉ xuất hiện từ năm 2020 đến 2026.

### Lưu ý khi làm Power BI

- Nếu dùng slicer `dim_date[year]`, nên lọc hiển thị từ 2020-2026 cho dashboard doanh thu để tránh người xem thắc mắc vì sao có năm 2011-2019.
- Nếu phân tích khách hàng đăng ký mới thì có thể dùng đầy đủ từ 2011.
- Năm 2026 chưa đủ dữ liệu cả năm.

---

## 3.5. `data/processed/dim_payment.csv`

### Vai trò

Đây là bảng dimension phương thức thanh toán. Bảng này giúp thay tên phương thức thanh toán bằng khóa `payment_key` trong bảng fact.

### Quy mô dữ liệu

| Thông tin | Giá trị |
|---|---:|
| Số dòng | 7 |
| Số cột | 2 |

### Giá trị có trong bảng

- Bank Transfer
- Buy Now Pay Later
- Credit Card
- Cryptocurrency
- Debit Card
- PayPal
- UPI / Digital Wallet

### Điểm cần chú ý

- `Cryptocurrency` có số lượng ít hơn các phương thức khác, nhưng vẫn là giá trị hợp lệ.
- Trong phân tích, có thể nhóm các phương thức ít dùng vào nhóm “Khác” nếu biểu đồ quá rối.

---

## 3.6. `data/processed/dim_device.csv`

### Vai trò

Đây là bảng dimension thiết bị mua hàng. Bảng này dùng để phân tích khách hàng đặt hàng bằng thiết bị nào.

### Quy mô dữ liệu

| Thông tin | Giá trị |
|---|---:|
| Số dòng | 3 |
| Số cột | 2 |

### Giá trị có trong bảng

- Desktop
- Mobile
- Tablet

### Điểm cần chú ý

- Mobile là thiết bị có số đơn nhiều nhất trong `fact_orders`.
- Có thể dùng bảng này cho dashboard hành vi mua hàng.

---

## 3.7. Các file `cleaned_*_audit.csv`

Gồm:

- `data/processed/cleaned_orders_audit.csv`
- `data/processed/cleaned_customers_audit.csv`
- `data/processed/cleaned_products_audit.csv`

### Vai trò

Đây là các file dữ liệu đã làm sạch kèm thêm cột kiểm tra/audit. Chúng giúp chứng minh quá trình xử lý dữ liệu trước khi tách thành fact/dimension.

### Ý nghĩa từng file

| File | Vai trò |
|---|---|
| `cleaned_orders_audit.csv` | Đơn hàng sau xử lý, có thêm cột kiểm tra công thức tiền, cột trạng thái rating, cột ngày dạng key và cờ trạng thái đơn. |
| `cleaned_customers_audit.csv` | Khách hàng sau xử lý, có thêm nhóm tuổi, phân khúc chi tiêu, trạng thái khách hàng và khóa ngày đăng ký. |
| `cleaned_products_audit.csv` | Sản phẩm sau xử lý, có thêm `product_key` để liên kết với bảng fact. |

### Điểm lạ/bất thường cần giải thích

- Các file audit có nhiều cột hơn file raw vì đã bổ sung cột phục vụ kiểm tra và mô hình dữ liệu.
- `cleaned_orders_audit.csv` vẫn thiếu `customer_rating` 63% giống file raw, vì nhóm giữ nguyên thông tin khách chưa đánh giá và xử lý bằng cột phụ thay vì điền giả.
- Các cột kiểm tra trong orders đều đạt True, cho thấy công thức tính tiền không bị sai sau xử lý.

---

# 4. Nhóm file báo cáo kiểm tra `reports/`

## 4.1. `reports/kpi_snapshot.csv`

### Vai trò

File này lưu nhanh các KPI tổng quan của dự án sau khi xử lý dữ liệu.

### Nội dung chính

| KPI | Giá trị |
|---|---:|
| `total_orders` | 25,000 |
| `total_customers` | 8,000 |
| `total_revenue_usd` | 3,136,404.66 |
| `avg_order_value_usd` | 125.46 |
| `returned_orders` | 2,020 |
| `return_rate_pct` | 8.08 |
| `missing_rating_orders` | 15,749 |
| `missing_rating_pct` | 63.00 |
| `date_min` | 2020-01-01 |
| `date_max` | 2026-03-30 |

### Điểm cần chú ý

- File này rất phù hợp để đối chiếu số trên Power BI. Nếu dashboard tổng quan lệch quá xa các số này thì cần kiểm tra lại relationship, filter hoặc DAX measure.

---

## 4.2. `reports/data_quality_summary.csv`

### Vai trò

File này tổng hợp chất lượng dữ liệu theo từng dataset: số dòng, số cột, dòng trùng lặp và tổng missing value.

### Kết quả chính

- Không có dòng trùng lặp trong các dataset được kiểm tra.
- Missing value chỉ tập trung ở `customer_rating` của orders/fact_orders.
- Các bảng dimension chính không có missing value.

### Điểm cần chú ý

- Đây là bằng chứng tốt để đưa vào phần làm sạch dữ liệu trong báo cáo.

---

## 4.3. `reports/missing_values_report.csv`

### Vai trò

File này liệt kê cụ thể cột nào bị thiếu dữ liệu.

### Kết quả chính

| Dataset | Cột thiếu | Số lượng thiếu | Tỷ lệ |
|---|---|---:|---:|
| `orders_raw` | `customer_rating` | 15,749 | 63.00% |
| `fact_orders` | `customer_rating` | 15,749 | 63.00% |

### Cách giải thích

Thiếu rating là dữ liệu thiếu có ý nghĩa nghiệp vụ, vì khách hàng không bắt buộc phải đánh giá sau khi mua. Nhóm không điền trung bình vào rating vì làm vậy có thể làm sai phân tích đánh giá. Thay vào đó nhóm tạo cột `has_rating` và `rating_status`.

---

## 4.4. `reports/business_rule_checks.csv`

### Vai trò

File này kiểm tra các quy tắc nghiệp vụ và tính đúng của dữ liệu sau xử lý.

### Các kiểm tra đã đạt

| Kiểm tra | Kết quả | Ý nghĩa |
|---|---|---|
| `orders.order_id_unique` | True | Mã đơn hàng không bị trùng. |
| `customers.customer_id_unique` | True | Mã khách hàng không bị trùng. |
| `orders.subtotal_formula` | True | Công thức tiền hàng đúng. |
| `orders.total_amount_formula` | True | Công thức tổng tiền đúng. |
| `orders.customer_fk_in_customers` | True | Khách hàng trong đơn hàng đều có trong bảng khách hàng. |
| `orders.product_fk_in_products` | True | Sản phẩm trong đơn hàng đều có trong bảng sản phẩm. |
| `orders.rating_missing_is_expected` | True | Thiếu rating là tình huống được ghi nhận và xử lý. |

### Điểm cần chú ý

- Dòng `orders.rating_missing_is_expected` có `failed_rows = 15749`, nhưng không nên hiểu là lỗi thất bại nghiêm trọng. Nó cho biết có 15,749 dòng thiếu rating và điều này đã được đánh dấu là tình huống dự kiến/có xử lý.

---

## 4.5. `reports/data_file_profile.json`

### Vai trò

Đây là file Tít vừa tạo để hỗ trợ kiểm tra nhanh profile của từng file CSV: số dòng, số cột, danh sách cột, missing value, một vài dòng mẫu và thống kê cơ bản.

### Điểm cần chú ý

- File này chủ yếu phục vụ kiểm tra kỹ thuật, không nhất thiết đưa vào báo cáo chính.
- Nếu cần rà lại một cột nào đó, có thể mở file này để xem min/max, số giá trị duy nhất và tỷ lệ thiếu.

---

# 5. Những điểm bất thường quan trọng nhất cần nhớ khi bảo vệ

## 5.1. Thiếu đánh giá khách hàng 63%

**Hiện tượng:** `customer_rating` thiếu 15,749/25,000 đơn hàng.

**Giải thích:** Không phải khách nào mua hàng cũng để lại đánh giá. Đây là missing value có ý nghĩa nghiệp vụ.

**Cách xử lý:** Không xóa, không điền trung bình. Tạo `has_rating` và `rating_status` để phân tích riêng đơn có đánh giá và chưa đánh giá.

## 5.2. `dim_date` bắt đầu từ 2011

**Hiện tượng:** `dim_date` có ngày từ 2011, trong khi đơn hàng chỉ từ 2020.

**Giải thích:** Bảng ngày được tạo từ cả ngày đặt hàng, ngày giao hàng và ngày đăng ký khách hàng. Vì khách hàng có ngày đăng ký từ 2011 nên bảng ngày bắt đầu từ 2011.

**Cách xử lý khi làm dashboard:** Với dashboard doanh thu, lọc năm 2020-2026 hoặc dùng quan hệ theo `order_date_key` để doanh thu chỉ xuất hiện trong giai đoạn có đơn hàng.

## 5.3. Năm 2026 chưa đủ dữ liệu

**Hiện tượng:** Dữ liệu đơn hàng chỉ đến 2026-03-30.

**Giải thích:** Năm 2026 mới có dữ liệu khoảng 3 tháng đầu năm.

**Cách trình bày:** Khi so sánh theo năm, cần chú thích 2026 là năm chưa đầy đủ, tránh kết luận doanh thu giảm mạnh.

## 5.4. `monthly_revenue.csv` có `return_rate` toàn 0

**Hiện tượng:** File tổng hợp tháng có `return_rate = 0.0` cho tất cả 75 tháng, trong khi bảng đơn hàng có 2,020 đơn hoàn trả.

**Giải thích:** Đây có thể là file tổng hợp thô ban đầu chưa cập nhật đúng logic tính hoàn trả.

**Cách xử lý:** Khi làm dashboard, không dùng `return_rate` từ `monthly_revenue.csv`; nên tính từ `fact_orders[returned]` hoặc `fact_orders[is_returned_order]`.

## 5.5. Có khách hàng chưa phát sinh đơn hàng

**Hiện tượng:** `dim_customers` có 8,000 khách, nhưng `fact_orders` chỉ có 7,663 khách có đơn hàng.

**Giải thích:** Có khách đăng ký tài khoản nhưng chưa mua hàng hoặc chưa mua trong giai đoạn dữ liệu đơn hàng.

**Cách xử lý:** Nếu KPI cần “khách hàng có mua hàng” thì đếm `DISTINCTCOUNT(fact_orders[customer_id])`. Nếu KPI cần “tổng khách hàng trong hệ thống” thì đếm `DISTINCTCOUNT(dim_customers[customer_id])`.

---

# 6. Gợi ý dùng file trong báo cáo và dashboard

| Nhu cầu | Nên dùng file/bảng |
|---|---|
| Dashboard Power BI chính | `fact_orders`, `dim_customers`, `dim_products`, `dim_date`, `dim_payment`, `dim_device` |
| Đối chiếu KPI tổng quan | `reports/kpi_snapshot.csv` |
| Viết phần làm sạch dữ liệu | `reports/data_quality_summary.csv`, `reports/missing_values_report.csv`, `reports/business_rule_checks.csv` |
| Giải thích dữ liệu ban đầu | `data/raw/orders.csv`, `data/raw/customers.csv`, `data/raw/product_summary.csv`, `data/raw/monthly_revenue.csv` |
| Chứng minh quá trình xử lý | `cleaned_orders_audit.csv`, `cleaned_customers_audit.csv`, `cleaned_products_audit.csv` |
| Làm phân tích sản phẩm | `dim_products`, `fact_orders` |
| Làm phân tích khách hàng | `dim_customers`, `fact_orders` |
| Làm phân tích hành vi mua hàng | `fact_orders`, `dim_device`, `dim_payment` |

---

# 7. Câu trả lời mẫu khi giáo viên hỏi

## Hỏi: Vì sao không xóa các dòng thiếu rating?

Trả lời:

> Dạ vì `customer_rating` là đánh giá sau khi mua, không phải khách hàng nào cũng để lại đánh giá. Nếu xóa các dòng thiếu rating thì nhóm sẽ mất 15,749 đơn hàng, ảnh hưởng lớn đến doanh thu và số đơn. Vì vậy nhóm giữ lại dữ liệu đơn hàng, đồng thời tạo thêm cột `has_rating` và `rating_status` để phân biệt đơn có đánh giá và chưa đánh giá.

## Hỏi: Vì sao bảng ngày có từ năm 2011?

Trả lời:

> Dạ bảng `dim_date` được tạo để bao phủ cả ngày đặt hàng, ngày giao hàng và ngày đăng ký khách hàng. Trong dữ liệu khách hàng có ngày đăng ký từ năm 2011 nên bảng ngày bắt đầu từ năm 2011. Tuy nhiên khi phân tích doanh thu, nhóm dùng ngày đặt hàng nên doanh thu chỉ phát sinh từ 2020 đến 2026.

## Hỏi: Vì sao năm 2026 thấp hơn các năm khác?

Trả lời:

> Dạ dữ liệu năm 2026 hiện chỉ có đến ngày 30/03/2026, tức chưa đủ cả năm. Vì vậy khi so sánh doanh thu theo năm, nhóm có ghi chú rằng 2026 là dữ liệu chưa đầy đủ, không kết luận trực tiếp là doanh thu giảm.

## Hỏi: File nào là file chính để làm Power BI?

Trả lời:

> Dạ nhóm dùng mô hình Star Schema. Bảng chính là `fact_orders`, liên kết với các bảng dimension gồm `dim_customers`, `dim_products`, `dim_date`, `dim_payment` và `dim_device`. Các file raw dùng để giải thích nguồn dữ liệu ban đầu, còn các file report dùng để kiểm tra chất lượng và đối chiếu KPI.

## Hỏi: File `monthly_revenue.csv` có dùng cho dashboard chính không?

Trả lời:

> Dạ file này là bảng tổng hợp tháng ban đầu, có thể dùng tham khảo nhanh. Tuy nhiên dashboard chính nên tính trực tiếp từ `fact_orders` vì bảng fact chi tiết hơn và có thể lọc theo khách hàng, sản phẩm, thanh toán, thiết bị. Ngoài ra `return_rate` trong `monthly_revenue.csv` đang toàn 0 nên nhóm không dùng cột này để tính tỷ lệ hoàn trả chính.
