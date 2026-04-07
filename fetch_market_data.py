import pandas as pd
import numpy as np

print("Simulating Market Data Stream...")

# Setup timeframe (100 Days)
days = np.arange(100)

# Engineering the "S&P 500" (Stable growth, low noise)
sp500_price = 4000 + (days * 2) + np.random.normal(0, 10, 100)

# Engineering bitcoin (High volatility, loosely follows S&P 500)
# Multiply S&P movement by 5 to show beta (Risk)
crypto_price = 30000 + (days * 10) + np.random.normal(0, 500, 100)

# Combine into a table
market_df = pd.DataFrame({
    "Day": days,
    "SP500_Close": sp500_price,
    "Crypto_Close": crypto_price
})

market_df.to_csv("market_data.csv", index=False)
print("Market Data Synced to 'market_data.csv'")