from sqlalchemy import create_engine
import pandas as pd
import os
from dotenv import load_dotenv

# =========================================
# IMPORT APIs
# =========================================

from app.extract.gold_api import fetch_gold
from app.extract.crypto_api import fetch_crypto
from app.extract.inflation_api import fetch_inflation
from app.extract.market_api import fetch_market_data
from app.extract.forex_api import fetch_forex


# =========================================
# LOAD ENV VARIABLES
# =========================================

load_dotenv()

connection_string = os.getenv("DB_CONNECTION_STRING")

assert connection_string, "DB_CONNECTION_STRING not found in .env!"


# =========================================
# EXTRACT DATA
# =========================================

print("Loading Gold Data...")
gold_df = fetch_gold()

print("Loading Crypto Data...")
crypto_df = fetch_crypto()

print("Loading Inflation Data...")
inflation_df = fetch_inflation()

print("Loading Stock Market Data...")
market_df = fetch_market_data()

print("Loading Forex Data...")
forex_df = fetch_forex()


# =========================================
# VALIDATION
# =========================================

assert not gold_df.empty, "Gold data is empty!"
assert not crypto_df.empty, "Crypto data is empty!"
assert not inflation_df.empty, "Inflation data is empty!"
assert not market_df.empty, "Market data is empty!"
assert not forex_df.empty, "Forex data is empty!"


# =========================================
# DATE CONVERSION
# =========================================

gold_df["date"] = pd.to_datetime(gold_df["date"])
crypto_df["date"] = pd.to_datetime(crypto_df["date"])
inflation_df["date"] = pd.to_datetime(inflation_df["date"])
market_df["date"] = pd.to_datetime(market_df["date"])
forex_df["date"] = pd.to_datetime(forex_df["date"])


# =========================================
# MERGE DATA
# =========================================

final_df = (
    market_df
    .merge(gold_df, on="date", how="left")
    .merge(inflation_df, on="date", how="left")
)


# =========================================
# CLEANING
# =========================================

# Fill missing values
final_df = final_df.ffill().bfill()

# Remove duplicates
final_df.drop_duplicates(inplace=True)

# Sort data
final_df.sort_values(
    by=["symbol", "date"],
    inplace=True
)

# Reset index
final_df.reset_index(
    drop=True,
    inplace=True
)


# =========================================
# DATA VALIDATION
# =========================================

print("\nFINAL DATASET INFO:")
print(final_df.shape)

print("\nCOLUMNS:")
print(final_df.columns)

print("\nNULL VALUES:")
print(final_df.isnull().sum())

print("\nDUPLICATES:")
print(final_df.duplicated().sum())

print("\nDATA TYPES:")
print(final_df.dtypes)

print("\nDESCRIBE:")
print(final_df.describe())

print("\nINFO:")
print(final_df.info())

print("\nSAMPLE:")
print(final_df.head())


# =========================================
# CONNECT TO SQL SERVER
# =========================================

print("\nConnecting to SQL Server...")

engine = create_engine(connection_string)

print("Uploading data to SQL Server...")


# =========================================
# LOAD TO SQL SERVER
# =========================================

final_df.to_sql(
    "market_data",
    con=engine,
    if_exists="replace",
    index=False,
    chunksize=5000
)

print("\nDONE SUCCESSFULLY!")