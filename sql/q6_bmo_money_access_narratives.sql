-- Q6: How many BMO money-access complaints include a written story (narrative) we could read next?
SELECT COUNT(*) AS money_access_complaints,
       SUM(has_narrative) AS with_narrative
FROM complaints
WHERE company = 'BMO BANK NATIONAL ASSOCIATION'
  AND product = 'Checking or savings account'
  AND sub_issue IN (SELECT sub_issue FROM money_access_subissues)
