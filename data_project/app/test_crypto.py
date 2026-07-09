from app.extract.crypto_api import fetch_crypto

df = fetch_crypto()

print(df.head())

print(df.shape)