import yfinance as yf
import pandas as pd

from ta.momentum import RSIIndicator
from ta.trend import MACD


def fetch_market_data():

    tickers = pd.read_csv(
        "https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv"
    )

    symbols = tickers["Symbol"].tolist()

    all_data = []

    for symbol in symbols:

        try:

            print(f"Downloading {symbol}...")

            df = yf.download(
                tickers=symbol,
                start="2017-01-01",
                end="2025-01-01",
                interval="1d",
                auto_adjust=False,
                progress=False
            )

            # لو مفيش بيانات
            if df.empty:
                continue

            # تحويل الـ index إلى column
            df.reset_index(inplace=True)

            # إصلاح MultiIndex
            if isinstance(df.columns, pd.MultiIndex):
                df.columns = df.columns.get_level_values(0)

            # إضافة اسم السهم
            df["symbol"] = symbol

            # تغيير أسماء الأعمدة
            df.rename(columns={
                "Date": "date",
                "Open": "open",
                "High": "high",
                "Low": "low",
                "Close": "close",
                "Volume": "volume"
            }, inplace=True)

            # اختيار الأعمدة المطلوبة
            df = df[
                [
                    "date",
                    "symbol",
                    "open",
                    "high",
                    "low",
                    "close",
                    "volume"
                ]
            ]

            # =========================
            # FEATURE ENGINEERING
            # =========================

            # نسبة التغير اليومية
            df["daily_return"] = df["close"].pct_change()

            # متوسط 7 أيام
            df["moving_avg_7"] = df["close"].rolling(window=7).mean()

            # متوسط 30 يوم
            df["moving_avg_30"] = df["close"].rolling(window=30).mean()

            # التذبذب
            df["volatility"] = (
                df["daily_return"]
                .rolling(window=30)
                .std()
            )

            # RSI
            rsi = RSIIndicator(
                close=df["close"],
                window=14
            )

            df["RSI"] = rsi.rsi()

            # MACD
            macd = MACD(close=df["close"])

            df["MACD"] = macd.macd()

            df["MACD_signal"] = macd.macd_signal()

            # نوع الأصل
            df["asset_type"] = "stock"

            all_data.append(df)

        except Exception as e:

            print(f"Error with {symbol}: {e}")

    # دمج كل البيانات
    final_df = pd.concat(
        all_data,
        ignore_index=True
    )

    # حذف القيم الفارغة
    final_df.dropna(inplace=True)

    return final_df