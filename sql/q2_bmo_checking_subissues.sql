-- Q2: Within BMO checking/savings complaints, what are the specific problems?
SELECT issue,
       COALESCE(sub_issue, '(none given)') AS sub_issue,
       COUNT(*) AS complaints,
       ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 1) AS pct
FROM complaints
WHERE company = 'BMO BANK NATIONAL ASSOCIATION'
  AND product = 'Checking or savings account'
GROUP BY issue, sub_issue
ORDER BY complaints DESC
LIMIT 12
