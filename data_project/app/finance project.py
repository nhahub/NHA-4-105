from sqlalchemy import create_engine
import pandas as pd

from app.extract.gold_api import fetch_gold
from app.extract.crypto_api import fetch_crypto
from app.extract.inflation_api import fetch_inflation

gold_df = fetch_gold()
crypto_df = fetch_crypto()
inflation_df = fetch_inflation()

gold_df["date"] = pd.to_datetime(gold_df["date"])
crypto_df["date"] = pd.to_datetime(crypto_df["date"])
inflation_df["date"] = pd.to_datetime(inflation_df["date"])

min_date = min(
    gold_df["date"].min(),
    crypto_df["date"].min(),
    inflation_df["date"].min()
)

max_date = max(
    gold_df["date"].max(),
    crypto_df["date"].max(),
    inflation_df["date"].max()
)

all_dates = pd.DataFrame(
    {
        "date": pd.date_range(
            start=min_date,
            end=max_date,
            freq="D"
        )
    }
)

final_df = (
    all_dates
    .merge(gold_df, on="date", how="left")
    .merge(crypto_df, on="date", how="left")
    .merge(inflation_df, on="date", how="left")
)

final_df = final_df.ffill().bfill()

final_df.drop_duplicates(inplace=True)

final_df.sort_values(
    by="date",
    inplace=True
)

final_df.reset_index(
    drop=True,
    inplace=True
)

print(final_df.isnull().sum())

print(final_df.head())

connection_string = (
    "mssql+pyodbc://localhost\\SQLEXPRESS/market_warehouse?"
    "driver=ODBC+Driver+18+for+SQL+Server"
    "&trusted_connection=yes"
    "&TrustServerCertificate=yes"
)

engine = create_engine(connection_string)

final_df.to_sql(
    "market_data",
    con=engine,
    if_exists="replace",
    index=False
)

print("DONE")