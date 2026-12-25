import os
import pandas as pd

from dotenv import load_dotenv
from sqlalchemy import create_engine, text


# ==========================================
# DATABASE CONNECTION
# ==========================================

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(DATABASE_URL)


# ==========================================
# DROP OLD TABLES
# ==========================================

with engine.begin() as conn:

    conn.execute(
        text("DROP TABLE IF EXISTS order_details CASCADE")
    )

    conn.execute(
        text("DROP TABLE IF EXISTS orders CASCADE")
    )

    conn.execute(
        text("DROP TABLE IF EXISTS products CASCADE")
    )

    conn.execute(
        text("DROP TABLE IF EXISTS customers CASCADE")
    )


# ==========================================
# READ CLEANED DATA
# ==========================================

df = pd.read_csv(
    "data/processed/sales_cleaned.csv"
)

print("Cleaned data loaded.")
print("Rows:", len(df))


# ==========================================
# 1. CUSTOMERS
# ==========================================

customers = df[
    [
        "Customer ID",
        "Customer Name",
        "Segment",
        "Country",
        "City",
        "State",
        "Postal Code",
        "Region"
    ]
].dropna(
    subset=["Customer ID"]
).drop_duplicates(
    subset=["Customer ID"]
)

customers.columns = [
    "customer_id",
    "customer_name",
    "segment",
    "country",
    "city",
    "state",
    "postal_code",
    "region"
]


# ==========================================
# 2. PRODUCTS
# ==========================================

products = df[
    [
        "Product ID",
        "Product Name",
        "Category",
        "Sub-Category"
    ]
].dropna(
    subset=["Product ID"]
).drop_duplicates(
    subset=["Product ID"]
)

products.columns = [
    "product_id",
    "product_name",
    "category",
    "sub_category"
]


# ==========================================
# 3. ORDERS
# ==========================================

orders = df[
    [
        "Order ID",
        "Customer ID",
        "Order Date",
        "Ship Date",
        "Ship Mode"
    ]
].dropna(
    subset=["Order ID"]
).drop_duplicates(
    subset=["Order ID"]
)

orders.columns = [
    "order_id",
    "customer_id",
    "order_date",
    "ship_date",
    "ship_mode"
]


# ==========================================
# 4. ORDER DETAILS
# ==========================================

order_details = df[
    [
        "Order ID",
        "Product ID",
        "Sales",
        "Quantity",
        "Discount",
        "Profit"
    ]
].copy()

order_details.columns = [
    "order_id",
    "product_id",
    "sales",
    "quantity",
    "discount",
    "profit"
]


# ==========================================
# LOAD INTO POSTGRESQL
# ==========================================

customers.to_sql(
    "customers",
    engine,
    if_exists="replace",
    index=False
)

print("Customers loaded:", len(customers))


products.to_sql(
    "products",
    engine,
    if_exists="replace",
    index=False
)

print("Products loaded:", len(products))


orders.to_sql(
    "orders",
    engine,
    if_exists="replace",
    index=False
)

print("Orders loaded:", len(orders))


order_details.to_sql(
    "order_details",
    engine,
    if_exists="replace",
    index=False
)

print("Order details loaded:", len(order_details))


# ==========================================
# COMPLETE
# ==========================================

print("Database loading completed!")