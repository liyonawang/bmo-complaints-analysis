-- Q5: Month by month, what share of each bank's checking/savings complaints is about money access?
SELECT company,
       substr(date_received, 1, 7) AS month,
       COUNT(*) AS checking_savings,
       ROUND(100.0 * SUM(sub_issue IN (SELECT sub_issue FROM money_access_subissues)) / COUNT(*), 1) AS pct_money_access
FROM complaints
WHERE product = 'Checking or savings account'
  AND company IN (SELECT company FROM banks)
GROUP BY company, month
ORDER BY company, month
