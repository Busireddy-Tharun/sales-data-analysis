-- Sales Data Analysis Project

-- 1. View all sales records
SELECT *
FROM sales_data;

-- 2. Calculate total sales
SELECT SUM(Sales) AS Total_Sales
FROM sales_data;

-- 3. Find total number of orders
SELECT COUNT(*) AS Total_Orders
FROM sales_data;
