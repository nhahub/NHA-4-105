import yfinance as yf
import pandas as pd


def fetch_gold():

    gold = yf.download(

        "GC=F",

        start="2018-01-01",

        end="2025-01-01"

    )

    gold = gold.reset_index()

    gold = gold[["Date", "Close"]]

    gold.columns = [

        "date",

        "gold_price"

    ]

    return gold