"""Track the value of stock holdings using fixed sample prices."""

import csv


STOCK_PRICES = {"AAPL": 180, "TSLA": 250, "MSFT": 420, "GOOGL": 150}


def main():
    holdings = {}
    print("=" * 42)
    print("          STOCK PORTFOLIO TRACKER")
    print("=" * 42)
    print("Available stocks (sample prices in USD)")
    for symbol, price in STOCK_PRICES.items():
        print(f"  {symbol:<6} ${price:,.2f}")
    print("\nEnter a stock symbol, or type DONE to see your total.\n")

    while True:
        symbol = input("Stock symbol: ").strip().upper()
        if symbol == "DONE":
            break
        if symbol not in STOCK_PRICES:
            print("Stock not found. Choose a symbol from the list.\n")
            continue

        try:
            quantity = int(input(f"Number of {symbol} shares: ").strip())
        except ValueError:
            print("Enter a whole number of shares.\n")
            continue

        if quantity <= 0:
            print("Quantity must be greater than zero.\n")
            continue

        holdings[symbol] = holdings.get(symbol, 0) + quantity
        print(f"Added {quantity} share(s) of {symbol}.\n")

    if not holdings:
        print("No stocks added. Portfolio total: $0.00")
        return

    total = 0
    print("\nPORTFOLIO SUMMARY")
    print("-" * 42)
    print(f"{'Stock':<8}{'Shares':>8}{'Price':>12}{'Value':>14}")
    for symbol, quantity in holdings.items():
        price = STOCK_PRICES[symbol]
        value = price * quantity
        total += value
        print(f"{symbol:<8}{quantity:>8}{price:>12,.2f}{value:>14,.2f}")
    print("-" * 42)
    print(f"Total investment: ${total:,.2f}")

    if input("Save summary to portfolio.csv? (y/n): ").strip().lower() == "y":
        try:
            with open("portfolio.csv", "w", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)
                writer.writerow(["Stock", "Shares", "Price (USD)", "Value (USD)"])
                for symbol, quantity in holdings.items():
                    price = STOCK_PRICES[symbol]
                    writer.writerow([symbol, quantity, price, price * quantity])
                writer.writerow(["TOTAL", "", "", total])
            print("Saved to portfolio.csv in the current folder.")
        except OSError as error:
            print(f"Could not save the CSV file: {error}")


if __name__ == "__main__":
    main()
