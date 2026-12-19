# 📈 Stock Portfolio Tracker

A simple stock portfolio tracker written in Python.


## 📖 About

The user enters stock symbols and quantities. The program looks up each price in a hardcoded dictionary, calculates the total investment value, and can save the result to a text file.

## ✨ Features

- Hardcoded dictionary of stock prices (AAPL, TSLA, GOOGL, MSFT, AMZN)
- Input validation (unknown symbols and invalid quantities are rejected)
- Quantities add up if the same stock is entered twice
- Summary of each stock with its quantity, price, and value
- Total investment value
- Optional saving of the result to `portfolio.txt`

## 💬 Example

```text
Stock symbol: AAPL
Quantity of AAPL: 10
Stock symbol: TSLA
Quantity of TSLA: 5
Stock symbol: done

AAPL: 10 shares x $180 = $1800
TSLA: 5 shares x $250 = $1250
Total investment: $3050
```

## 🛠️ Concepts Used

Dictionary · Input/output · Basic arithmetic · File handling · Functions · `while` loop

## 🚀 How to Run

1. Install Python 3.
2. Download `stock_portfolio_tracker.py`.
3. Run:

```bash
python stock_portfolio_tracker.py
```

4. Enter a stock symbol and quantity. Type `done` when finished.

## 👤 Author

**Yitayal Asaye** | CodeAlpha Python Intern
