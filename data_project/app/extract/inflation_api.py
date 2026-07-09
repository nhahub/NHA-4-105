from fredapi import Fred

import pandas as pd

from dotenv import load_dotenv

import os


load_dotenv()


API_KEY = os.getenv(
    "FRED_API_KEY"
)


def fetch_inflation():

    fred = Fred(
        api_key=API_KEY
    )

    inflation = fred.get_series(

        "CPIAUCSL",

        observation_start="2018-01-01",

        observation_end="2025-01-01"
    )

    df = inflation.reset_index()

    df.columns = [

        "date",

        "inflation_rate"
    ]

    return df 