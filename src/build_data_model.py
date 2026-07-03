"""
Build cleaned data model for DATN project:
Hành vi khách hàng và doanh số bán hàng trong thương mại điện tử giai đoạn 2020-2026.

Pipeline purpose:
1. Read raw CSV files from data/raw.
2. Clean and standardize data using Python only.
3. Validate data quality and business rules.
4. Build star-schema tables for Power BI:
   - fact_orders.csv
   - dim_customers.csv
   - dim_products.csv
   - dim_date.csv
   - dim_payment.csv
   - dim_device.csv
5. Export data quality reports to reports/.
"""
from __future__ import annotations

from pathlib import Path

import pandas as pd
import numpy as np
from pandas.api.types import is_object_dtype, is_string_dtype

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
PROCESSED = ROOT / "data" / "processed"
REPORTS = ROOT / "reports"

PROCESSED.mkdir(parents=True, exist_ok=True)
REPORTS.mkdir(parents=True, exist_ok=True)


def read_raw() -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    orders = pd.read_csv(RAW / "orders.csv")
    customers = pd.read_csv(RAW / "customers.csv")
    products = pd.read_csv(RAW / "product_summary.csv")
    monthly = pd.read_csv(RAW / "monthly_revenue.csv")
    return orders, customers, products, monthly


