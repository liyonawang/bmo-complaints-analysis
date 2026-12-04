-- Q4: How do banks respond to complaints? (closed complaints only)
SELECT company,
       COUNT(*) AS closed_complaints,
       ROUND(100.0 * SUM(timely_response = 'Yes') / COUNT(*), 1) AS pct_timely,
       ROUND(100.0 * SUM(company_response_to_consumer = 'Closed with monetary relief') / COUNT(*), 1) AS pct_monetary_relief,
       ROUND(100.0 * SUM(company_response_to_consumer IN ('Closed with monetary relief',
                                                          'Closed with non-monetary relief')) / COUNT(*), 1) AS pct_any_relief,
       ROUND(100.0 * SUM(company_response_to_consumer = 'Closed with explanation') / COUNT(*), 1) AS pct_explanation_only
FROM complaints
WHERE company_response_to_consumer <> 'In progress'
  AND company IN (SELECT company FROM banks)
GROUP BY company
ORDER BY pct_any_relief DESC
