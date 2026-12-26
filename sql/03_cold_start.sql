-- Q: SKUs with fewer than 4 non-festive weeks in weeks 133-144 (E3a)
SELECT sku_id,
       COUNT(*) AS n_weeks
FROM weekly_demand
WHERE week_no BETWEEN 133 AND 144
  AND is_festive_week = 0
  AND weekly_units IS NOT NULL
GROUP BY sku_id
HAVING COUNT(*) < 4
ORDER BY sku_id