def standardize_text(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    text_cols = [
        col
        for col in df.columns
        if is_object_dtype(df[col]) or is_string_dtype(df[col])
    ]
    for col in text_cols:
        df[col] = df[col].astype("string").str.strip()
        df[col] = df[col].replace({"": pd.NA, "nan": pd.NA, "None": pd.NA})
    return df


def clean_orders(orders: pd.DataFrame) -> pd.DataFrame:
    orders = standardize_text(orders)

    date_cols = ["order_date", "delivery_date"]
    for col in date_cols:
        orders[col] = pd.to_datetime(orders[col], errors="coerce")

    int_cols = [
        "year", "month", "quantity", "tax_pct", "delivery_days", "returned",
        "pages_viewed_before_purchase", "is_repeat_customer",
    ]
    for col in int_cols:
        orders[col] = pd.to_numeric(orders[col], errors="coerce").astype("Int64")

    money_cols = [
        "unit_price_usd", "subtotal_usd", "discount_pct", "discount_amount_usd",
        "shipping_fee_usd", "tax_amount_usd", "total_amount_usd",
        "customer_rating", "session_duration_minutes",
    ]
    for col in money_cols:
        orders[col] = pd.to_numeric(orders[col], errors="coerce")

    # Derived audit columns - do not overwrite original money fields.
    orders["calculated_subtotal_usd"] = (orders["unit_price_usd"] * orders["quantity"]).round(2)
    orders["subtotal_check"] = np.isclose(
        orders["subtotal_usd"], orders["calculated_subtotal_usd"], atol=0.02
    )
    orders["calculated_total_amount_usd"] = (
        orders["subtotal_usd"]
        - orders["discount_amount_usd"]
        + orders["shipping_fee_usd"]
        + orders["tax_amount_usd"]
    ).round(2)
    orders["total_amount_check"] = np.isclose(
        orders["total_amount_usd"], orders["calculated_total_amount_usd"], atol=0.02
    )

    orders["has_rating"] = orders["customer_rating"].notna().astype(int)
    orders["rating_status"] = np.where(orders["has_rating"].eq(1), "Rated", "Not rated")

    orders["order_year_month"] = orders["order_date"].dt.to_period("M").astype(str)
    orders["order_date_key"] = orders["order_date"].dt.strftime("%Y%m%d").astype("Int64")

    # Normalize status flags.
    orders["is_delivered"] = orders["order_status"].eq("Delivered").astype(int)
    orders["is_cancelled"] = orders["order_status"].eq("Cancelled").astype(int)
    orders["is_processing"] = orders["order_status"].eq("Processing").astype(int)
    orders["is_returned_order"] = orders["returned"].fillna(0).astype(int)

    return orders


def clean_customers(customers: pd.DataFrame) -> pd.DataFrame:
    customers = standardize_text(customers)
    customers["registration_date"] = pd.to_datetime(customers["registration_date"], errors="coerce")
    customers["registration_date_key"] = customers["registration_date"].dt.strftime("%Y%m%d").astype("Int64")

    int_cols = [
        "age", "total_orders", "days_since_last_purchase", "reviews_given",
        "returns_made", "wishlist_items", "newsletter_subscribed", "churned",
    ]
    for col in int_cols:
        customers[col] = pd.to_numeric(customers[col], errors="coerce").astype("Int64")

    float_cols = ["total_spend_usd", "avg_order_value_usd", "avg_review_score"]
    for col in float_cols:
        customers[col] = pd.to_numeric(customers[col], errors="coerce")

    bins = [0, 24, 34, 44, 54, 64, 120]
    labels = ["18-24", "25-34", "35-44", "45-54", "55-64", "65+"]
    customers["age_group"] = pd.cut(customers["age"], bins=bins, labels=labels, include_lowest=True)

    spend_bins = [-0.01, 500, 1500, 3000, np.inf]
    spend_labels = ["Low", "Medium", "High", "VIP"]
    customers["spend_segment"] = pd.cut(
        customers["total_spend_usd"], bins=spend_bins, labels=spend_labels
    )
    customers["customer_status"] = np.where(customers["churned"].eq(1), "Churned", "Active")
    return customers


def clean_products(products: pd.DataFrame) -> pd.DataFrame:
    products = standardize_text(products)
    numeric_cols = [
        "total_orders", "total_revenue_usd", "avg_price", "avg_rating",
        "return_rate", "avg_discount_pct", "avg_delivery_days",
    ]
    for col in numeric_cols:
        products[col] = pd.to_numeric(products[col], errors="coerce")
    products["product_key"] = range(1, len(products) + 1)
    return products


def build_dimensions(orders: pd.DataFrame, customers: pd.DataFrame, products: pd.DataFrame):
    dim_customers = customers[[
        "customer_id", "country", "age", "age_group", "gender", "membership_tier",
        "registration_date", "registration_date_key", "preferred_category", "preferred_device",
        "preferred_payment_method", "acquisition_channel", "newsletter_subscribed",
        "churned", "customer_status", "spend_segment",
    ]].drop_duplicates("customer_id")

    dim_products = products[[
        "product_key", "category", "product_name", "avg_price", "avg_rating",
        "return_rate", "avg_discount_pct", "avg_delivery_days",
    ]].drop_duplicates("product_name")

    min_date = min(orders["order_date"].min(), customers["registration_date"].min())
    max_date = max(orders["delivery_date"].max(), customers["registration_date"].max())
    dates = pd.date_range(min_date, max_date, freq="D")
    dim_date = pd.DataFrame({"date": dates})
    dim_date["date_key"] = dim_date["date"].dt.strftime("%Y%m%d").astype(int)
    dim_date["year"] = dim_date["date"].dt.year
    dim_date["quarter"] = "Q" + dim_date["date"].dt.quarter.astype(str)
    dim_date["month"] = dim_date["date"].dt.month
    dim_date["month_name"] = dim_date["date"].dt.month_name()
    dim_date["year_month"] = dim_date["date"].dt.to_period("M").astype(str)
    dim_date["day_of_week"] = dim_date["date"].dt.day_name()
    dim_date["day"] = dim_date["date"].dt.day

    dim_payment = pd.DataFrame({"payment_method": sorted(orders["payment_method"].dropna().unique())})
    dim_payment.insert(0, "payment_key", range(1, len(dim_payment) + 1))

    dim_device = pd.DataFrame({"device_used": sorted(orders["device_used"].dropna().unique())})
    dim_device.insert(0, "device_key", range(1, len(dim_device) + 1))

    return dim_customers, dim_products, dim_date, dim_payment, dim_device


def build_fact_orders(orders: pd.DataFrame, dim_products: pd.DataFrame, dim_payment: pd.DataFrame, dim_device: pd.DataFrame) -> pd.DataFrame:
    fact = orders.merge(dim_products[["product_key", "product_name"]], on="product_name", how="left")
    fact = fact.merge(dim_payment, on="payment_method", how="left")
    fact = fact.merge(dim_device, on="device_used", how="left")

    cols = [
        "order_id", "customer_id", "product_key", "order_date_key", "order_date",
        "quantity", "unit_price_usd", "subtotal_usd", "discount_pct",
        "discount_amount_usd", "shipping_fee_usd", "tax_pct", "tax_amount_usd",
        "total_amount_usd", "payment_key", "device_key", "delivery_days",
        "delivery_date", "order_status", "returned", "is_delivered", "is_cancelled",
        "is_processing", "is_returned_order", "customer_rating", "has_rating",
        "rating_status", "session_duration_minutes", "pages_viewed_before_purchase",
        "is_repeat_customer", "subtotal_check", "total_amount_check",
    ]
    return fact[cols]


def quality_report(raw_orders, raw_customers, raw_products, raw_monthly, clean_orders_df, fact_orders, dim_customers, dim_products):
    datasets = {
        "orders_raw": raw_orders,
        "customers_raw": raw_customers,
        "product_summary_raw": raw_products,
        "monthly_revenue_raw": raw_monthly,
        "fact_orders": fact_orders,
        "dim_customers": dim_customers,
        "dim_products": dim_products,
    }

    summary_rows = []
    for name, df in datasets.items():
        summary_rows.append({
            "dataset": name,
            "rows": len(df),
            "columns": len(df.columns),
            "duplicate_rows": int(df.duplicated().sum()),
            "total_missing_values": int(df.isna().sum().sum()),
        })
    pd.DataFrame(summary_rows).to_csv(REPORTS / "data_quality_summary.csv", index=False)

    missing_rows = []
    for name, df in datasets.items():
        for col in df.columns:
            miss = int(df[col].isna().sum())
            if miss:
                missing_rows.append({
                    "dataset": name,
                    "column": col,
                    "missing_count": miss,
                    "missing_pct": round(miss / len(df) * 100, 2),
                })
    pd.DataFrame(missing_rows).to_csv(REPORTS / "missing_values_report.csv", index=False)

    checks = [
        {"check_name": "orders.order_id_unique", "result": raw_orders["order_id"].is_unique, "failed_rows": int(raw_orders["order_id"].duplicated().sum())},
        {"check_name": "customers.customer_id_unique", "result": raw_customers["customer_id"].is_unique, "failed_rows": int(raw_customers["customer_id"].duplicated().sum())},
        {"check_name": "orders.subtotal_formula", "result": bool(clean_orders_df["subtotal_check"].all()), "failed_rows": int((~clean_orders_df["subtotal_check"]).sum())},
        {"check_name": "orders.total_amount_formula", "result": bool(clean_orders_df["total_amount_check"].all()), "failed_rows": int((~clean_orders_df["total_amount_check"]).sum())},
        {"check_name": "orders.customer_fk_in_customers", "result": bool(clean_orders_df["customer_id"].isin(raw_customers["customer_id"]).all()), "failed_rows": int((~clean_orders_df["customer_id"].isin(raw_customers["customer_id"])).sum())},
        {"check_name": "orders.product_fk_in_products", "result": bool(clean_orders_df["product_name"].isin(raw_products["product_name"]).all()), "failed_rows": int((~clean_orders_df["product_name"].isin(raw_products["product_name"])).sum())},
        {"check_name": "orders.rating_missing_is_expected", "result": True, "failed_rows": int(clean_orders_df["customer_rating"].isna().sum())},
    ]
    pd.DataFrame(checks).to_csv(REPORTS / "business_rule_checks.csv", index=False)

    # KPI snapshot for report/demo.
    kpi = pd.DataFrame([{
        "total_orders": len(clean_orders_df),
        "total_customers": raw_customers["customer_id"].nunique(),
        "total_revenue_usd": round(clean_orders_df["total_amount_usd"].sum(), 2),
        "avg_order_value_usd": round(clean_orders_df["total_amount_usd"].mean(), 2),
        "returned_orders": int(clean_orders_df["returned"].sum()),
        "return_rate_pct": round(clean_orders_df["returned"].mean() * 100, 2),
        "missing_rating_orders": int(clean_orders_df["customer_rating"].isna().sum()),
        "missing_rating_pct": round(clean_orders_df["customer_rating"].isna().mean() * 100, 2),
        "date_min": str(clean_orders_df["order_date"].min().date()),
        "date_max": str(clean_orders_df["order_date"].max().date()),
    }])
    kpi.to_csv(REPORTS / "kpi_snapshot.csv", index=False)


def main() -> None:
    raw_orders, raw_customers, raw_products, raw_monthly = read_raw()
    orders = clean_orders(raw_orders)
    customers = clean_customers(raw_customers)
    products = clean_products(raw_products)

    dim_customers, dim_products, dim_date, dim_payment, dim_device = build_dimensions(orders, customers, products)
    fact_orders = build_fact_orders(orders, dim_products, dim_payment, dim_device)

    fact_orders.to_csv(PROCESSED / "fact_orders.csv", index=False)
    dim_customers.to_csv(PROCESSED / "dim_customers.csv", index=False)
    dim_products.to_csv(PROCESSED / "dim_products.csv", index=False)
    dim_date.to_csv(PROCESSED / "dim_date.csv", index=False)
    dim_payment.to_csv(PROCESSED / "dim_payment.csv", index=False)
    dim_device.to_csv(PROCESSED / "dim_device.csv", index=False)

    # Keep cleaned detailed orders for audit, including check columns and original text attributes.
    orders.to_csv(PROCESSED / "cleaned_orders_audit.csv", index=False)
    customers.to_csv(PROCESSED / "cleaned_customers_audit.csv", index=False)
    products.to_csv(PROCESSED / "cleaned_products_audit.csv", index=False)

    quality_report(raw_orders, raw_customers, raw_products, raw_monthly, orders, fact_orders, dim_customers, dim_products)

    print("Pipeline completed")
    print(f"Processed tables: {PROCESSED}")
    print(f"Reports: {REPORTS}")
    print(f"fact_orders rows: {len(fact_orders):,}")
    print(f"dim_customers rows: {len(dim_customers):,}")
    print(f"dim_products rows: {len(dim_products):,}")
    print(f"dim_date rows: {len(dim_date):,}")


if __name__ == "__main__":
    main()
