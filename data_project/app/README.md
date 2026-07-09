# Financial Market Data Warehouse

## Project Overview

This project is a financial data engineering pipeline that extracts, transforms, cleans, validates, and loads real-world financial market data into a SQL Server data warehouse.

The pipeline integrates multiple APIs including:

- Yahoo Finance
- FRED API
- LiveCoinWatch API

The dataset contains daily synchronized market data from 2017 to 2025 with over 900,000 rows and multiple engineered financial indicators.

---

# ETL Pipeline

## Extract
- Stock Market Data
- Cryptocurrency Data
- Gold Prices
- Inflation Data
- Forex Data

## Transform
- Data Cleaning
- Missing Value Handling
- Duplicate Removal
- Feature Engineering
- Technical Indicators

## Load
- SQL Server Data Warehouse
- CSV Export

---

# Dataset Statistics

| Metric | Value |
|---|---|
| Total Rows | 961,502 |
| Total Columns | 17 |
| Frequency | Daily |
| Date Range | 2017–2025 |
| Database | SQL Server |

---

# Data Dictionary

| Column Name | Data Type | Description | Example |
|---|---|---|---|
| date | datetime | Trading date | 2024-01-01 |
| symbol | string | Stock ticker symbol | AAPL |
| open | float | Opening price | 180.50 |
| high | float | Highest daily price | 182.10 |
| low | float | Lowest daily price | 179.90 |
| close | float | Closing price | 181.25 |
| volume | integer | Trading volume | 5000000 |
| daily_return | float | Daily percentage return | 0.02 |
| moving_avg_7 | float | 7-day moving average | 178.45 |
| moving_avg_30 | float | 30-day moving average | 175.12 |
| volatility | float | Rolling volatility | 0.15 |
| RSI | float | Relative Strength Index | 65.3 |
| MACD | float | MACD indicator | 1.25 |
| MACD_signal | float | MACD signal line | 1.10 |
| asset_type | string | Asset type | stock |
| gold_price | float | Daily gold price | 2629.2 |
| inflation_rate | float | Inflation rate/index | 316.5 |

---

# Technical Indicators

## RSI
Relative Strength Index used to detect overbought and oversold conditions.

## MACD
Moving Average Convergence Divergence indicator used for trend analysis.

## Volatility
Measures market risk and price fluctuations.

---

# Data Cleaning Steps

- Forward Fill Missing Values
- Backward Fill Missing Values
- Remove Duplicate Rows
- Date Synchronization
- Data Type Validation

---

# Technologies Used

- Python
- Pandas
- SQLAlchemy
- SQL Server
- yFinance
- FRED API
- LiveCoinWatch API

---

# Final Output

- Cleaned Financial Dataset
- SQL Server Data Warehouse
- CSV Export
- Feature Engineered Data