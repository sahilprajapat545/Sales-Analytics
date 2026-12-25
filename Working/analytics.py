import os
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(DATABASE_URL)

# ==========================================
# 2. TOTAL SALES
# ==========================================

query = """
SELECT
    SUM(sales) AS total_sales
FROM order_details;
"""

total_sales = pd.read_sql(query, engine)

print("\nTotal Sales:")
print(total_sales)


# ==========================================
# 3. TOTAL PROFIT
# ==========================================

query = """
SELECT
    SUM(profit) AS total_profit
FROM order_details;
"""

total_profit = pd.read_sql(query, engine)

print("\nTotal Profit:")
print(total_profit)


# ==========================================
# 4. TOTAL ORDERS
# ==========================================

query = """
SELECT
    COUNT(DISTINCT order_id) AS total_orders
FROM orders;
"""

total_orders = pd.read_sql(query, engine)

print("\nTotal Orders:")
print(total_orders)


# ==========================================
# 5. TOTAL CUSTOMERS
# ==========================================

query = """
SELECT
    COUNT(DISTINCT customer_id) AS total_customers
FROM customers;
"""

total_customers = pd.read_sql(query, engine)

print("\nTotal Customers:")
print(total_customers)


# ==========================================
# 6. MONTHLY SALES
# ==========================================

query = """
SELECT
    DATE_TRUNC('month', o.order_date::date) AS month,
    SUM(od.sales) AS total_sales,
    SUM(od.profit) AS total_profit

FROM orders o

JOIN order_details od
    ON o.order_id = od.order_id

GROUP BY month

ORDER BY month;
"""

monthly_sales = pd.read_sql(query, engine)

print("\nMonthly Sales:")
print(monthly_sales)


# ==========================================
# 7. SALES BY CATEGORY
# ==========================================

query = """
SELECT
    p.category,
    SUM(od.sales) AS total_sales

FROM products p

JOIN order_details od
    ON p.product_id = od.product_id

GROUP BY p.category

ORDER BY total_sales DESC;
"""

category_sales = pd.read_sql(query, engine)

print("\nSales by Category:")
print(category_sales)


# ==========================================
# 8. SALES BY REGION
# ==========================================

query = """
SELECT
    c.region,
    SUM(od.sales) AS total_sales

FROM customers c

JOIN orders o
    ON c.customer_id = o.customer_id

JOIN order_details od
    ON o.order_id = od.order_id

GROUP BY c.region

ORDER BY total_sales DESC;
"""

region_sales = pd.read_sql(query, engine)

print("\nSales by Region:")
print(region_sales)


# ==========================================
# 9. TOP 10 PRODUCTS
# ==========================================

query = """
SELECT
    p.product_name,
    SUM(od.sales) AS total_sales

FROM products p

JOIN order_details od
    ON p.product_id = od.product_id

GROUP BY
    p.product_name

ORDER BY total_sales DESC

LIMIT 10;
"""

top_products = pd.read_sql(query, engine)

print("\nTop 10 Products:")
print(top_products)


# ==========================================
# 10. SAVE ANALYSIS RESULTS
# ==========================================

monthly_sales.to_csv(
    "data/processed/monthly_sales.csv",
    index=False
)

category_sales.to_csv(
    "data/processed/category_sales.csv",
    index=False
)

region_sales.to_csv(
    "data/processed/region_sales.csv",
    index=False
)

top_products.to_csv(
    "data/processed/top_products.csv",
    index=False
)


print("\nAll analysis results saved successfully!")
# ==========================================
# TOP 10 CUSTOMERS
# ==========================================

top_customers = pd.read_sql("""
    SELECT
        c.customer_id,
        c.customer_name,
        SUM(od.sales) AS total_sales
    FROM customers c
    JOIN orders o
        ON c.customer_id = o.customer_id
    JOIN order_details od
        ON o.order_id = od.order_id
    GROUP BY
        c.customer_id,
        c.customer_name
    ORDER BY total_sales DESC
    LIMIT 10
""", engine)

top_customers.to_csv(
    "data/processed/top_customers.csv",
    index=False
)

print("Top customers saved.")
# ==========================================
# PROFIT BY CATEGORY
# ==========================================

profit_category = pd.read_sql("""
    SELECT
        p.category,
        SUM(od.profit) AS total_profit
    FROM order_details od
    JOIN products p
        ON od.product_id = p.product_id
    GROUP BY
        p.category
    ORDER BY
        total_profit DESC
""", engine)

