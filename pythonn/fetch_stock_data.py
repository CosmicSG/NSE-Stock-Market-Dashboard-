import yfinance as yf
import pandas as pd

stocks = [
    "RELIANCE.NS",
    "TCS.NS",
    "INFY.NS",
    "HDFCBANK.NS",
    "ICICIBANK.NS"
]

all_data = pd.DataFrame()

for stock in stocks:

    data = yf.Ticker(stock).history(period="1mo")

    data["Company"] = stock.replace(".NS","")

    data["Daily Return (%)"] = ((data["Close"] - data["Open"]) / data["Open"]) * 100

    data["Price Change"] = data["Close"] - data["Open"]

    data["Daily Range"] = data["High"] - data["Low"]
    data["Volatility (%)"] = ((data["High"] - data["Low"]) / data["Open"]) * 100

    data["Direction"] = data.apply(
    lambda row: "Bullish" if row["Close"] > row["Open"] else "Bearish",
    axis=1
)

    data.reset_index(inplace=True)

    all_data = pd.concat([all_data,data],ignore_index=True)

all_data.to_csv("data/stock_data.csv",index=False)

print(all_data.head())