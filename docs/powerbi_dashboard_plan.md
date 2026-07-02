# Kế hoạch xây dựng Dashboard Power BI

## 1. Mục tiêu dashboard

Dashboard Power BI dùng để trực quan hóa dữ liệu thương mại điện tử đã được làm sạch và lưu trữ theo mô hình Star Schema. Mục tiêu chính là giúp người xem trả lời các câu hỏi:

1. Doanh thu và số lượng đơn hàng thay đổi như thế nào theo thời gian?
2. Nhóm khách hàng nào tạo ra nhiều doanh thu nhất?
3. Danh mục/sản phẩm nào bán tốt và có tỷ lệ hoàn trả cao?
4. Thiết bị và phương thức thanh toán nào được sử dụng nhiều?
5. Tỷ lệ hoàn trả và đánh giá khách hàng có vấn đề gì cần chú ý?

## 2. Nguồn dữ liệu dùng cho Power BI

Có 2 cách kết nối được chấp nhận:

### Cách khuyến nghị: kết nối SQL Server

Power BI kết nối trực tiếp tới database:

```text
Server: MINH\MINHTAI_SQL_DEV
Database: DATN_Ecommerce
```

Các bảng cần load:

- `fact_orders`
- `dim_customers`
- `dim_products`
- `dim_date`
- `dim_payment`
- `dim_device`

### Cách dự phòng: import CSV đã xử lý

Nếu máy khác không kết nối được SQL Server, có thể import các file trong:

```text
data/processed/
```

Các file cần import:

- `fact_orders.csv`
- `dim_customers.csv`
- `dim_products.csv`
- `dim_date.csv`
- `dim_payment.csv`
- `dim_device.csv`

## 3. Relationship trong Power BI

Thiết lập quan hệ theo mô hình Star Schema:

| Bảng chính | Cột | Bảng phụ | Cột | Kiểu quan hệ |
|---|---|---|---|---|
| `fact_orders` | `customer_id` | `dim_customers` | `customer_id` | Many-to-one |
| `fact_orders` | `product_key` | `dim_products` | `product_key` | Many-to-one |
| `fact_orders` | `order_date_key` | `dim_date` | `date_key` | Many-to-one |
| `fact_orders` | `payment_key` | `dim_payment` | `payment_key` | Many-to-one |
| `fact_orders` | `device_key` | `dim_device` | `device_key` | Many-to-one |

Khuyến nghị:

- Cross filter direction: `Single`.
- Bảng `fact_orders` nằm ở giữa.
- Các bảng dimension đặt xung quanh.
- Đánh dấu `dim_date` là Date table nếu dùng cột ngày `date`.

## 4. Measures DAX đề xuất

Tạo bảng riêng tên `Measures` trong Power BI rồi thêm các measure sau.

```DAX
Total Revenue =
SUM(fact_orders[total_amount_usd])
```

```DAX
Total Orders =
DISTINCTCOUNT(fact_orders[order_id])
```

```DAX
Total Customers =
DISTINCTCOUNT(fact_orders[customer_id])
```

```DAX
Average Order Value =
DIVIDE([Total Revenue], [Total Orders])
```

```DAX
Returned Orders =
CALCULATE(
    [Total Orders],
    fact_orders[returned] = 1
)
```

```DAX
Return Rate =
DIVIDE([Returned Orders], [Total Orders])
```

```DAX
Delivered Orders =
CALCULATE(
    [Total Orders],
    fact_orders[is_delivered] = 1
)
```

```DAX
Cancelled Orders =
CALCULATE(
    [Total Orders],
    fact_orders[is_cancelled] = 1
)
```

```DAX
Average Delivery Days =
AVERAGE(fact_orders[delivery_days])
```

```DAX
Rated Orders =
CALCULATE(
    [Total Orders],
    fact_orders[has_rating] = 1
)
```

```DAX
Rating Coverage =
DIVIDE([Rated Orders], [Total Orders])
```

```DAX
Average Rating =
AVERAGE(fact_orders[customer_rating])
```

```DAX
Repeat Customer Orders =
CALCULATE(
    [Total Orders],
    fact_orders[is_repeat_customer] = 1
)
```

```DAX
Repeat Order Rate =
DIVIDE([Repeat Customer Orders], [Total Orders])
```

```DAX
Revenue YoY % =
VAR CurrentRevenue = [Total Revenue]
VAR PreviousRevenue =
    CALCULATE(
        [Total Revenue],
        SAMEPERIODLASTYEAR(dim_date[date])
    )
RETURN
DIVIDE(CurrentRevenue - PreviousRevenue, PreviousRevenue)
```

## 5. Dashboard page 1: Tổng quan kinh doanh

### Mục tiêu

Cho người xem biết nhanh tình hình tổng thể của hệ thống bán hàng TMĐT.

### Visual đề xuất

| Khu vực | Visual | Trường dữ liệu |
|---|---|---|
| KPI cards | Card | Total Revenue, Total Orders, Total Customers, Average Order Value |
| Xu hướng doanh thu | Line chart | `dim_date[year_month]`, Total Revenue |
| Doanh thu theo năm | Clustered column chart | `dim_date[year]`, Total Revenue |
| Trạng thái đơn hàng | Donut chart | `fact_orders[order_status]`, Total Orders |
| Bộ lọc | Slicer | Year, Country, Category, Membership Tier |