profit_category.to_csv(
    "data/processed/profit_category.csv",
    index=False
)

print("\nProfit by Category:")
print(profit_category)
# ==========================================
# PROFIT BY REGION
# ==========================================
profit_region = pd.read_sql("""
    SELECT
        c.region,
        SUM(od.profit) AS total_profit
    FROM orders o
    JOIN order_details od
        ON o.order_id = od.order_id
    JOIN customers c
        ON o.customer_id = c.customer_id
    GROUP BY
        c.region
    ORDER BY
        total_profit DESC
""", engine)

profit_region.to_csv(
    "data/processed/profit_region.csv",
    index=False
)

print("Profit by region saved.")
print(profit_region)
# ==========================================
# 7. SALES BY REGION
# ==========================================

sales_region = pd.read_sql("""
    SELECT
        c.region,
        SUM(od.sales) AS total_sales
    FROM orders o
    JOIN order_details od
        ON o.order_id = od.order_id
    JOIN customers c
        ON o.customer_id = c.customer_id
    GROUP BY
        c.region
    ORDER BY
        total_sales DESC
""", engine)

sales_region.to_csv(
    "data/processed/sales_region.csv",
    index=False
)

print("Sales by region saved.")
print(sales_region)
# ==========================================
# 8. PROFIT MARGIN BY REGION
# ==========================================
profit_margin_region = pd.read_sql("""
    SELECT
        c.region,
        SUM(od.sales) AS total_sales,
        SUM(od.profit) AS total_profit,
        ROUND(
            (
                SUM(od.profit)::numeric
                / NULLIF(SUM(od.sales)::numeric, 0)
            ) * 100,
            2
        ) AS profit_margin
    FROM orders o
    JOIN order_details od
        ON o.order_id = od.order_id
    JOIN customers c
        ON o.customer_id = c.customer_id
    GROUP BY
        c.region
    ORDER BY
        profit_margin DESC
""", engine)
print("\nProfit Margin by Region:")
print(profit_margin_region)

profit_margin_region.to_csv(
    "data/processed/profit_margin_region.csv",
    index=False
)
# ==========================================
# 9. SALES BY CUSTOMER SEGMENT
# ==========================================

sales_segment = pd.read_sql("""
    SELECT
        c.segment,
        SUM(od.sales) AS total_sales,
        SUM(od.profit) AS total_profit
    FROM orders o
    JOIN order_details od
        ON o.order_id = od.order_id
    JOIN customers c
        ON o.customer_id = c.customer_id
    GROUP BY
        c.segment
    ORDER BY
        total_sales DESC
""", engine)

sales_segment.to_csv(
    "data/processed/sales_segment.csv",
    index=False
)

print("Sales by customer segment saved.")
print(sales_segment)
# ==========================================
# 10. PROFIT BY CUSTOMER SEGMENT
# ==========================================

profit_segment = pd.read_sql("""
    SELECT
        c.segment,
        SUM(od.profit) AS total_profit
    FROM orders o
    JOIN order_details od
        ON o.order_id = od.order_id
    JOIN customers c
        ON o.customer_id = c.customer_id
    GROUP BY
        c.segment
    ORDER BY
        total_profit DESC
""", engine)

profit_segment.to_csv(
    "data/processed/profit_segment.csv",
    index=False
)

print("Profit by customer segment saved.")
print(profit_segment)
# ==========================================
# 11. TOP 10 CUSTOMERS BY PROFIT
# ==========================================

top_customers_profit = pd.read_sql("""
    SELECT
        c.customer_id,
        c.customer_name,
        SUM(od.profit) AS total_profit
    FROM orders o
    JOIN order_details od
        ON o.order_id = od.order_id
    JOIN customers c
        ON o.customer_id = c.customer_id
    GROUP BY
        c.customer_id,
        c.customer_name
    ORDER BY
        total_profit DESC
    LIMIT 10
""", engine)

top_customers_profit.to_csv(
    "data/processed/top_customers_profit.csv",
    index=False
)

print("Top customers by profit saved.")
print(top_customers_profit)
# ==========================================
# 12. TOP 10 PRODUCTS BY PROFIT
# ==========================================

top_products_profit = pd.read_sql("""
    SELECT
        p.product_id,
        p.product_name,
        SUM(od.profit) AS total_profit
    FROM order_details od
    JOIN products p
        ON od.product_id = p.product_id
    GROUP BY
        p.product_id,
        p.product_name
    ORDER BY
        total_profit DESC
    LIMIT 10
""", engine)

