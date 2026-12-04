-- Q1a: Which products do BMO customers complain about most?
SELECT product,
       COUNT(*) AS complaints,
       ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 1) AS pct
FROM complaints
WHERE company = 'BMO BANK NATIONAL ASSOCIATION'
GROUP BY product
ORDER BY complaints DESC
