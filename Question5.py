import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

tesla_data = yf.Ticker("TSLA").history(period="max").reset_index()
tesla_data['Date'] = pd.to_datetime(tesla_data['Date'])
tesla_data.sort_values('Date', inplace=True)

plt.figure(figsize=(12, 6))
plt.plot(tesla_data['Date'], tesla_data['Close'], color='blue', linewidth=2, label='Tesla Close Price')
plt.title('Tesla Stock Price Over Time', fontsize=14)
plt.xlabel('Date')
plt.ylabel('Close Price (USD)')
plt.legend()
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.show()
