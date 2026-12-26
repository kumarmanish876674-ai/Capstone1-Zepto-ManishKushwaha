-- Q: top 3 SKUs per category by 4-week INR value (B3)
WITH sku_value AS (
    SELECT f.sku_id,
           m.sku_name,
           m.category,
           SUM(f.value_inr) AS value_inr
    FROM forecast_next4w f
    JOIN sku_master m ON f.sku_id = m.sku_id
    GROUP BY f.sku_id, m.sku_name, m.category
),
ranked AS (
    SELECT sku_id,
           sku_name,
           category,
           ROUND(value_inr, 0) AS value_inr,
           RANK() OVER (PARTITION BY category ORDER BY value_inr DESC) AS rank_in_category,
           ROUND(100.0 * value_inr / SUM(value_inr) OVER (PARTITION BY category), 1) AS share_pct
    FROM sku_value
)
SELECT category, rank_in_category, sku_id, sku_name, value_inr, share_pct
FROM ranked
WHERE rank_in_category <= 3
ORDER BY category, rank_in_category
