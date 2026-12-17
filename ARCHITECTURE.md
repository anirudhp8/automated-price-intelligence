# Local architecture

```mermaid
flowchart LR
  A["Scrapy JSON lines and seeded weekly prices"] --> B["model.py"] --> C["pipeline.py"]
  C --> D[(SQLite)] --> E[Streamlit]
  C --> F[Excel]
  C --> G[CSV for Power BI]
```

Data access stays in the pipeline. app.py reads a database snapshot keyed by file modification time. reporting.py builds independent Excel sheets. A temporary database is promoted after the relational load succeeds. CSVs and workbook publish separately, so check all outputs after an interrupted run.

Price and availability histories use one source-specific product key per UTC day. Products keeps the latest title and category per key. Categories has one row per normalized label. Runs logs executions, errors logs individual failures and quality summarizes input by source. Keep audit tables disconnected.