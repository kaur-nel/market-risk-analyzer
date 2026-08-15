import time
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load Data
df = pd.read_csv("market_data.csv")
price_cols = ["SP500_Close", "Crypto_Close", "Gold_Close", "Bond_Yield"]
print(f"Loaded {len(df)} rows x {len(price_cols)} assets = {len(df) * len(price_cols)} data points")

# BENCHMARK: iterative loop vs. Pandas vectorized pct_change

def returns_via_loop(series):
    """Naive row-by-row implementation - the 'before' baseline."""
    values = series.tolist()
    out = [None]
    for i in range(1, len(values)):
        prev, curr = values[i - 1], values[i]
        out.append((curr - prev) / prev if prev else None)
    return out

# Average over multiple repeats
REPEATS = 25

loop_times = []
for _ in range(REPEATS):
    start = time.perf_counter()
    loop_results = {col: returns_via_loop(df[col]) for col in price_cols}
    loop_times.append(time.perf_counter() - start)
loop_time = sorted(loop_times)[len(loop_times) // 2]  # median, robust to outliers

vec_times = []
for _ in range(REPEATS):
    start = time.perf_counter()
    vec_results = {col: df[col].pct_change() for col in price_cols}
    vec_times.append(time.perf_counter() - start)
vec_time = sorted(vec_times)[len(vec_times) // 2]

speedup_pct = (1 - (vec_time / loop_time)) * 100
print(f"Loop-based returns (median of {REPEATS} runs):      {loop_time * 1000:.2f} ms")
print(f"Vectorized pct_change (median of {REPEATS} runs):   {vec_time * 1000:.2f} ms")
print(f"Vectorized ops were {speedup_pct:.1f}% faster than the loop baseline")

# Engineering daily returns (Percent change) using the vectorized result
df["SP500_Returns"] = vec_results["SP500_Close"]
df["Crypto_Returns"] = vec_results["Crypto_Close"]
df["Gold_Returns"] = vec_results["Gold_Close"]
df["Bond_Returns"] = vec_results["Bond_Yield"]

# Calculate correlation matrix
corr_matrix = df[["SP500_Returns", "Crypto_Returns", "Gold_Returns", "Bond_Returns"]].corr()

# Visualize
plt.figure(figsize=(8, 6))
sns.heatmap(corr_matrix, annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Market Risk Correlation: Equities, Crypto, Gold & Bonds")

plt.savefig("heatmap.png", dpi=200, bbox_inches="tight")
plt.show()