### Thông điệp phân tích

- Dự án ghi nhận **25,000 đơn hàng** trong giai đoạn **2020-01-01 đến 2026-03-30**.
- Tổng doanh thu đạt **3,136,404.66 USD**.
- Giá trị đơn hàng trung bình khoảng **125.46 USD**.
- Tỷ lệ hoàn trả ở mức **8.08%**.

## 6. Dashboard page 2: Phân tích khách hàng

### Mục tiêu

Phân tích nhóm khách hàng theo quốc gia, độ tuổi, giới tính, hạng thành viên và trạng thái churn.

### Visual đề xuất

| Visual | Trường dữ liệu |
|---|---|
| Bar chart doanh thu theo quốc gia | `dim_customers[country]`, Total Revenue |
| Bar chart doanh thu theo age group | `dim_customers[age_group]`, Total Revenue |
| Stacked column theo membership tier | `dim_customers[membership_tier]`, Total Orders, Total Revenue |
| Donut chart churn status | `dim_customers[customer_status]`, Total Customers |
| Matrix khách hàng | country, membership_tier, Total Orders, Total Revenue, Average Order Value |

### Thông điệp phân tích

Dashboard này giúp xác định nhóm khách hàng có giá trị cao, nhóm có nguy cơ rời bỏ và các phân khúc nên ưu tiên chăm sóc.

## 7. Dashboard page 3: Sản phẩm và hoàn trả

### Mục tiêu

Theo dõi hiệu quả danh mục/sản phẩm và phát hiện nhóm có tỷ lệ hoàn trả cao.

### Visual đề xuất

| Visual | Trường dữ liệu |
|---|---|
| Bar chart doanh thu theo category | `dim_products[category]`, Total Revenue |
| Top sản phẩm theo doanh thu | `dim_products[product_name]`, Total Revenue |
| Bar chart return rate theo category | `dim_products[category]`, Return Rate |
| Scatter chart | avg_price, avg_rating, Total Revenue hoặc Total Orders |
| Table chi tiết sản phẩm | product_name, category, Total Revenue, Total Orders, Return Rate, Average Rating |

### Thông điệp phân tích

Trang này giúp doanh nghiệp biết sản phẩm nào tạo doanh thu tốt, sản phẩm nào cần kiểm tra do tỷ lệ hoàn trả cao hoặc điểm đánh giá thấp.

## 8. Dashboard page 4: Hành vi mua hàng

### Mục tiêu

Phân tích cách khách hàng mua hàng theo thiết bị, thanh toán, thời lượng phiên và số trang đã xem trước khi mua.

### Visual đề xuất

| Visual | Trường dữ liệu |
|---|---|
| Donut thiết bị | `dim_device[device_type]`, Total Orders |
| Bar chart phương thức thanh toán | `dim_payment[payment_method]`, Total Revenue |
| Histogram/Column session duration | `fact_orders[session_duration_minutes]`, Total Orders |
| Column pages viewed | `fact_orders[pages_viewed_before_purchase]`, Total Orders |
| Bar chart rating status | `fact_orders[rating_status]`, Total Orders |

### Thông điệp phân tích

Trang này giải thích hành vi mua hàng và hỗ trợ tối ưu trải nghiệm người dùng trên từng thiết bị/phương thức thanh toán.

## 9. Bookmark và điều hướng

Nên tạo các nút điều hướng:

- `Tổng quan`
- `Khách hàng`
- `Sản phẩm`
- `Hành vi`

Có thể dùng bookmark để tạo 2 chế độ xem:

1. `Executive View`: chỉ KPI và biểu đồ tổng quan.
2. `Detail View`: thêm bảng chi tiết để phân tích sâu.

## 10. Yêu cầu ảnh chụp minh chứng

Khi làm Power BI, nên chụp lại các ảnh sau để đưa vào báo cáo/slide:

1. Màn hình Power BI đã load đủ 6 bảng.
2. Màn hình Model View có relationship Star Schema.
3. Page Dashboard Tổng quan.
4. Page Dashboard Khách hàng.
5. Page Dashboard Sản phẩm.
6. Page Dashboard Hành vi mua hàng.
7. Màn hình DAX measures.

## 11. Cách trình bày trong báo cáo

Có thể viết:

> Sau khi dữ liệu được làm sạch bằng Python và lưu trữ trong SQL Server, nhóm kết nối Power BI tới database `DATN_Ecommerce`. Mô hình dữ liệu được thiết lập theo dạng Star Schema với bảng trung tâm `fact_orders` liên kết tới các bảng chiều khách hàng, sản phẩm, ngày tháng, phương thức thanh toán và thiết bị. Trên Power BI, nhóm xây dựng các measure DAX như Total Revenue, Total Orders, Average Order Value, Return Rate và Rating Coverage để phục vụ phân tích. Dashboard được chia thành các trang Tổng quan, Khách hàng, Sản phẩm và Hành vi mua hàng.
