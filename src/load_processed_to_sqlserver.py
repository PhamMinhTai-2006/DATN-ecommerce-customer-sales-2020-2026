"""
Load processed DATN CSV files into SQL Server.

This script is the easiest import path when the SSMS Import Wizard has driver/auth issues.
It reads CSV files from data/processed and inserts them into the existing SQL Server tables.

Prerequisites:
- SQL Server database/tables already created using sql/sqlserver/*.sql
- ODBC Driver 17 or 18 for SQL Server installed

Run:
    uv run --with pandas --with pyodbc python src/load_processed_to_sqlserver.py
"""
from __future__ import annotations

from pathlib import Path
import sys

import pandas as pd
import pyodbc

ROOT = Path(__file__).resolve().parents[1]
PROCESSED = ROOT / "data" / "processed"
SERVER = r"MINH\MINHTAI_SQL_DEV"
DATABASE = "DATN_Ecommerce"

TABLE_ORDER = [
    "dim_customers",
    "dim_products",
    "dim_date",
    "dim_payment",
    "dim_device",
    "fact_orders",
]

DATE_COLUMNS = {
    "dim_customers": ["registration_date"],
    "dim_date": ["date"],
    "fact_orders": ["order_date", "delivery_date"],
}

BOOL_COLUMNS = {
    "dim_customers": ["newsletter_subscribed", "churned"],
    "fact_orders": [
        "returned",
        "is_delivered",
        "is_cancelled",
        "is_processing",
        "is_returned_order",
        "has_rating",
        "is_repeat_customer",
        "subtotal_check",
        "total_amount_check",
    ],
}


def choose_driver() -> str:
    drivers = pyodbc.drivers()
    for driver in ["ODBC Driver 18 for SQL Server", "ODBC Driver 17 for SQL Server", "SQL Server Native Client 11.0", "SQL Server"]:
        if driver in drivers:
            return driver
    raise RuntimeError(f"No SQL Server ODBC driver found. Installed drivers: {drivers}")


def connect() -> pyodbc.Connection:
    driver = choose_driver()
    encrypt = "TrustServerCertificate=yes;" if "ODBC Driver 18" in driver else ""
    conn_str = (
        f"DRIVER={{{driver}}};"
        f"SERVER={SERVER};"
        f"DATABASE={DATABASE};"
        "Trusted_Connection=yes;"
        f"{encrypt}"
    )
    print(f"Connecting to {SERVER}/{DATABASE} using {driver}...")
    return pyodbc.connect(conn_str)


def normalize_dataframe(table: str, df: pd.DataFrame) -> pd.DataFrame:
    for col in DATE_COLUMNS.get(table, []):
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors="coerce").dt.date

    for col in BOOL_COLUMNS.get(table, []):
        if col in df.columns:
            df[col] = df[col].map({True: 1, False: 0, "True": 1, "False": 0, "true": 1, "false": 0, 1: 1, 0: 0})

    # Convert pandas missing values to Python None for pyodbc.
    return df.astype(object).where(pd.notna(df), None)


def clear_tables(conn: pyodbc.Connection) -> None:
    cursor = conn.cursor()
    print("Clearing existing rows...")
    cursor.execute("DELETE FROM dbo.fact_orders")
    cursor.execute("DELETE FROM dbo.dim_device")
    cursor.execute("DELETE FROM dbo.dim_payment")
    cursor.execute("DELETE FROM dbo.dim_date")
    cursor.execute("DELETE FROM dbo.dim_products")
    cursor.execute("DELETE FROM dbo.dim_customers")
    conn.commit()


def load_table(conn: pyodbc.Connection, table: str) -> int:
    csv_path = PROCESSED / f"{table}.csv"
    if not csv_path.exists():
        raise FileNotFoundError(csv_path)

    df = pd.read_csv(csv_path)
    df = normalize_dataframe(table, df)

    columns = list(df.columns)
    placeholders = ", ".join("?" for _ in columns)
    col_sql = ", ".join(f"[{col}]" for col in columns)
    sql = f"INSERT INTO dbo.{table} ({col_sql}) VALUES ({placeholders})"

    rows = [tuple(row) for row in df.itertuples(index=False, name=None)]
    cursor = conn.cursor()
    cursor.fast_executemany = True
    print(f"Loading {table}: {len(rows):,} rows from {csv_path.name}...")
    if rows:
        cursor.executemany(sql, rows)
    conn.commit()
    return len(rows)


def print_counts(conn: pyodbc.Connection) -> None:
    cursor = conn.cursor()
    print("\nRow counts after import:")
    for table in TABLE_ORDER:
        count = cursor.execute(f"SELECT COUNT(*) FROM dbo.{table}").fetchone()[0]
        print(f"- {table}: {count:,}")

    print("\nKPI snapshot from SQL Server:")
    row = cursor.execute(
        """
        SELECT
            COUNT(*) AS total_orders,
            COUNT(DISTINCT customer_id) AS total_customers,
            CAST(SUM(total_amount_usd) AS DECIMAL(18, 2)) AS total_revenue_usd,
            CAST(AVG(total_amount_usd) AS DECIMAL(18, 2)) AS avg_order_value_usd,
            SUM(CASE WHEN returned = 1 THEN 1 ELSE 0 END) AS returned_orders,
            CAST(100.0 * SUM(CASE WHEN returned = 1 THEN 1 ELSE 0 END) / COUNT(*) AS DECIMAL(10, 2)) AS return_rate_pct
        FROM dbo.fact_orders
        """
    ).fetchone()
    print(f"- total_orders: {row.total_orders:,}")
    print(f"- total_customers: {row.total_customers:,}")
    print(f"- total_revenue_usd: {row.total_revenue_usd}")
    print(f"- avg_order_value_usd: {row.avg_order_value_usd}")
    print(f"- returned_orders: {row.returned_orders:,}")
    print(f"- return_rate_pct: {row.return_rate_pct}%")


def main() -> int:
    try:
        with connect() as conn:
            clear_tables(conn)
            for table in TABLE_ORDER:
                load_table(conn, table)
            print_counts(conn)
        print("\nImport completed successfully.")
        return 0
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
