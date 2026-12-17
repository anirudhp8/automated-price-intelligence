# Power BI Desktop build and control totals

Use the CSV files in output after running pipeline.py. The sample directory contains only short extracts. These instructions and expressions have been checked against the exported schema. Desktop rendering and DAX evaluation still need validation.

## Import and relationships

1. In Power Query choose Manage Parameters → New Parameter. Set Folder to the absolute path to output as Text, with no trailing slash. Disable automatic relationship detection.
2. Create a blank query for each block below. Copy the corresponding block of model.m into Advanced Editor, including let through in Typed. Give it the exact table name. Apply and check row counts.
3. Load theme.json from View → Themes. Mark DimDate as a date table on date. Use month (YYYY-MM) for period charts and date for time intelligence. Disable automatic date hierarchies.
4. Create active single-direction relationships exactly as listed. Each lookup filters the fact on the same named column. Leave all other tables disconnected.
5. Add each expression in measures.dax separately with New measure. Use whole numbers for counts, two decimals for currency and percentages for ratios. Hide row_id and raw numeric IDs from default aggregation.

Tables in query order — Categories, Products, DimDate, ProductPriceHistory, ProductAvailabilityHistory, ScrapingRuns, ScrapingErrors, DataQualityResults.

One | Many | Key
---|---|---
Categories | Products | category
DimDate | ProductPriceHistory | date
Products | ProductPriceHistory | key
Products | ProductAvailabilityHistory | key
DimDate | ProductAvailabilityHistory | date

## Report canvas

Use 16:9. Place page title and slicers in the top strip, four cards below, two chart panels side by side and a drill-through table along the bottom. Add date and row_id to the table with Do not summarize. The figures below come from SQLite. Apply the stated filters before comparing. Use Reset filters before each page test.

Require a single ProductPriceHistory[source] on price pages and select Simulated for the controls. Set a separate source slicer on each audit table. Quantities are latest-day counts. Full-period price statistics use all daily observations. Run fixture.ps1 once for the offline monitoring example. Historical run counts depend on local use.

## 1. Market Overview

Table **ProductPriceHistory**. Filter — source='Simulated'.

Cards — Distinct upc (180.00) · Mean gbp (31.81) · Total stock (1,147.00) · Total alert (1,540.00).

Left panel — bar chart with category on axis and Average of gbp.

Right panel — line chart with date on axis and Average of gbp. Use the calendar axis. Exclude blank forecast periods for a demand comparison.

## 2. Product Explorer

Table **ProductPriceHistory**. Filter — source='Simulated'.

Cards — Distinct upc (180.00) · Mean gbp (31.81).

Left panel — bar chart with title on axis and Average of gbp.

Right panel — column chart with rating on axis and Count of upc.

## 3. Category Analysis

Table **ProductPriceHistory**. Filter — source='Simulated'.

Cards — Distinct upc (180.00) · Mean gbp (31.81) · Total outlier (16.00).

Left panel — clustered column chart with GBP bins of width 5 on axis, category legend and Offers as values.

Right panel — column chart with segment on axis and Count of upc.

## 4. Price History

Table **ProductPriceHistory**. Filter — source='Simulated'.

Cards — Mean gbp (31.81) · Mean change (0.59%) · Total alert (1,540.00).

Left panel — line chart with date on axis and Average of gbp. Use the calendar axis. Exclude blank forecast periods for a demand comparison.

Right panel — bar chart with category on axis and Average of change.

## 5. Price Change Alerts

Table **ProductPriceHistory**. Filter — source='Simulated' AND alert=1.

Cards — Total alert (1,540.00) · Mean change (2.15%).

Left panel — line chart with date on axis and Sum of alert. Use the calendar axis. Exclude blank forecast periods for a demand comparison.

Right panel — bar chart with category on axis and Sum of alert.

## 6. Availability Analysis

Table **ProductPriceHistory**. Filter — source='Simulated' AND date='2025-06-15'.

Cards — Total stock (1,147.00) · Distinct upc (180.00).

Left panel — column chart with availability on axis and Count of upc.

Right panel — bar chart with category on axis and Sum of stock.

## 7. Scraping Monitoring

Table **ScrapingRuns**. Filter — source='Fixture'.

Cards — Sum of count (1.00) · Sum of failed (0.00).

Left panel — bar chart with timestamp on axis and Sum of count.

## 8. Data Quality

Table **DataQualityResults**. Filter — source='Simulated'.

Cards — Sum of input_rows (4,320.00) · Sum of accepted (4,320.00) · Sum of removed (0.00).

Left panel — bar chart with source on axis and Sum of accepted, removed.

## Refresh

Rebuild the pipeline with Excel closed, refresh all queries, confirm the source filter and compare these totals. When the numbers differ, check calendar scope, relationship direction and hidden visual filters first.
