# Automated Price Intelligence and Market Monitoring

Monitor product prices and availability with offline Scrapy fixtures and a clearly labelled simulated history. 4,320 simulated weekly observations for 180 titles across 24 dates, plus an optional local fixture. Live collection is optional and isolated from the simulation.

**Scrapy · daily deduplication · price alerts**  
Python 3.11 · pandas · NumPy · SQLite · SQL Server · Streamlit · Plotly · Excel · Power BI assets

![Overview of the running application](docs/screenshots/01.png)

## What the data shows

History averaged GBP 33.21 and Science had 327 alert observations. Inspect repeated moves by UPC before inferring a broader change.

Search for Volume 173 in the simulated history. Compare adjacent quotes with the 10% alert threshold. [Review the calculations](BUSINESS_INSIGHTS.md).

## Quick start

From the repository root in PowerShell with Python 3.11 installed, run

~~~powershell
.\setup.ps1
.\run_tests.ps1
.\run_dashboard.ps1
~~~

Open [the local dashboard](http://127.0.0.1:8503) and stop with Ctrl+C. Setup installs into .venv and builds the offline demo. Run **.\run_pipeline.ps1** to refresh output/analysis.db, CSV exports and output/report.xlsx. Close Excel first. Use `.\fixture.ps1` to populate the offline collection log. A live crawl is optional and requires network access.

## How it works

Scrapy parses catalogue details and writes immutable JSON lines. The pipeline validates prices and calculates changes within each source and product. The pipeline writes a keyed SQLite database for Streamlit and exports analysis tables for Excel and Power BI.

![Price Change Alerts](docs/screenshots/05.png)

## Validation and scope

Run the business-rule and schema tests after generating the synthetic data. [Page gallery](docs/screenshots/)

The optional collector targets Books to Scrape. The live check was limited to two book details. Markup changes can invalidate selectors. Add monitored schema checks and retry queues before scheduled use. Native Power BI rendering remains unverified.

[Setup](SETUP_GUIDE.md) · [Architecture](ARCHITECTURE.md) · [Data model](DATABASE_DESIGN.md) · [Dictionary](DATA_DICTIONARY.md) · [KPI rules](KPI_DEFINITIONS.md) · [SQLite queries](analytics.sql) · [SQL Server queries](analytics_sqlserver.sql) · [Power BI build](POWER_BI_STEP_BY_STEP.md) · [Excel reporting](ADVANCED_EXCEL_GUIDE.md)

[Aniruddh Pandey](https://github.com/anirudhp8)
