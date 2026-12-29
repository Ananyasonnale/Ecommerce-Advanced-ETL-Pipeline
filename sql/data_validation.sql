CREATE DATABASE IF NOT EXISTS ecommerce_etl_db;

USE ecommerce_etl_db;
USE ecommerce_etl_db;

SHOW TABLES;
-- Verify row counts for all tables

SELECT 'customers' AS table_name, COUNT(*) AS total_rows
FROM customers

UNION ALL

SELECT 'geolocation', COUNT(*) FROM geolocation

UNION ALL

SELECT 'order_items', COUNT(*) FROM order_items

UNION ALL

SELECT 'order_payments', COUNT(*) FROM order_payments

UNION ALL

SELECT 'order_reviews', COUNT(*) FROM order_reviews

UNION ALL

SELECT 'orders', COUNT(*) FROM orders

UNION ALL

SELECT 'products', COUNT(*) FROM products

UNION ALL

SELECT 'sellers', COUNT(*) FROM sellers

UNION ALL

SELECT 'product_category_name_translation', COUNT(*)
FROM product_category_name_translation;

-- Check duplicate primary key values

SELECT 'customers' AS table_name,
COUNT(*) - COUNT(DISTINCT customer_id)
AS duplicate_keys
FROM customers

UNION ALL

SELECT 'orders',
COUNT(*) - COUNT(DISTINCT order_id)
FROM orders

UNION ALL

SELECT 'products',
COUNT(*) - COUNT(DISTINCT product_id)
FROM products

UNION ALL

SELECT 'sellers',
COUNT(*) - COUNT(DISTINCT seller_id)
FROM sellers;

-- Check missing relationships between tables

SELECT 'Orders to Customers' AS relationship,
COUNT(*) AS orphan_records
FROM orders o
LEFT JOIN customers c
ON o.customer_id = c.customer_id
WHERE c.customer_id IS NULL

UNION ALL

SELECT 'Order Items to Orders', COUNT(*)
FROM order_items oi
LEFT JOIN orders o
ON oi.order_id = o.order_id
WHERE o.order_id IS NULL

UNION ALL

SELECT 'Order Items to Products', COUNT(*)
FROM order_items oi
LEFT JOIN products p
ON oi.product_id = p.product_id
WHERE p.product_id IS NULL

UNION ALL

SELECT 'Order Items to Sellers', COUNT(*)
FROM order_items oi
LEFT JOIN sellers s
ON oi.seller_id = s.seller_id
WHERE s.seller_id IS NULL;

-- Business Analysis 1: Order Status Distribution

SELECT
    order_status,
    COUNT(*) AS total_orders
FROM orders
GROUP BY order_status
ORDER BY total_orders DESC;

-- Business Analysis 2: Monthly Revenue

SELECT
    DATE_FORMAT(o.order_purchase_timestamp, '%Y-%m')
        AS revenue_month,
    COUNT(DISTINCT o.order_id) AS total_orders,
    ROUND(SUM(p.payment_value), 2) AS total_revenue
FROM orders o
JOIN order_payments p
    ON o.order_id = p.order_id
WHERE o.order_status = 'delivered'
GROUP BY revenue_month
ORDER BY revenue_month;


-- Business Analysis 3: Top 10 Product Categories

SELECT
    t.product_category_name_english AS category,
    COUNT(*) AS total_items_sold,
    ROUND(SUM(oi.price), 2) AS total_sales
FROM order_items oi
JOIN products p
    ON oi.product_id = p.product_id
JOIN product_category_name_translation t
    ON p.product_category_name = t.product_category_name
JOIN orders o
    ON oi.order_id = o.order_id
WHERE o.order_status = 'delivered'
GROUP BY category
ORDER BY total_sales DESC
LIMIT 10;

CREATE INDEX idx_orders_order_id
ON orders(order_id(32));

CREATE INDEX idx_products_product_id
ON products(product_id(32));

CREATE INDEX idx_items_order_id
ON order_items(order_id(32));

CREATE INDEX idx_items_product_id
ON order_items(product_id(32));

CREATE INDEX idx_category_name
ON product_category_name_translation
(product_category_name(100));


-- Business Analysis 4: Payment Method Analysis

SELECT
    payment_type,
    COUNT(*) AS total_transactions,
    ROUND(SUM(payment_value), 2) AS total_payment,
    ROUND(AVG(payment_value), 2) AS avg_payment
FROM order_payments
GROUP BY payment_type
ORDER BY total_payment DESC;


SELECT
    review_score,
    COUNT(*) AS total_reviews,
    ROUND(
        COUNT(*) * 100.0 /
        (SELECT COUNT(*) FROM order_reviews),
        2
    ) AS review_percentage
FROM order_reviews
GROUP BY review_score
ORDER BY review_score DESC;


-- Business Analysis 8: Seller Performance

SELECT
    seller_id,
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(SUM(price), 2) AS total_sales,
    ROUND(AVG(price), 2) AS avg_item_price
FROM order_items
GROUP BY seller_id
ORDER BY total_sales DESC
LIMIT 10;


-- Business Analysis 9: Repeat Customer Analysis

WITH customer_orders AS (
    SELECT
        c.customer_unique_id,
        COUNT(DISTINCT o.order_id) AS total_orders
    FROM customers c
    JOIN orders o
        ON c.customer_id = o.customer_id
    WHERE o.order_status = 'delivered'
    GROUP BY c.customer_unique_id
)
SELECT
    CASE
        WHEN total_orders = 1 THEN 'One-Time Customer'
        ELSE 'Repeat Customer'
    END AS customer_type,
    COUNT(*) AS total_customers
FROM customer_orders
GROUP BY customer_type;


-- Analysis 10: Monthly Revenue Growth

WITH monthly_revenue AS (
    SELECT
        DATE_FORMAT(o.order_purchase_timestamp, '%Y-%m')
            AS revenue_month,
        ROUND(SUM(p.payment_value), 2) AS revenue
    FROM orders o
    JOIN order_payments p
        ON o.order_id = p.order_id
    WHERE o.order_status = 'delivered'
    GROUP BY revenue_month
),
revenue_growth AS (
    SELECT
        revenue_month,
        revenue,
        LAG(revenue) OVER (
            ORDER BY revenue_month
        ) AS previous_month_revenue
    FROM monthly_revenue
)
SELECT
    revenue_month,
    revenue,
    previous_month_revenue,
    ROUND(
        (revenue - previous_month_revenue) * 100.0
        / NULLIF(previous_month_revenue, 0), 2
    ) AS growth_percentage
FROM revenue_growth
ORDER BY revenue_month;
