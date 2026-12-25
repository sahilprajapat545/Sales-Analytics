-- =========================================================
-- SALES ANALYTICS PIPELINE
-- SQL ANALYSIS
-- =========================================================


-- =========================================================
-- 1. TOTAL SALES
-- =========================================================

SELECT
    SUM(od.sales) AS total_sales
FROM order_details od;


-- =========================================================
-- 2. TOTAL PROFIT
-- =========================================================

SELECT
    SUM(od.profit) AS total_profit
FROM order_details od;


-- =========================================================
-- 3. TOTAL ORDERS
-- =========================================================

SELECT
    COUNT(DISTINCT o.order_id) AS total_orders
FROM orders o;


-- =========================================================
-- 4. TOTAL CUSTOMERS
-- =========================================================

SELECT
    COUNT(DISTINCT c.customer_id) AS total_customers
FROM customers c;


-- =========================================================
-- 5. OVERALL BUSINESS KPIs
-- =========================================================

SELECT
    COUNT(DISTINCT o.order_id) AS total_orders,
    COUNT(DISTINCT o.customer_id) AS total_customers,
    SUM(od.sales) AS total_sales,
    SUM(od.profit) AS total_profit,
    AVG(od.sales) AS average_order_value
FROM orders o
JOIN order_details od
    ON o.order_id = od.order_id;


-- =========================================================
-- 6. SALES BY CATEGORY
-- =========================================================

SELECT
    p.category,
    SUM(od.sales) AS total_sales
FROM products p
JOIN order_details od
    ON p.product_id = od.product_id
GROUP BY p.category
ORDER BY total_sales DESC;


-- =========================================================
-- 7. PROFIT BY CATEGORY
-- =========================================================

SELECT
    p.category,
    SUM(od.profit) AS total_profit
FROM products p
JOIN order_details od
    ON p.product_id = od.product_id
GROUP BY p.category
ORDER BY total_profit DESC;


-- =========================================================
-- 8. SALES AND PROFIT BY CATEGORY
-- =========================================================

SELECT
    p.category,
    SUM(od.sales) AS total_sales,
    SUM(od.profit) AS total_profit
FROM products p
JOIN order_details od
    ON p.product_id = od.product_id
GROUP BY p.category
ORDER BY total_sales DESC;


-- =========================================================
-- 9. SALES BY REGION
-- =========================================================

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


-- =========================================================
-- 10. PROFIT BY REGION
-- =========================================================

SELECT
    c.region,
    SUM(od.profit) AS total_profit
FROM customers c
JOIN orders o
    ON c.customer_id = o.customer_id
JOIN order_details od
    ON o.order_id = od.order_id
GROUP BY c.region
ORDER BY total_profit DESC;


-- =========================================================
-- 11. TOP 10 PRODUCTS
-- =========================================================

SELECT
    p.product_id,
    p.product_name,
    SUM(od.sales) AS total_sales
FROM products p
JOIN order_details od
    ON p.product_id = od.product_id
GROUP BY
    p.product_id,
    p.product_name
ORDER BY total_sales DESC
LIMIT 10;


-- =========================================================
-- 12. TOP 10 PRODUCTS BY PROFIT
-- =========================================================

SELECT
    p.product_id,
    p.product_name,
    SUM(od.profit) AS total_profit
FROM products p
JOIN order_details od
    ON p.product_id = od.product_id
GROUP BY
    p.product_id,
    p.product_name
ORDER BY total_profit DESC
LIMIT 10;


-- =========================================================
-- 13. TOP 10 CUSTOMERS
-- =========================================================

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
LIMIT 10;


-- =========================================================
-- 14. CUSTOMER CLASSIFICATION
-- =========================================================

SELECT
    c.customer_id,
    c.customer_name,
    SUM(od.sales) AS total_sales,

    CASE
        WHEN SUM(od.sales) >= 10000 THEN 'VIP'
        WHEN SUM(od.sales) >= 5000 THEN 'Regular'
        ELSE 'Occasional'
    END AS customer_type

FROM customers c

