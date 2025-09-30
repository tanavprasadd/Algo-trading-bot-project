# Tanav Prasad
# First we have to import our libraries 

import yfinance as yf
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

# from here we're gonna use yfinacne to get stock data 
data = yf.download('AAPL', start = '2025-01-01', end = '2025-09-29')
print(data.head())

# Calculate the short term and long term moving avg
data['SMA20'] = data['Close'].rolling(window=20).mean() # 20 day moving avg
data['SMA50'] = data['Close'].rolling(window=50).mean() # 50 day moving avg

# Creating the buy and sell signals 
# Initialise signal column 
data['Signal'] = 0
signal_values = np.where(data['SMA20'][20:] > data['SMA50'][20:], 1, 0)
data.iloc[20:, data.columns.get_loc('Signal')] = signal_values 

# Safely create position column based on signal changes
data['Position'] = data['Signal'].diff()

# Ploting
plt.figure(figsize=(14,6))
plt.plot(data['Close'], label = 'Close Price')
plt.plot(data['SMA20'], label = 'SMA 20')
plt.plot(data['SMA50'], label = 'SMA 50')
plt.plot(data[data['Position'] == 1].index,
         data['SMA20'][data['Position'] == 1],
         '^', markersize = 10, color = 'g', label = 'Buy Signal')
plt.plot(data[data['Position'] == -1].index,
         data['SMA20'][data['Position'] == -1],
         'v', markersize = 10, color = 'r', label = 'Sell Signal')
plt.title('SMA Corssover Strategy')
plt.legend()
plt.grid()
plt.show()