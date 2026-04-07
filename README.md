# 📊 Market Volatility & Risk Dashboard

![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![Pandas](https://img.shields.io/badge/pandas-%23150458.svg?style=for-the-badge&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/numpy-%23013243.svg?style=for-the-badge&logo=numpy&logoColor=white)
![Seaborn](https://img.shields.io/badge/Seaborn-%23444876.svg?style=for-the-badge&logo=Seaborn&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-%23ffffff.svg?style=for-the-badge&logo=Matplotlib&logoColor=black)
![Git](https://img.shields.io/badge/git-%23F05033.svg?style=for-the-badge&logo=git&logoColor=white)

## What is this project?
When building an investment portfolio, the biggest question is **Risk**. If the crypto market crashes, will traditional stocks crash with it? 

For this project, I built a financial data pipeline to analyze the relationship between "stable" equities (like the S&P 500) and highly volatile digital assets. By calculating daily percentage returns and generating a correlation matrix, this tool visually demonstrates whether these markets move together or independently.

## Why this matters (The Financial Goal)
1. **Risk Management:** Financial analysts use correlation matrices to ensure a portfolio is truly diversified. If all assets move in the exact same direction, the portfolio is highly vulnerable to a market crash.
2. **Quantitative Analysis:** Looking at raw prices ($4,000 vs $30,000) is useless in finance. This pipeline converts raw prices into relative daily returns (`pct_change`) to mathematically compare volatility.
3. **Data Visualization:** Raw spreadsheets are hard to read. Using **Seaborn** heatmaps turns complex statistical math into an intuitive, color-coded dashboard that a manager or client can instantly understand.

## What I learned building this
This project bridged the gap between raw data manipulation and financial engineering:
* **Feature Engineering:** I learned how to use Pandas vectorized operations to calculate rolling metrics and daily percent changes, which is far more efficient than using Python loops.
* **Statistical Visualization:** I transitioned from basic Matplotlib charts to **Seaborn**, which allowed me to build professional-grade statistical heatmaps with very little code.
* **Simulating Real-World Noise:** To test my pipeline, I used NumPy to engineer a synthetic dataset that mimics the baseline growth and random volatility of actual financial markets.

![Heatmap](heatmap.png)

## What I want to improve next
This pipeline works perfectly on static data, but I want to make it a live tool:

1. **Integrate Real APIs:** Currently, the pipeline uses simulated market data. My next step is to connect this to the **Yahoo Finance API (`yfinance`)** to pull live, historical ticker data.
2. **Expand the Matrix:** I want to add more diverse asset classes—like Gold, Treasury Bonds, and Tech Stocks—to create a much larger and more complex risk heatmap.
3. **Interactive Dashboards:** Eventually, I'd like to migrate the final visualization from a static Seaborn plot into an interactive web app using **Streamlit** or **Dash**.

## How to Run Locally

**1. Clone the repository and install the libraries:**
```bash
git clone https://github.com/kaur-nel/market-risk-analyzer.git
cd market-risk-analyzer
pip install pandas numpy seaborn matplotlib
```

**2. Generate the simulated market data:**
```bash
python fetch_market_data.py
```
*(This creates a `market_data.csv` file simulating 100 days of stock and crypto prices).*

**3. Run the analysis and generate the dashboard:**
```bash
python analyze_risk.py
```
*(A Seaborn heatmap will pop up showing the correlation matrix between the two markets).*