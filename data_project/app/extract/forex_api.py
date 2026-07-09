import yfinance as yf
import pandas as pd


def fetch_forex():

    pairs = [
        "EURUSD=X",
        "GBPUSD=X",
        "JPY=X",
        "AUDUSD=X",
        "CAD=X",
        "CHF=X",
        "CNY=X",
        "INR=X",
        "RUB=X",
        "BRL=X"
    ]

    all_data = []

    for pair in pairs:

        print(f"Downloading {pair}...")

        df = yf.download(
            tickers=pair,
            start="2017-01-01",
            end="2025-01-01",
            interval="1d",
            auto_adjust=False,
            progress=False,
            group_by='column'
        )

        df.reset_index(inplace=True)

        df.columns = df.columns.get_level_values(0)

        df["symbol"] = pair

        df.rename(columns={
            "Date": "date",
            "Close": "forex_price"
        }, inplace=True)

        df = df[
            [
                "date",
                "symbol",
                "forex_price"
            ]
        ]

        all_data.append(df)

    final_df = pd.concat(all_data, ignore_index=True)

    final_df.dropna(inplace=True)

    return final_df