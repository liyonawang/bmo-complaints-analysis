-- Q1b: What are BMO's top 10 complaint issues?
SELECT issue,
       COUNT(*) AS complaints,
       ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 1) AS pct
FROM complaints
WHERE company = 'BMO BANK NATIONAL ASSOCIATION'
GROUP BY issue
ORDER BY complaints DESC
LIMIT 10
