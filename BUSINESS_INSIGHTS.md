# Findings from the seeded demonstration

[Independent control totals](controls.md)

Run the numbered statements in analytics.sql against output/analysis.db. Results show the leading group with ties broken by key. All inferences are hypotheses.

## 1. Which category has highest mean price?

Grouping by category and ranking avg(gbp) gives **History** at **33.2103**. High base prices could explain the pattern. Check premium mix. The synthetic ranking cannot establish cause or commercial impact.

## 2. Which title has highest quote?

Grouping by title and ranking max(gbp) gives **Volume 173** at **62.2500**. High reference price could explain the pattern. Check premium segment. The synthetic ranking cannot establish cause or commercial impact.

## 3. Which category has widest range?

Grouping by category and ranking max(gbp)-min(gbp) gives **Art** at **54.1900**. Mixed product tiers could explain the pattern. Split by price band. The synthetic ranking cannot establish cause or commercial impact.

## 4. Which category triggers most alerts?

Grouping by category and ranking sum(alert) gives **Science** at **327.0000**. Random fluctuations could explain the pattern. Review volatile products. The synthetic ranking cannot establish cause or commercial impact.

## 5. Which date had most unavailable offers?

Grouping by date and ranking sum(case when stock=0 then 1 else 0 end) gives **2025-01-26** at **17.0000**. Low stock could explain the pattern. Check inventory feed. The synthetic ranking cannot establish cause or commercial impact.

## 6. Which segment dominates?

Grouping by segment and ranking count(*) gives **Core** at **1,968.0000**. Band widths could explain the pattern. Compare product counts. The synthetic ranking cannot establish cause or commercial impact.

## 7. Which category has most outliers?

Grouping by category and ranking sum(outlier) gives **Fiction** at **5.0000**. Extreme quotes could explain the pattern. Inspect source values. The synthetic ranking cannot establish cause or commercial impact.

## 8. Which title has steepest increase?

Grouping by title and ranking max(change) gives **Volume 31** at **0.4765**. Low prior quote could explain the pattern. Validate price change. The synthetic ranking cannot establish cause or commercial impact.

## 9. Which rating has most stock on average?

Grouping by rating and ranking avg(stock) gives **1** at **7.1242**. Stock variation could explain the pattern. Check supply mix. The synthetic ranking cannot establish cause or commercial impact.

## 10. Which title fell furthest?

Grouping by title and ranking max(-change) gives **Volume 39** at **0.3165**. High prior quote could explain the pattern. Review markdowns. The synthetic ranking cannot establish cause or commercial impact.
