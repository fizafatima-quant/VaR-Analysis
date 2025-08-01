import yfinance as yf
import numpy as np
from scipy.stats import norm
import matplotlib.pyplot as plt

def main():
    # Settings
    tickers = ['AAPL', 'MSFT', 'GOOG']
    start_date = '2023-01-01'
    end_date = '2024-01-01'
    
    # Download data
    print("Downloading data...")
    data = yf.download(tickers, start=start_date, end=end_date)['Adj Close']
    
    # Calculate daily returns
    returns = data.pct_change().dropna()
    
    # Calculate VaR (95% confidence)
    mean, std = returns.mean(), returns.std()
    var_95 = norm.ppf(0.05, mean, std)
    
    # Print results
    print(f"\nVaR (95%): {var_95 * 100:.2f}% loss")
    
    # Plot
    returns.plot(figsize=(10, 6))
    plt.title("Daily Returns")
    plt.show()

if __name__ == "__main__":
    main()