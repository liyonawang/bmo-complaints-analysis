-- Q3b: Within checking/savings, what share is about "money access"?
-- "Money access" = our grouping of 4 sub-issues (listed in the money_access_subissues table)
SELECT company,
       COUNT(*) AS checking_savings,
       ROUND(100.0 * SUM(sub_issue = 'Deposits and withdrawals') / COUNT(*), 1) AS pct_deposits_withdrawals,
       ROUND(100.0 * SUM(sub_issue IN (SELECT sub_issue FROM money_access_subissues)) / COUNT(*), 1) AS pct_money_access
FROM complaints
WHERE product = 'Checking or savings account'
  AND company IN (SELECT company FROM banks)
GROUP BY company
ORDER BY pct_money_access DESC