JOIN orders o
    ON c.customer_id = o.customer_id

JOIN order_details od
    ON o.order_id = od.order_id

GROUP BY
    c.customer_id,
    c.customer_name

ORDER BY total_sales DESC;


-- =========================================================
-- 15. MONTHLY SALES
-- =========================================================

SELECT
    DATE_TRUNC('month', o.order_date) AS month,
    SUM(od.sales) AS total_sales
FROM orders o
JOIN order_details od
    ON o.order_id = od.order_id
GROUP BY month
ORDER BY month;


-- =========================================================
-- 16. MONTHLY SALES AND PROFIT
-- =========================================================

SELECT
    DATE_TRUNC('month', o.order_date) AS month,
    SUM(od.sales) AS total_sales,
    SUM(od.profit) AS total_profit
FROM orders o
JOIN order_details od
    ON o.order_id = od.order_id
GROUP BY month
ORDER BY month;


-- =========================================================
-- 17. TOP 3 PRODUCTS IN EACH CATEGORY
-- =========================================================

WITH product_sales AS (

    SELECT
        p.category,
        p.product_id,
        p.product_name,
        SUM(od.sales) AS total_sales

    FROM products p

    JOIN order_details od
        ON p.product_id = od.product_id

    GROUP BY
        p.category,
        p.product_id,
        p.product_name
),

ranked_products AS (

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
)

SELECT
    category,
    product_id,
    product_name,
    total_sales,
    product_rank

FROM ranked_products

WHERE product_rank <= 3

ORDER BY
    category,
    product_rank;


-- =========================================================
-- 18. PRODUCT RANK WITHIN EACH CATEGORY
-- =========================================================

WITH product_sales AS (

    SELECT
        p.category,
        p.product_id,
        p.product_name,
        SUM(od.sales) AS total_sales

    FROM products p

    JOIN order_details od
        ON p.product_id = od.product_id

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

    RANK() OVER (
        PARTITION BY category
        ORDER BY total_sales DESC
    ) AS product_rank

FROM product_sales

ORDER BY
    category,
    product_rank;


-- =========================================================
-- 19. RUNNING MONTHLY SALES
-- =========================================================

WITH monthly_sales AS (

    SELECT
        DATE_TRUNC('month', o.order_date) AS month,
        SUM(od.sales) AS total_sales

    FROM orders o

    JOIN order_details od
        ON o.order_id = od.order_id

    GROUP BY month
)

SELECT
    month,
    total_sales,

    SUM(total_sales) OVER (
        ORDER BY month
    ) AS running_sales

FROM monthly_sales

ORDER BY month;


-- =========================================================
-- 20. RUNNING MONTHLY PROFIT
-- =========================================================

WITH monthly_profit AS (

    SELECT
        DATE_TRUNC('month', o.order_date) AS month,
        SUM(od.profit) AS total_profit

    FROM orders o

    JOIN order_details od
        ON o.order_id = od.order_id

    GROUP BY month
)

SELECT
    month,
    total_profit,

    SUM(total_profit) OVER (
        ORDER BY month
    ) AS running_profit

FROM monthly_profit

ORDER BY month;


-- =========================================================
-- 21. CUSTOMER RANKING
-- =========================================================

WITH customer_sales AS (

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
)

SELECT
    customer_id,
    customer_name,
    total_sales,

    RANK() OVER (
        ORDER BY total_sales DESC
    ) AS customer_rank

FROM customer_sales

ORDER BY customer_rank;


-- =========================================================
-- 22. TOP 10 CUSTOMERS WITH RANK
-- =========================================================

WITH customer_sales AS (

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
),

ranked_customers AS (

    SELECT
        customer_id,
        customer_name,
        total_sales,

        ROW_NUMBER() OVER (
            ORDER BY total_sales DESC
        ) AS customer_rank

    FROM customer_sales
)

SELECT
    customer_id,
    customer_name,
    total_sales,
    customer_rank

FROM ranked_customers

WHERE customer_rank <= 10

ORDER BY customer_rank;