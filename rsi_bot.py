# Tanav Praasd
# implemented a RSI trading strategy in python that fetches historical stock data 
# this includes signal generation and data visualization to identify overbought and oversold conditions for better trade timing.
# Import libraries 

import pandas as pd
import yfinance as yf
import numpy as np
import matplotlib.pyplot as plt

# Get real world data so we can calculate the RSI and build the strategy 
data = yf.download('AAPL', start = '2025-01-01', end = '2025-09-29')
print(data.head())

# Calculating the RSI
# This will tell us when the stock is over-bought or over-sold
def calculate_rsi(series, period = 14):
    delta = series.diff() # Calculates the difference between each closing price
    gain = (delta.where(delta > 0, 0)).rolling(window=period).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()
    rs = gain / loss
    return 100 - (100 / (1 + rs))
data['RSI'] = calculate_rsi(data['Close'])

# Create buy and sell signals   
data['Signal'] = 0
data.loc[data['RSI'] < 30, 'Signal'] = 1
data.loc[data['RSI'] > 70, 'Signal'] = -1
data['Position'] = data['Signal'].diff()

# Plot RSI strategy 
plt.figure(figsize=(14,6))
plt.plot(data['Close'], label = 'Close Price', alpha = 0.5)
plt.scatter(data.index[data['Position'] == 1],
            data['Close'][data['Position'] == 1],
            label = 'Buy Signal', marker = '^', color = 'green',lw=3)
plt.scatter(data.index[data['Position'] == -1],
            data['Close'][data['Position'] == -1],
            label = 'Sell Signal', marker = 'v', color = 'red',lw=3)
plt.title('RSI trading strategy (buy below 30 and sell above 70)')
plt.xlabel('Date')
plt.ylabel('Price (USD)')
plt.legend()
plt.grid()
plt.show()
                 