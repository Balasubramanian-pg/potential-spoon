-- ============================================================
-- SQL FOR DATA ANALYSTS — TRIMMED TUTORIAL
-- BigQuery Syntax
-- Dataset: orders, order_items
--
-- Replace `your_project.your_dataset` with your actual
-- BigQuery project and dataset name before running.
-- ============================================================


-- ============================================================
-- SECTION 1: SELECT, FROM, AS (Aliases)
-- ============================================================
-- SELECT picks the columns you want to see.
-- FROM tells SQL which table to read from.
-- AS lets you rename a column in the output — called an alias.
-- Aliases make your results easier to read and are required
-- when you create calculated columns.

SELECT
    order_id,
    first_name,
    last_name,
    first_name AS name,              -- alias: rename a column
    order_date,
    status,
    discount_pct AS discount         -- alias: shorter name
FROM `your_project.your_dataset.orders`;


-- ============================================================
-- SECTION 2: WHERE — Filtering rows
-- ============================================================
-- WHERE filters rows before they are returned.
-- Common operators: =, !=, >, <, >=, <=
-- Combine multiple conditions with AND / OR.
-- Use parentheses to control the order of evaluation with OR.

SELECT order_id, customer_id, status, discount_pct, order_date
FROM `your_project.your_dataset.orders`
WHERE status = 'completed'           -- AND: both conditions must be true
  AND discount_pct > 0
   OR status = 'refunded';           -- OR: either condition is enough


-- ============================================================
-- SECTION 3: IN / NOT IN
-- ============================================================
-- IN is a cleaner way to filter against a list of values.
-- It replaces multiple OR conditions.
-- NOT IN excludes those values.
-- Both work with strings, numbers, and dates.

SELECT order_id, first_name, segment, status, discount_pct
FROM `your_project.your_dataset.orders`
WHERE status IN ('cancelled', 'refunded')        -- match any value in the list
  AND discount_pct NOT IN (10, 15, 20);          -- exclude these specific values


-- ============================================================
-- SECTION 4: BETWEEN
-- ============================================================
-- BETWEEN filters values within a range (inclusive on both ends).
-- Works with numbers, dates, and strings.
-- Equivalent to: col >= lower AND col <= upper.

SELECT order_id, customer_id, order_date, discount_pct
FROM `your_project.your_dataset.orders`
WHERE order_date BETWEEN '2024-01-01' AND '2024-06-30'  -- date range
  AND discount_pct BETWEEN 5 AND 15;                     -- numeric range


-- ============================================================
-- SECTION 5: LIKE — Pattern matching
-- ============================================================
-- LIKE searches for a pattern inside a text column.
-- % matches any sequence of characters (before, after, or both).
-- _ matches exactly one character.
-- Use LIKE when you don't know the exact value.

SELECT DISTINCT customer_id, first_name, last_name, email, city
FROM `your_project.your_dataset.orders`
WHERE email LIKE '%email.com'     -- ends with 'email.com'
   OR city  LIKE 'New%'           -- starts with 'New'
   OR last_name LIKE '%son';      -- ends with 'son'


-- ============================================================
-- SECTION 6: ORDER BY + LIMIT
-- ============================================================
-- ORDER BY sorts the results.
-- ASC = smallest to largest (default). DESC = largest to smallest.
-- Sort by multiple columns by separating them with a comma.
-- LIMIT caps rows returned — use it for top/bottom N or previewing data.

SELECT order_id, first_name, segment, order_date, discount_pct
FROM `your_project.your_dataset.orders`
WHERE discount_pct IS NOT NULL
ORDER BY segment ASC,          -- primary sort: segment alphabetically
         discount_pct DESC     -- secondary sort: highest discount first
LIMIT 20;


-- ============================================================
-- SECTION 7: DISTINCT — Remove duplicates
-- ============================================================
-- DISTINCT returns only unique values — it removes duplicate rows.
-- Apply it to multiple columns to get unique combinations.
-- Inside COUNT(), it counts only unique values.

SELECT
    COUNT(DISTINCT customer_id) AS unique_customers,  -- count unique values
    COUNT(DISTINCT country)     AS unique_countries
FROM `your_project.your_dataset.orders`;

SELECT DISTINCT country, segment   -- unique combinations of two columns
FROM `your_project.your_dataset.orders`
ORDER BY country, segment;


-- ============================================================
-- SECTION 8: GROUP BY + Aggregate Functions
-- ============================================================
-- GROUP BY groups rows that share a value so you can aggregate them.
-- Aggregate functions: COUNT, SUM, AVG, MIN, MAX.
-- Every column in SELECT must either be in GROUP BY
-- or wrapped in an aggregate function.

SELECT
    category,
    COUNT(*)                             AS total_line_items,  -- count rows
    SUM(quantity)                        AS total_units,        -- sum values
    ROUND(SUM(quantity * unit_price), 2) AS total_revenue,     -- calculated sum
    ROUND(AVG(unit_price), 2)            AS avg_unit_price,    -- average
    MIN(unit_price)                      AS cheapest,          -- minimum
    MAX(unit_price)                      AS most_expensive     -- maximum
FROM `your_project.your_dataset.order_items`
GROUP BY category
ORDER BY total_revenue DESC;


-- ============================================================
-- SECTION 9: HAVING — Filtering after GROUP BY
-- ============================================================
-- WHERE filters rows BEFORE grouping.
-- HAVING filters groups AFTER aggregation.
-- You can use both in the same query: WHERE first, HAVING second.
-- Rule: if your filter references an aggregate function, use HAVING.

SELECT
    country,
    COUNT(*) AS completed_orders,
    ROUND(AVG(discount_pct), 1) AS avg_discount
FROM `your_project.your_dataset.orders`
WHERE status = 'completed'          -- filters rows BEFORE grouping
GROUP BY country
HAVING COUNT(*) > 5                 -- filters groups AFTER aggregation
ORDER BY completed_or