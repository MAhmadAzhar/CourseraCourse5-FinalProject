import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

gme_data = yf.download("GME", start="2010-01-01", end="2025-01-01")
gme_data.reset_index(inplace=True)

try:
    gme_revenue = pd.read_csv("gme_revenue.csv")
except FileNotFoundError:
    gme_revenue = pd.DataFrame({
        "Date": gme_data["Date"],
        "Revenue": [None] * len(gme_data)
    })

def make_graph(stock_data, revenue_data, stock_name):
    stock_data["Date"] = pd.to_datetime(stock_data["Date"]).dt.tz_localize(None)
    plt.figure(figsize=(10, 6))
    plt.plot(stock_data["Date"], stock_data["Close"], label=f"{stock_name} Stock Price")
    plt.title(f"{stock_name} Stock Price Over Time")
    plt.xlabel("Date")
    plt.ylabel("Stock Price (USD)")
    plt.legend()
    plt.grid(True)
    plt.show()

make_graph(gme_data, gme_revenue, "GameStop")