top_products_profit.to_csv(
    "data/processed/top_products_profit.csv",
    index=False
)

print("Top products by profit saved.")
# ==========================================
# 13. SALES BY CATEGORY
# ==========================================

sales_category = pd.read_sql("""
    SELECT
        p.category,
        SUM(od.sales) AS total_sales
    FROM order_details od
    JOIN products p
        ON od.product_id = p.product_id
    GROUP BY
        p.category
    ORDER BY
        total_sales DESC
""", engine)

sales_category.to_csv(
    "data/processed/sales_category.csv",
    index=False
)

print("Sales by category saved.")
# ==========================================
# 14. PROFIT MARGIN BY CATEGORY
# ==========================================

profit_margin_category = pd.read_sql("""
    SELECT
        p.category,
        SUM(od.sales) AS total_sales,
        SUM(od.profit) AS total_profit,
 ROUND(
    SUM(od.profit)::numeric
    / NULLIF(SUM(od.sales)::numeric, 0) * 100,
    2
) AS profit_margin
    FROM order_details od
    JOIN products p
        ON od.product_id = p.product_id
    GROUP BY
        p.category
    ORDER BY
        profit_margin DESC
""", engine)

profit_margin_category.to_csv(
    "data/processed/profit_margin_category.csv",
    index=False
)

print("Profit margin by category saved.")
# ==========================================
# 15. MONTHLY PROFIT
# ==========================================
monthly_profit = pd.read_sql("""
    SELECT
        DATE_TRUNC('month', o.order_date::date) AS month,
        SUM(od.profit) AS total_profit
    FROM orders o
    JOIN order_details od
        ON o.order_id = od.order_id
    GROUP BY
        DATE_TRUNC('month', o.order_date::date)
    ORDER BY
        month
""", engine)

monthly_profit.to_csv(
    "data/processed/monthly_profit.csv",
    index=False
)

print("Monthly profit saved.")
# ==========================================
# 16. YEARLY SALES
# ==========================================
yearly_sales = pd.read_sql("""
    SELECT
        EXTRACT(YEAR FROM o.order_date::date)::INTEGER AS year,
        SUM(od.sales) AS total_sales
    FROM orders o
    JOIN order_details od
        ON o.order_id = od.order_id
    GROUP BY
        EXTRACT(YEAR FROM o.order_date::date)
    ORDER BY
        year
""", engine)
yearly_sales.to_csv(
    "data/processed/yearly_sales.csv",
    index=False
)

print("Yearly sales saved.")

# ==========================================
# 17. YEARLY PROFIT
# ==========================================

yearly_profit = pd.read_sql("""
    SELECT
        EXTRACT(YEAR FROM o.order_date::date)::INTEGER AS year,
        SUM(od.profit) AS total_profit
    FROM orders o
    JOIN order_details od
        ON o.order_id = od.order_id
    GROUP BY
        EXTRACT(YEAR FROM o.order_date::date)
    ORDER BY
        year
""", engine)

yearly_profit.to_csv(
    "data/processed/yearly_profit.csv",
    index=False
)

print("Yearly profit saved.")

# ==========================================
# 18. SALES GROWTH
# ==========================================
sales_growth = pd.read_sql("""
    WITH yearly_sales AS (
        SELECT
            EXTRACT(YEAR FROM o.order_date::date)::INTEGER AS year,
            SUM(od.sales) AS total_sales
        FROM orders o
        JOIN order_details od
            ON o.order_id = od.order_id
        GROUP BY
            EXTRACT(YEAR FROM o.order_date::date)
    )

    SELECT
        year,
        total_sales,

        LAG(total_sales) OVER (
            ORDER BY year
        ) AS previous_year_sales,

        ROUND(
            (
                (
                    total_sales
                    - LAG(total_sales) OVER (ORDER BY year)
                )
                / NULLIF(
                    LAG(total_sales) OVER (ORDER BY year),
                    0
                )
                * 100
            )::numeric,
            2
        ) AS growth_percentage

    FROM yearly_sales

    ORDER BY year
""", engine)

sales_growth.to_csv(
    "data/processed/sales_growth.csv",
    index=False
)

