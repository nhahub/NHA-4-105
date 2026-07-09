from app.extract.forex_api import fetch_forex

df = fetch_forex()

print(df.head())

print(df.shape)