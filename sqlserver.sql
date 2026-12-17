CREATE DATABASE [DemoProductPriceHistory];
GO
USE [DemoProductPriceHistory];
GO
CREATE TABLE [Categories] (
  [category] NVARCHAR(200) UNIQUE,
  [row_id] BIGINT PRIMARY KEY
);
CREATE TABLE [Products] (
  [key] NVARCHAR(200) UNIQUE,
  [title] NVARCHAR(MAX),
  [category] NVARCHAR(200) REFERENCES [Categories]([category]),
  [row_id] BIGINT PRIMARY KEY
);
CREATE TABLE [DimDate] (
  [date] DATE UNIQUE,
  [year] BIGINT,
  [month] NVARCHAR(200),
  [row_id] BIGINT PRIMARY KEY
);
CREATE TABLE [ProductPriceHistory] (
  [source] NVARCHAR(200),
  [timestamp] NVARCHAR(200),
  [upc] NVARCHAR(200),
  [title] NVARCHAR(MAX),
  [category] NVARCHAR(200),
  [raw_price] NVARCHAR(200),
  [rating] BIGINT,
  [stock] BIGINT,
  [url] NVARCHAR(MAX),
  [excluding] NVARCHAR(200),
  [tax] NVARCHAR(200),
  [availability_raw] NVARCHAR(200),
  [description] NVARCHAR(MAX),
  [reviews] BIGINT,
  [date] DATE REFERENCES [DimDate]([date]),
  [gbp] FLOAT,
  [availability] NVARCHAR(200),
  [change] FLOAT,
  [alert] BIGINT,
  [outlier] BIGINT,
  [segment] NVARCHAR(200),
  [key] NVARCHAR(200) REFERENCES [Products]([key]),
  [row_id] BIGINT PRIMARY KEY
);
CREATE INDEX ix_ProductPriceHistory ON [ProductPriceHistory]([date]);
CREATE TABLE [ProductAvailabilityHistory] (
  [key] NVARCHAR(200) REFERENCES [Products]([key]),
  [date] DATE REFERENCES [DimDate]([date]),
  [stock] BIGINT,
  [availability] NVARCHAR(200),
  [row_id] BIGINT PRIMARY KEY
);
CREATE INDEX ix_ProductAvailabilityHistory ON [ProductAvailabilityHistory]([date]);
CREATE TABLE [ScrapingRuns] (
  [source] NVARCHAR(200),
  [timestamp] NVARCHAR(200),
  [count] BIGINT,
  [reason] NVARCHAR(200),
  [failed] BIGINT,
  [row_id] BIGINT PRIMARY KEY
);
CREATE TABLE [ScrapingErrors] (
  [source] NVARCHAR(200),
  [timestamp] NVARCHAR(200),
  [error] NVARCHAR(MAX),
  [row_id] BIGINT PRIMARY KEY
);
CREATE TABLE [DataQualityResults] (
  [source] NVARCHAR(200),
  [input_rows] BIGINT,
  [accepted] BIGINT,
  [removed] BIGINT,
  [row_id] BIGINT PRIMARY KEY
);
GO
CREATE VIEW dbo.overview AS SELECT * FROM dbo.[ProductPriceHistory];
GO
CREATE PROCEDURE dbo.ReviewPeriod @start DATE,@stop DATE AS SELECT * FROM dbo.overview WHERE [date]>=@start AND [date]<@stop;
GO

