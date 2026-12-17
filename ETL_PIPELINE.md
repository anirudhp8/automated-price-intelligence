# From source to report

1. Read config.json and prepare Scrapy JSON lines and seeded weekly prices.
2. In model.py build typed DataFrames and apply the rules below.
3. In pipeline.py create keyed tables, insert dimensions before facts, index dates and export CSVs. Check referential integrity with test_schema.py.
4. Review output/report.xlsx and in a disposable clean offline clone, run assets.py to refresh documentation and sample extracts from the demo only.

Each run appends raw JSON lines. Rebuilds keep the last observation per source, UPC and UTC date. Simulated, Fixture and Collected are independent sources. The product key includes source. Price is tax-inclusive GBP. Rows need a positive price, valid date, title, UPC and rating from one through five. Missing category becomes Unknown. Missing quantity is unknown availability.

Change is current price divided by previous observed price minus one. The first observation stays blank. The alert threshold applies to absolute fractional change. A statistical outlier is over two sample standard deviations from its source, day and category mean. Budget runs through GBP 15, Core through GBP 35. Higher quotes are Premium. Cards summarize observations across selected dates. Select one date to read stock as a point-in-time quantity.

Run .\fixture.ps1 to append a local HTML example. Optional .\collect.ps1 contacts books.toscrape.com and refreshes history. Check site permission first. Use the default offline workflow for demonstrations. Inspect output/runs.jsonl and output/errors.jsonl after a collection. Zero items require investigation even if the spider finished.