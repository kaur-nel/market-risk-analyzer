import pandas as pd
import numpy as np

print("Simulating Market Data Stream...")

# Setup timeframe
NUM_DAYS = 2520
days = np.arange(NUM_DAYS)

# Engineering the "S&P 500" (Stable growth, low noise)
sp500_price = 4000 + (days * 0.5) + np.random.normal(0, 10, NUM_DAYS)

# Engineering Bitcoin (High volatility, loosely follows S&P 500)
crypto_price = 30000 + (days * 2) + np.random.normal(0, 500, NUM_DAYS)

# Engineering Gold (Low volatility, mild uptrend)
gold_price = 1800 + (days * 0.15) + np.random.normal(0, 5, NUM_DAYS)

# Engineering 10Y Treasury Bond yield (Very low volatility, slow drift)
bond_yield = 3.5 + (days * 0.0005) + np.random.normal(0, 0.05, NUM_DAYS)

# Combine into a table
market_df = pd.DataFrame({
    "Day": days,
    "SP500_Close": sp500_price,
    "Crypto_Close": crypto_price,
    "Gold_Close": gold_price,
    "Bond_Yield": bond_yield
})

market_df.to_csv("market_data.csv", index=False)

num_data_points = market_df.drop(columns=["Day"]).size
print(f"Market Data Synced to 'market_data.csv' -> {NUM_DAYS} days x 4 assets = {num_data_points} data points")
