// Categories
let
  Raw = Csv.Document(File.Contents(Folder & "/Categories.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
  Headers = Table.PromoteHeaders(Raw),
  NonBlank = Table.ReplaceValue(Headers,"",null,Replacer.ReplaceValue,Table.ColumnNames(Headers)),
  Typed = Table.TransformColumnTypes(NonBlank, {{"category", type text}, {"row_id", Int64.Type}}, "en-US")
in Typed

// Products
let
  Raw = Csv.Document(File.Contents(Folder & "/Products.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
  Headers = Table.PromoteHeaders(Raw),
  NonBlank = Table.ReplaceValue(Headers,"",null,Replacer.ReplaceValue,Table.ColumnNames(Headers)),
  Typed = Table.TransformColumnTypes(NonBlank, {{"key", type text}, {"title", type text}, {"category", type text}, {"row_id", Int64.Type}}, "en-US")
in Typed

// DimDate
let
  Raw = Csv.Document(File.Contents(Folder & "/DimDate.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
  Headers = Table.PromoteHeaders(Raw),
  NonBlank = Table.ReplaceValue(Headers,"",null,Replacer.ReplaceValue,Table.ColumnNames(Headers)),
  Typed = Table.TransformColumnTypes(NonBlank, {{"date", type date}, {"year", Int64.Type}, {"month", type text}, {"row_id", Int64.Type}}, "en-US")
in Typed

// ProductPriceHistory
let
  Raw = Csv.Document(File.Contents(Folder & "/ProductPriceHistory.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
  Headers = Table.PromoteHeaders(Raw),
  NonBlank = Table.ReplaceValue(Headers,"",null,Replacer.ReplaceValue,Table.ColumnNames(Headers)),
  Typed = Table.TransformColumnTypes(NonBlank, {{"source", type text}, {"timestamp", type text}, {"upc", type text}, {"title", type text}, {"category", type text}, {"raw_price", type text}, {"rating", Int64.Type}, {"stock", Int64.Type}, {"url", type text}, {"excluding", type text}, {"tax", type text}, {"availability_raw", type text}, {"description", type text}, {"reviews", Int64.Type}, {"date", type date}, {"gbp", type number}, {"availability", type text}, {"change", type number}, {"alert", Int64.Type}, {"outlier", Int64.Type}, {"segment", type text}, {"key", type text}, {"row_id", Int64.Type}}, "en-US")
in Typed

// ProductAvailabilityHistory
let
  Raw = Csv.Document(File.Contents(Folder & "/ProductAvailabilityHistory.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
  Headers = Table.PromoteHeaders(Raw),
  NonBlank = Table.ReplaceValue(Headers,"",null,Replacer.ReplaceValue,Table.ColumnNames(Headers)),
  Typed = Table.TransformColumnTypes(NonBlank, {{"key", type text}, {"date", type date}, {"stock", Int64.Type}, {"availability", type text}, {"row_id", Int64.Type}}, "en-US")
in Typed

// ScrapingRuns
let
  Raw = Csv.Document(File.Contents(Folder & "/ScrapingRuns.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
  Headers = Table.PromoteHeaders(Raw),
  NonBlank = Table.ReplaceValue(Headers,"",null,Replacer.ReplaceValue,Table.ColumnNames(Headers)),
  Typed = Table.TransformColumnTypes(NonBlank, {{"source", type text}, {"timestamp", type text}, {"count", Int64.Type}, {"reason", type text}, {"failed", Int64.Type}, {"row_id", Int64.Type}}, "en-US")
in Typed

// ScrapingErrors
let
  Raw = Csv.Document(File.Contents(Folder & "/ScrapingErrors.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
  Headers = Table.PromoteHeaders(Raw),
  NonBlank = Table.ReplaceValue(Headers,"",null,Replacer.ReplaceValue,Table.ColumnNames(Headers)),
  Typed = Table.TransformColumnTypes(NonBlank, {{"source", type text}, {"timestamp", type text}, {"error", type text}, {"row_id", Int64.Type}}, "en-US")
in Typed

// DataQualityResults
let
  Raw = Csv.Document(File.Contents(Folder & "/DataQualityResults.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
  Headers = Table.PromoteHeaders(Raw),
  NonBlank = Table.ReplaceValue(Headers,"",null,Replacer.ReplaceValue,Table.ColumnNames(Headers)),
  Typed = Table.TransformColumnTypes(NonBlank, {{"source", type text}, {"input_rows", Int64.Type}, {"accepted", Int64.Type}, {"removed", Int64.Type}, {"row_id", Int64.Type}}, "en-US")
in Typed
