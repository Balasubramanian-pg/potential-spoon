-- ============================================================
-- SQL FOR DATA ANALYSTS — WORKING FILE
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


-- ============================================================
-- SECTION 2: WHERE — Filtering rows
-- ============================================================
-- WHERE filters rows before they are returned.
-- Common operators: =, !=, >, <, >=, <=
-- Combine multiple conditions with AND / OR.
-- Use parentheses to control the order of evaluation with OR.


-- ============================================================
-- SECTION 3: IN / NOT IN
-- ============================================================
-- IN is a cleaner way to filter against a list of values.
-- It replaces multiple OR conditions.
-- NOT IN excludes those values.
-- Both work with strings, numbers, and dates.


-- ============================================================
-- SECTION 4: BETWEEN
-- ============================================================
-- BETWEEN filters values within a range (inclusive on both ends).
-- Works with numbers, dates, and strings.
-- Equivalent to: col >= lower AND col <= upper.


-- ============================================================
-- SECTION 5: LIKE — Pattern matching
-- ============================================================
-- LIKE searches for a pattern inside a text column.
-- % matches any sequence of characters (before, after, or both).
-- _ matches exactly one character.
-- Use LIKE when you don't know the exact value.


-- ============================================================
-- SECTION 6: ORDER BY + LIMIT
-- ============================================================
-- ORDER BY sorts the results.
-- ASC = smallest to largest (default). DESC = largest to smallest.
-- Sort by multiple columns by separating them with a comma.
-- LIMIT caps rows returned — use it for top/bottom N or previewing data.


-- ============================================================
-- SECTION 7: DISTINCT — Remove duplicates
-- ============================================================
-- DISTINCT returns only unique values — it removes duplicate rows.
-- Apply it to multiple columns to get unique combinations.
-- Inside COUNT(), it counts only unique values.


-- ============================================================
-- SECTION 8: GROUP BY + Aggregate Functions
-- ============================================================
-- GROUP BY groups rows that share a value so you can aggregate them.
-- Aggregate functions: COUNT, SUM, AVG, MIN, MAX.
-- Every c