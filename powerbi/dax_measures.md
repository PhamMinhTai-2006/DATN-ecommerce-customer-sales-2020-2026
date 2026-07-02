# DAX Measures cho Power BI

Tạo một bảng measure riêng tên `Measures`, sau đó tạo các measure dưới đây.

## KPI tổng quan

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

## Đơn hàng và hoàn trả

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

## Đánh giá khách hàng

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

## Khách hàng quay lại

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

## Tăng trưởng theo năm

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

## Gợi ý format

| Measure | Format |
|---|---|
| Total Revenue | Currency / USD |
| Average Order Value | Currency / USD |
| Return Rate | Percentage |
| Rating Coverage | Percentage |
| Repeat Order Rate | Percentage |
| Revenue YoY % | Percentage |
| Average Delivery Days | Decimal number |
| Average Rating | Decimal number |
