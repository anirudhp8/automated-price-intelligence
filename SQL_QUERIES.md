# Analysis workbook

Execute analytics.sql one statement at a time in SQLite against output/analysis.db. Use sqlserver.sql only in an isolated SQL Server instance for a new demo database. Import generated CSVs in dependency order. T-SQL uses SUBSTRING in place of substr.

## 1. Which category has highest mean price?

Compare groups in descending order. The first row is the leading group. The source predicate keeps simulation separate.

```sql
SELECT category AS segment_key, avg(gbp) AS result FROM ProductPriceHistory WHERE source='Simulated' GROUP BY category ORDER BY result DESC, segment_key;
```

## 2. Which title has highest quote?

Compare groups in descending order. The first row is the leading group. The source predicate keeps simulation separate.

```sql
SELECT title AS segment_key, max(gbp) AS result FROM ProductPriceHistory WHERE source='Simulated' GROUP BY title ORDER BY result DESC, segment_key;
```

## 3. Which category has widest range?

Compare groups in descending order. The first row is the leading group. The source predicate keeps simulation separate.

```sql
SELECT category AS segment_key, max(gbp)-min(gbp) AS result FROM ProductPriceHistory WHERE source='Simulated' GROUP BY category ORDER BY result DESC, segment_key;
```

## 4. Which category triggers most alerts?

Compare groups in descending order. The first row is the leading group. The source predicate keeps simulation separate.

```sql
SELECT category AS segment_key, sum(alert) AS result FROM ProductPriceHistory WHERE source='Simulated' GROUP BY category ORDER BY result DESC, segment_key;
```

## 5. Which date had most unavailable offers?

Compare groups in descending order. The first row is the leading group. The source predicate keeps simulation separate.

```sql
SELECT date AS segment_key, sum(case when stock=0 then 1 else 0 end) AS result FROM ProductPriceHistory WHERE source='Simulated' GROUP BY date ORDER BY result DESC, segment_key;
```

## 6. Which segment dominates?

Compare groups in descending order. The first row is the leading group. The source predicate keeps simulation separate.

```sql
SELECT segment AS segment_key, count(*) AS result FROM ProductPriceHistory WHERE source='Simulated' GROUP BY segment ORDER BY result DESC, segment_key;
```

## 7. Which category has most outliers?

Compare groups in descending order. The first row is the leading group. The source predicate keeps simulation separate.

```sql
SELECT category AS segment_key, sum(outlier) AS result FROM ProductPriceHistory WHERE source='Simulated' GROUP BY category ORDER BY result DESC, segment_key;
```

## 8. Which title has steepest increase?

Compare groups in descending order. The first row is the leading group. The source predicate keeps simulation separate.

```sql
SELECT title AS segment_key, max(change) AS result FROM ProductPriceHistory WHERE source='Simulated' GROUP BY title ORDER BY result DESC, segment_key;
```

## 9. Which rating has most stock on average?

Compare groups in descending order. The first row is the leading group. The source predicate keeps simulation separate.

```sql
SELECT rating AS segment_key, avg(stock) AS result FROM ProductPriceHistory WHERE source='Simulated' GROUP BY rating ORDER BY result DESC, segment_key;
```

## 10. Which title fell furthest?

Compare groups in descending order. The first row is the leading group. The source predicate keeps simulation separate.

```sql
SELECT title AS segment_key, max(-change) AS result FROM ProductPriceHistory WHERE source='Simulated' GROUP BY title ORDER BY result DESC, segment_key;
```

## 11. Rating frequency by observation count

Compare groups in descending order. The first row is the leading group. The source predicate keeps simulation separate.

```sql
SELECT rating AS segment_key, count(*) AS result FROM ProductPriceHistory WHERE source='Simulated' GROUP BY rating ORDER BY result DESC, segment_key;
```

## 12. Highest price floor

Compare groups in descending order. The first row is the leading group. The source predicate keeps simulation separate.

```sql
SELECT category AS segment_key, min(gbp) AS result FROM ProductPriceHistory WHERE source='Simulated' GROUP BY category ORDER BY result DESC, segment_key;
```

## 13. Availability by price

Compare groups in descending order. The first row is the leading group. The source predicate keeps simulation separate.

```sql
SELECT availability AS segment_key, avg(gbp) AS result FROM ProductPriceHistory WHERE source='Simulated' GROUP BY availability ORDER BY result DESC, segment_key;
```

## 14. Period totals and neighbors

Trace the window partition and order before interpreting the result. Equal values can tie in a rank, while row_id provides a stable tie break.

```sql
WITH series AS (SELECT date, SUM(gbp) AS total FROM ProductPriceHistory WHERE source='Simulated' GROUP BY date) SELECT *, LAG(total) OVER(ORDER BY date) AS prior_total, LEAD(total) OVER(ORDER BY date) AS next_total, AVG(total) OVER(ORDER BY date ROWS BETWEEN 2 PRECEDING AND CURRENT ROW) AS rolling_mean FROM series;
```

## 15. Rank observations within date

Trace the window partition and order before interpreting the result. Equal values can tie in a rank, while row_id provides a stable tie break.

```sql
SELECT source,date,row_id, RANK() OVER(PARTITION BY source,date ORDER BY gbp DESC) AS position_rank, ROW_NUMBER() OVER(PARTITION BY source,date ORDER BY gbp DESC,row_id) AS tie_break FROM ProductPriceHistory;
```