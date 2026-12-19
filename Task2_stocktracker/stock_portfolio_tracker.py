import csv

STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 330,
    "AMZN": 130,
}

def show_available_stocks():
    print("\nAvailable stocks:")
    for symbol, price in STOCK_PRICES.items():
        print(f"  {symbol}: ${price}")

def get_portfolio():
    portfolio = {}
    while True:
        symbol = input("\nEnter stock symbol (or 'done' to finish): ").upper().strip()
        if symbol == "DONE":
            break
        if symbol not in STOCK_PRICES:
            print("Stock not found. Try again.")
            continue
        try:
            qty = int(input(f"Quantity of {symbol}: "))
            if qty <= 0:
                print("Quantity must be greater than 0.")
                continue
        except ValueError:
            print("Please enter a valid number.")
            continue
        portfolio[symbol] = portfolio.get(symbol, 0) + qty
    return portfolio

def calculate_total(portfolio):
    total = 0
    print("\n      Portfolio Summary     ")
    for symbol, qty in portfolio.items():
        value = STOCK_PRICES[symbol] * qty
        total += value
        print(f"{symbol}: {qty} x ${STOCK_PRICES[symbol]} = ${value}")
    print(f"Total Investment: ${total}")
    return total

def save_to_txt(portfolio, total, filename="portfolio.txt"):
    with open(filename, "w") as f:
        f.write("Stock Portfolio\n")
        for symbol, qty in portfolio.items():
            f.write(f"{symbol}: {qty} x ${STOCK_PRICES[symbol]} = ${STOCK_PRICES[symbol] * qty}\n")
        f.write(f"Total Investment: ${total}\n")
    print(f"Saved to {filename}")

def save_to_csv(portfolio, total, filename="portfolio.csv"):
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Stock", "Quantity", "Price", "Value"])
        for symbol, qty in portfolio.items():
            writer.writerow([symbol, qty, STOCK_PRICES[symbol], STOCK_PRICES[symbol] * qty])
        writer.writerow(["Total", "", "", total])
    print(f"Saved to {filename}")

def main():
    print("        Stock Portfolio Tracker     ")
    show_available_stocks()
    portfolio = get_portfolio()

    if not portfolio:
        print("Your portfolio is empty.")
        return

    total = calculate_total(portfolio)

    choice = input("\nSave result? (txt / csv / no): ").lower().strip()
    if choice == "txt":
        save_to_txt(portfolio, total)
    elif choice == "csv":
        save_to_csv(portfolio, total)

if __name__ == "__main__":
    main()
