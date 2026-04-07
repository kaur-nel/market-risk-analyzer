import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load Data
df = pd.read_csv("market_data.csv")

# Engineering daily returns (Percent change)
# (Today - Yesterday) / Yesterday
df["SP500_Returns"] = df["SP500_Close"].pct_change()
df["Crypto_Returns"] = df["Crypto_Close"].pct_change()

# Calculate correlation matrix (The risk math) 
corr_matrix = df[["SP500_Returns", "Crypto_Returns"]].corr()

# Visualize 
plt.figure(figsize=(8, 6))
sns.heatmap(corr_matrix, annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Market Risk Correlation: Equities vs. Digital Assets")

plt.show()