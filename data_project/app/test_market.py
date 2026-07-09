from app.extract.market_api import fetch_market_data


df = fetch_market_data()

print(df.head())

print(df.shape)

print(df.columns)