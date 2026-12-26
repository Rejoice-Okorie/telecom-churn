-- Table: customers (load data/telco.csv). SQLite syntax.
SELECT Contract,
       COUNT(*) AS customers,
       ROUND(AVG(Churn = 'Yes') * 100, 1) AS churn_rate_pct,
       ROUND(SUM(CASE WHEN Churn = 'Yes' THEN MonthlyCharges ELSE 0 END)) AS monthly_revenue_lost
FROM customers
GROUP BY Contract
ORDER BY monthly_revenue_lost DESC;
