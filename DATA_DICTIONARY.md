# Field reference

See KPI_DEFINITIONS.md for derived values. Types refer to SQL Server imports. row_id identifies a row within a refresh.

## Categories · 5 rows

Field | Storage | Example
---|---|---
category | NVARCHAR(200) | Science
row_id | BIGINT | 0
## Products · 181 rows

Field | Storage | Example
---|---|---
key | NVARCHAR(200) | Simulated-S0
title | NVARCHAR(MAX) | Volume 0
category | NVARCHAR(200) | Science
row_id | BIGINT | 0
## DimDate · 730 rows

Field | Storage | Example
---|---|---
date | DATE | 2025-01-01
year | BIGINT | 2025
month | NVARCHAR(200) | 2025-01
row_id | BIGINT | 0
## ProductPriceHistory · 4321 rows

Field | Storage | Example
---|---|---
source | NVARCHAR(200) | Simulated
timestamp | NVARCHAR(200) | 2025-01-05
upc | NVARCHAR(200) | S0
title | NVARCHAR(MAX) | Volume 0
category | NVARCHAR(200) | Science
raw_price | NVARCHAR(200) | £39.20
rating | BIGINT | 1
stock | BIGINT | 11
url | NVARCHAR(MAX) | None
excluding | NVARCHAR(200) | None
tax | NVARCHAR(200) | None
availability_raw | NVARCHAR(200) | None
description | NVARCHAR(MAX) | None
reviews | BIGINT | None
date | DATE | 2025-01-05
gbp | FLOAT | 39.2
availability | NVARCHAR(200) | In stock
change | FLOAT | None
alert | BIGINT | 0
outlier | BIGINT | 0
segment | NVARCHAR(200) | Premium
key | NVARCHAR(200) | Simulated-S0
row_id | BIGINT | 0
## ProductAvailabilityHistory · 4321 rows

Field | Storage | Example
---|---|---
key | NVARCHAR(200) | Simulated-S0
date | DATE | 2025-01-05
stock | BIGINT | 11
availability | NVARCHAR(200) | In stock
row_id | BIGINT | 0
## ScrapingRuns · 2 rows

Field | Storage | Example
---|---|---
source | NVARCHAR(200) | Fixture
timestamp | NVARCHAR(200) | 2026-12-17T11:04:23.045637+00:00
count | BIGINT | 0
reason | NVARCHAR(200) | finished
failed | BIGINT | 0
row_id | BIGINT | 0
## ScrapingErrors · 0 rows

Field | Storage | Example
---|---|---
source | NVARCHAR(200) | —
timestamp | NVARCHAR(200) | —
error | NVARCHAR(MAX) | —
row_id | BIGINT | —
## DataQualityResults · 2 rows

Field | Storage | Example
---|---|---
source | NVARCHAR(200) | Fixture
input_rows | BIGINT | 1
accepted | BIGINT | 1
removed | BIGINT | 0
row_id | BIGINT | 0
