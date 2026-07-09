import requests
import pandas as pd
from dotenv import load_dotenv
import os


load_dotenv()

API_KEY = os.getenv("LIVECOINWATCH_API_KEY")


def fetch_crypto():

    coins = [
        "BTC",
        "ETH",
        "BNB",
        "SOL",
        "XRP",
        "ADA",
        "DOGE",
        "AVAX",
        "DOT",
        "MATIC",
        "TRX",
        "LINK",
        "LTC",
        "BCH",
        "ATOM",
        "XLM",
        "UNI",
        "ETC",
        "FIL",
        "ICP"
    ]

    all_data = []

    url = "https://api.livecoinwatch.com/coins/single/history"

    headers = {
        "content-type": "application/json",
        "x-api-key": API_KEY
    }

    for coin in coins:

        print(f"Downloading {coin}...")

        payload = {
            "currency": "USD",
            "code": coin,
            "start": 1483228800000,
            "end": 1735689600000,
            "meta": True
        }

        response = requests.post(
            url,
            json=payload,
            headers=headers
        )

        data = response.json()

        if "history" not in data:
            print(f"Error with {coin}")
            continue

        rows = []

        for item in data["history"]:

            rows.append({

                "date": pd.to_datetime(
                    item["date"],
                    unit="ms"
                ),

                "symbol": coin,

                "crypto_price": item["rate"]

            })

        df = pd.DataFrame(rows)

        all_data.append(df)

    final_df = pd.concat(all_data, ignore_index=True)

    final_df.dropna(inplace=True)

    return final_df 