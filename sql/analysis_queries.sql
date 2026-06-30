-- E-Commerce Sales Analytics - SQL Queries

-- ============================================================
-- 1. DATA EXPLORATION
-- ============================================================

-- Row count and date range
SELECT
    COUNT(*) AS total_orders,
    MIN(order_date) AS first_order,
    MAX(order_date) AS last_order
FROM sales_data;

-- Check for missing values
SELECT
    SUM(CASE WHEN city IS NULL THEN 1 ELSE 0 END) AS missing_city,
    SUM(CASE WHEN discount IS NULL THEN 1 ELSE 0 END) AS missing_discount,
    SUM(CASE WHEN total_amount IS NULL THEN 1 ELSE 0 END) AS missing_amount
FROM sales_data;


-- ============================================================
-- 2. REVENUE ANALYSIS
-- ============================================================

-- Total revenue by order status
SELECT
    order_status,
    COUNT(*) AS order_count,
    ROUND(SUM(total_amount), 2) AS total_revenue,
    ROUND(AVG(total_amount), 2) AS avg_order_value
FROM sales_data
GROUP BY order_status
ORDER BY total_revenue DESC;

-- Monthly revenue trend (completed orders only)
SELECT
    strftime('%Y-%m', order_date) AS year_month,  -- Use DATE_FORMAT for MySQL
    COUNT(*) AS orders,
    ROUND(SUM(total_amount), 2) AS revenue
FROM sales_data
WHERE order_status = 'Completed'
GROUP BY year_month
ORDER BY year_month;


-- ============================================================
-- 3. PRODUCT & CATEGORY PERFORMANCE
-- ============================================================

-- Top 10 products by revenue
SELECT
    product_name,
    product_category,
    COUNT(*) AS times_ordered,
    SUM(quantity) AS units_sold,
    ROUND(SUM(total_amount), 2) AS total_revenue
FROM sales_data
WHERE order_status = 'Completed'
GROUP BY product_name, product_category
ORDER BY total_revenue DESC
LIMIT 10;

-- Revenue by category
SELECT
    product_category,
    COUNT(*) AS orders,
    ROUND(SUM(total_amount), 2) AS revenue,
    ROUND(100.0 * SUM(total_amount) / (
        SELECT SUM(total_amount) FROM sales_data WHERE order_status = 'Completed'
    ), 1) AS revenue_share_pct
FROM sales_data
WHERE order_status = 'Completed'
GROUP BY product_category
ORDER BY revenue DESC;


-- ============================================================
-- 4. CUSTOMER & SEGMENT ANALYSIS
-- ============================================================

-- Top 10 customers by lifetime value
SELECT
    customer_id,
    customer_name,
    customer_segment,
    COUNT(*) AS total_orders,
    ROUND(SUM(total_amount), 2) AS lifetime_value
FROM sales_data
WHERE order_status = 'Completed'
GROUP BY customer_id, customer_name, customer_segment
ORDER BY lifetime_value DESC
LIMIT 10;

-- Average order value by customer segment
SELECT
    customer_segment,
    COUNT(*) AS orders,
    ROUND(AVG(total_amount), 2) AS avg_order_value,
    ROUND(SUM(total_amount), 2) AS total_revenue
FROM sales_data
WHERE order_status = 'Completed'
GROUP BY customer_segment
ORDER BY avg_order_value DESC;


-- ============================================================
-- 5. GEOGRAPHIC ANALYSIS
-- ============================================================

-- Revenue by country
SELECT
    country,
    COUNT(DISTINCT customer_id) AS unique_customers,
    COUNT(*) AS orders,
    ROUND(SUM(total_amount), 2) AS revenue
FROM sales_data
WHERE order_status = 'Completed'
GROUP BY country
ORDER BY revenue DESC;

-- Top cities
SELECT
    city,
    country,
    ROUND(SUM(total_amount), 2) AS revenue
FROM sales_data
WHERE order_status = 'Completed' AND city IS NOT NULL
GROUP BY city, country
ORDER BY revenue DESC
LIMIT 10;


-- ============================================================
-- 6. PAYMENT & DISCOUNT ANALYSIS
-- ============================================================

-- Payment method distribution
SELECT
    payment_method,
    COUNT(*) AS orders,
    ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM sales_data), 1) AS pct_of_orders,
    ROUND(AVG(total_amount), 2) AS avg_order_value
FROM sales_data
GROUP BY payment_method
ORDER BY orders DESC;

-- Impact of discounts on order value
SELECT
    CASE
        WHEN discount = 0 OR discount IS NULL THEN 'No Discount'
        WHEN discount <= 0.10 THEN '1-10%'
        ELSE '10%+'
    END AS discount_tier,
    COUNT(*) AS orders,
    ROUND(AVG(total_amount), 2) AS avg_order_value
FROM sales_data
WHERE order_status = 'Completed'
GROUP BY discount_tier
ORDER BY avg_order_value DESC;


-- ============================================================
-- 7. ADVANCED: WINDOW FUNCTIONS (PostgreSQL / SQL Server)
-- ============================================================

-- Running total revenue by month
/*
SELECT
    year_month,
    monthly_revenue,
    SUM(monthly_revenue) OVER (ORDER BY year_month) AS running_total
FROM (
    SELECT
        TO_CHAR(order_date::date, 'YYYY-MM') AS year_month,
        SUM(total_amount) AS monthly_revenue
    FROM sales_data
    WHERE order_status = 'Completed'
    GROUP BY 1
) monthly
ORDER BY year_month;
*/
