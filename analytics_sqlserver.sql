-- Which category has highest mean price?
SELECT category AS segment_key, avg(gbp) AS result FROM ProductPriceHistory WHERE source='Simulated' GROUP BY category ORDER BY result DESC, segment_key;

-- Which title has highest quote?
SELECT title AS segment_key, max(gbp) AS result FROM ProductPriceHistory WHERE source='Simulated' GROUP BY title ORDER BY result DESC, segment_key;

-- Which category has widest range?
SELECT category AS segment_key, max(gbp)-min(gbp) AS result FROM ProductPriceHistory WHERE source='Simulated' GROUP BY category ORDER BY result DESC, segment_key;

-- Which category triggers most alerts?
SELECT category AS segment_key, sum(alert) AS result FROM ProductPriceHistory WHERE source='Simulated' GROUP BY category ORDER BY result DESC, segment_key;

-- Which date had most unavailable offers?
SELECT date AS segment_key, sum(case when stock=0 then 1 else 0 end) AS result FROM ProductPriceHistory WHERE source='Simulated' GROUP BY date ORDER BY result DESC, segment_key;

-- Which segment dominates?
SELECT segment AS segment_key, count(*) AS result FROM ProductPriceHistory WHERE source='Simulated' GROUP BY segment ORDER BY result DESC, segment_key;

-- Which category has most outliers?
SELECT category AS segment_key, sum(outlier) AS result FROM ProductPriceHistory WHERE source='Simulated' GROUP BY category ORDER BY result DESC, segment_key;

-- Which title has steepest increase?
SELECT title AS segment_key, max(change) AS result FROM ProductPriceHistory WHERE source='Simulated' GROUP BY title ORDER BY result DESC, segment_key;

-- Which rating has most stock on average?
SELECT rating AS segment_key, avg(1.0*stock) AS result FROM ProductPriceHistory WHERE source='Simulated' GROUP BY rating ORDER BY result DESC, segment_key;

-- Which title fell furthest?
SELECT title AS segment_key, max(-change) AS result FROM ProductPriceHistory WHERE source='Simulated' GROUP BY title ORDER BY result DESC, segment_key;

-- Rating frequency by observation count
SELECT rating AS segment_key, count(*) AS result FROM ProductPriceHistory WHERE source='Simulated' GROUP BY rating ORDER BY result DESC, segment_key;

-- Highest price floor
SELECT category AS segment_key, min(gbp) AS result FROM ProductPriceHistory WHERE source='Simulated' GROUP BY category ORDER BY result DESC, segment_key;

-- Availability by price
SELECT availability AS segment_key, avg(gbp) AS result FROM ProductPriceHistory WHERE source='Simulated' GROUP BY availability ORDER BY result DESC, segment_key;

-- Period totals and neighbors
WITH series AS (SELECT date, SUM(gbp) AS total FROM ProductPriceHistory WHERE source='Simulated' GROUP BY date) SELECT *, LAG(total) OVER(ORDER BY date) AS prior_total, LEAD(total) OVER(ORDER BY date) AS next_total, AVG(1.0*total) OVER(ORDER BY date ROWS BETWEEN 2 PRECEDING AND CURRENT ROW) AS rolling_mean FROM series;

-- Rank observations within date
SELECT source,date,row_id, RANK() OVER(PARTITION BY source,date ORDER BY gbp DESC) AS position_rank, ROW_NUMBER() OVER(PARTITION BY source,date ORDER BY gbp DESC,row_id) AS tie_break FROM ProductPriceHistory;