# Relationships

Price and availability histories use one source-specific product key per UTC day. Products keeps the latest title and category per key. Categories has one row per normalized label. Runs logs executions, errors logs individual failures and quality summarizes input by source. Keep audit tables disconnected.

```mermaid
erDiagram
    Categories ||--o{ Products : "category"
    DimDate ||--o{ ProductPriceHistory : "date"
    Products ||--o{ ProductPriceHistory : "key"
    Products ||--o{ ProductAvailabilityHistory : "key"
    DimDate ||--o{ ProductAvailabilityHistory : "date"
```

Filter from the unique dimension to the many side. Keep unmapped and invalid rows visible. SQLite uses row_id unique indexes and date indexes. The SQL Server import schema enforces the illustrated dimension references. Load dimensions first in script order. Use a fresh database and map CSV headers explicitly. Compare an indexed date range to filtering on YEAR(date) in the actual plan. Avoid functions on indexed columns.