print("Sales growth saved.")
# ==========================================
# 19. PROFIT GROWTH
# ==========================================
profit_growth = pd.read_sql("""
    WITH yearly_profit AS (
        SELECT
            EXTRACT(YEAR FROM o.order_date::date)::INTEGER AS year,
            SUM(od.profit) AS total_profit
        FROM orders o
        JOIN order_details od
            ON o.order_id = od.order_id
        GROUP BY
            EXTRACT(YEAR FROM o.order_date::date)
    )

    SELECT
        year,
        total_profit,

        LAG(total_profit) OVER (
            ORDER BY year
        ) AS previous_year_profit,

        ROUND(
            (
                (
                    total_profit
                    - LAG(total_profit) OVER (ORDER BY year)
                )
                / NULLIF(
                    LAG(total_profit) OVER (ORDER BY year),
                    0
                )
                * 100
            )::numeric,
            2
        ) AS growth_percentage

    FROM yearly_profit

    ORDER BY year
""", engine)
profit_growth.to_csv(
    "data/processed/profit_growth.csv",
    index=False
)

print("Profit growth saved.")
# ==========================================
# 20. PRODUCT RANKING WITHIN CATEGORY
# ==========================================

product_ranking = pd.read_sql("""
    WITH product_sales AS (
        SELECT
            p.category,
            p.product_id,
            p.product_name,
            SUM(od.sales) AS total_sales
        FROM order_details od
        JOIN products p
            ON od.product_id = p.product_id
        GROUP BY
            p.category,
            p.product_id,
            p.product_name
    )

    SELECT
        category,
        product_id,
        product_name,
        total_sales,

        ROW_NUMBER() OVER (
            PARTITION BY category
            ORDER BY total_sales DESC
        ) AS product_rank

    FROM product_sales

    ORDER BY
        category,
        product_rank
""", engine)

product_ranking.to_csv(
    "data/processed/product_ranking.csv",
    index=False
)

print("Product ranking saved.")
# ==========================================
# 21. TOP 10 PRODUCTS BY QUANTITY
# ==========================================

top_products_quantity = pd.read_sql("""
    SELECT
        p.product_id,
        p.product_name,
        SUM(od.quantity) AS total_quantity
    FROM order_details od
    JOIN products p
        ON od.product_id = p.product_id
    GROUP BY
        p.product_id,
        p.product_name
    ORDER BY
        total_quantity DESC
    LIMIT 10
""", engine)

top_products_quantity.to_csv(
    "data/processed/top_products_quantity.csv",
    index=False
)

print("Top products by quantity saved.")
# ==========================================
# 22. AVERAGE ORDER VALUE
# ==========================================
average_order_value = pd.read_sql("""
    SELECT
        ROUND(
            (
                SUM(od.sales) /
                NULLIF(COUNT(DISTINCT o.order_id), 0)
            )::numeric,
            2
        ) AS average_order_value
    FROM orders o
    JOIN order_details od
        ON o.order_id = od.order_id
""", engine)

average_order_value.to_csv(
    "data/processed/average_order_value.csv",
    index=False
)

print("Average order value saved.")
# ==========================================
# 23. ORDERS BY CUSTOMER SEGMENT
# ==========================================

orders_segment = pd.read_sql("""
    SELECT
        c.segment,
        COUNT(DISTINCT o.order_id) AS total_orders
    FROM orders o
    JOIN customers c
        ON o.customer_id = c.customer_id
    GROUP BY
        c.segment
    ORDER BY
        total_orders DESC
""", engine)

orders_segment.to_csv(
    "data/processed/orders_segment.csv",
    index=False
)

print("Orders by segment saved.")
# ==========================================
# 24. SALES BY CUSTOMER
# ==========================================

customer_sales = pd.read_sql("""
    SELECT
        c.customer_id,
        c.customer_name,
        c.segment,
        c.region,
        SUM(od.sales) AS total_sales
    FROM orders o
    JOIN order_details od
        ON o.order_id = od.order_id
    JOIN customers c
        ON o.customer_id = c.customer_id
    GROUP BY
        c.customer_id,
        c.customer_name,
        c.segment,
        c.region
    ORDER BY
        total_sales DESC
""", engine)

customer_sales.to_csv(
    "data/processed/customer_sales.csv",
    index=False
)

print("Customer sales saved.")
# ==========================================
# 25. LOSS-MAKING PRODUCTS
# ==========================================

loss_products = pd.read_sql("""
    SELECT
        p.product_id,
        p.product_name,
        p.category,
        SUM(od.sales) AS total_sales,
        SUM(od.profit) AS total_profit
    FROM order_details od
    JOIN products p
        ON od.product_id = p.product_id
    GROUP BY
        p.product_id,
        p.product_name,
        p.category
    HAVING
        SUM(od.profit) < 0
    ORDER BY
        total_profit ASC
""", engine)

