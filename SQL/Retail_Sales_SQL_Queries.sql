CREATE DATABASE retail_sales;

USE retail_sales;

SELECT ROUND(SUM(Sales),2) AS Total_Sales
FROM superstore;

SELECT ROUND(SUM(Profit),2) AS Total_Profit
FROM superstore;

SELECT COUNT(*) AS Total_Orders
FROM superstore;

SELECT ROUND(AVG(Sales),2) AS Average_Sales
FROM superstore;

SELECT Region,
ROUND(SUM(Sales),2) AS Total_Sales
FROM superstore
GROUP BY Region
ORDER BY Total_Sales DESC;

SELECT Category,
ROUND(SUM(Profit),2) AS Total_Profit
FROM superstore
GROUP BY Category
ORDER BY Total_Profit DESC;

SELECT `Customer Name`,
ROUND(SUM(Sales),2) AS Total_Sales
FROM superstore
GROUP BY `Customer Name`
ORDER BY Total_Sales DESC
LIMIT 10;