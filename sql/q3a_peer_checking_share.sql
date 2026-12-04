-- Q3a: What share of each bank's complaints is about checking/savings accounts?
SELECT company,
       COUNT(*) AS total_complaints,
       SUM(product = 'Checking or savings account') AS checking_savings,
       ROUND(100.0 * SUM(product = 'Checking or savings account') / COUNT(*), 1) AS pct_checking_savings
FROM complaints
WHERE company IN (SELECT company FROM banks)
GROUP BY company
ORDER BY pct_checking_savings DESC