loss_products.to_csv(
    "data/processed/loss_products.csv",
    index=False
)

print("Loss-making products saved.")
# ==========================================
# 26. LOSS-MAKING CUSTOMERS
# ==========================================

loss_customers = pd.read_sql("""
    SELECT
        c.customer_id,
        c.customer_name,
        c.segment,
        c.region,
        SUM(od.sales) AS total_sales,
        SUM(od.profit) AS total_profit
    FROM orders o
    JOIN order_details od
        ON o.order_id = od.order_id
    JOIN customers c
        ON o.customer_id = c.customer_id
    GROUP BY
        c.customer_id,
        c.customer_name,
        c.segment,
        c.region
    HAVING
        SUM(od.profit) < 0
    ORDER BY
        total_profit ASC
""", engine)

loss_customers.to_csv(
    "data/processed/loss_customers.csv",
    index=False
)

print("Loss-making customers saved.")
# ==========================================
# 27. REGIONAL PERFORMANCE
# ==========================================
regional_performance = pd.read_sql("""
    SELECT
        c.region,

        COUNT(DISTINCT o.order_id) AS total_orders,

        COUNT(DISTINCT o.customer_id) AS total_customers,

        SUM(od.sales) AS total_sales,

        SUM(od.profit) AS total_profit,

        ROUND(
            (
                (SUM(od.profit) / NULLIF(SUM(od.sales), 0)) * 100
            )::numeric,
            2
        ) AS profit_margin

    FROM orders o

    JOIN order_details od
        ON o.order_id = od.order_id

    JOIN customers c
        ON o.customer_id = c.customer_id

    GROUP BY
        c.region

    ORDER BY
        total_sales DESC
""", engine)
regional_performance.to_csv(
    "data/processed/regional_performance.csv",
    index=False
)

print("Regional performance saved.")
# ==========================================
# 28. CUSTOMER CLASSIFICATION
# ==========================================

customer_classification = pd.read_sql("""
    SELECT
        c.customer_id,
        c.customer_name,

        SUM(od.sales) AS total_sales,

        CASE
            WHEN SUM(od.sales) >= 10000 THEN 'VIP'
            WHEN SUM(od.sales) >= 5000 THEN 'Regular'
            ELSE 'Occasional'
        END AS customer_type

    FROM orders o

    JOIN order_details od
        ON o.order_id = od.order_id

    JOIN customers c
        ON o.customer_id = c.customer_id

    GROUP BY
        c.customer_id,
        c.customer_name

    ORDER BY
        total_sales DESC
""", engine)

customer_classification.to_csv(
    "data/processed/customer_classification.csv",
    index=False
)

print("Customer classification saved.")
# ==========================================
# 29. CATEGORY PERFORMANCE
# ==========================================
category_performance = pd.read_sql("""
    SELECT
        p.category,

        SUM(od.sales) AS total_sales,

        SUM(od.profit) AS total_profit,

        ROUND(
            (
                (SUM(od.profit) / NULLIF(SUM(od.sales), 0)) * 100
            )::numeric,
            2
        ) AS profit_margin,

        COUNT(DISTINCT od.product_id) AS total_products

    FROM order_details od

    JOIN products p
        ON od.product_id = p.product_id

    GROUP BY
        p.category

    ORDER BY
        total_sales DESC
""", engine)
category_performance.to_csv(
    "data/processed/category_performance.csv",
    index=False
)

print("Category performance saved.")
# ==========================================
# 30. FINAL BUSINESS SUMMARY
# ==========================================
business_summary = pd.read_sql("""
    SELECT
        COUNT(DISTINCT o.order_id) AS total_orders,

        COUNT(DISTINCT o.customer_id) AS total_customers,

        SUM(od.sales) AS total_sales,

        SUM(od.profit) AS total_profit,

        ROUND(
            (
                SUM(od.profit) /
                NULLIF(SUM(od.sales), 0) * 100
            )::numeric,
            2
        ) AS overall_profit_margin,

        ROUND(
            (
                SUM(od.sales) /
                NULLIF(COUNT(DISTINCT o.order_id), 0)
            )::numeric,
            2
        ) AS average_order_value

    FROM orders o

    JOIN order_details od
        ON o.order_id = od.order_id
""", engine)

business_summary.to_csv(
    "data/processed/business_summary.csv",
    index=False
)

print("Business summary saved.")
print(business_summary)

print("\n==========================================")
print("ALL ANALYSIS COMPLETED SUCCESSFULLY!")
print("==========================================")