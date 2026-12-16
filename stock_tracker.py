import csv
from pathlib import Path

# Terminal colors
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
CYAN = "\033[96m"
RESET = "\033[0m"

# Predefined sample stock prices in USD
stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 175,
    "NVDA": 130
}

portfolio = {}

def heading():
    print(CYAN + "=" * 55)
    print("       CODEALPHA - STOCK PORTFOLIO TRACKER")
    print("=" * 55 + RESET)

def show_stocks():
    print(CYAN + "\nAVAILABLE STOCKS" + RESET)
    print("-" * 30)
    print(f"{'Stock':<15}{'Price (USD)':>15}")
    print("-" * 30)

    for stock, price in stocks.items():
        print(f"{stock:<15}${price:>14.2f}")

def get_quantity():
    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print(RED + "Enter a positive quantity!" + RESET)
            return None

        return quantity

    except ValueError:
        print(RED + "Enter a valid integer!" + RESET)
        return None

def add_stock():
    show_stocks()

    stock = input("\nEnter stock symbol: ").upper().strip()

    if stock not in stocks:
        print(RED + "Invalid stock symbol!" + RESET)
        return

    quantity = get_quantity()

    if quantity is None:
        return

    portfolio[stock] = portfolio.get(stock, 0) + quantity

    print(GREEN + "\nStock added successfully!" + RESET)
    print(f"Investment: ${stocks[stock] * quantity:,.2f}")

def remove_stock():
    if not portfolio:
        print(YELLOW + "Portfolio is empty!" + RESET)
        return

    view_portfolio()

    stock = input("\nEnter stock to remove: ").upper().strip()

    if stock not in portfolio:
        print(RED + "Stock not found!" + RESET)
        return

    quantity = get_quantity()

    if quantity is None:
        return

    if quantity > portfolio[stock]:
        print(RED + "Insufficient stock quantity!" + RESET)
        return

    portfolio[stock] -= quantity

    if portfolio[stock] == 0:
        del portfolio[stock]

    print(GREEN + "Stock removed successfully!" + RESET)

def total_investment():
    return sum(
        stocks[stock] * quantity
        for stock, quantity in portfolio.items()
    )

def view_portfolio():
    if not portfolio:
        print(YELLOW + "\nPortfolio is empty!" + RESET)
        return

    total = total_investment()

    print(CYAN + "\nYOUR STOCK PORTFOLIO" + RESET)
    print("-" * 65)

    print(f"{'Stock':<10}{'Qty':>6}{'Price':>12}"
          f"{'Value':>15}{'Allocation':>15}")

    print("-" * 65)

    for stock, quantity in portfolio.items():
        price = stocks[stock]
        value = price * quantity
        allocation = value / total * 100

        print(f"{stock:<10}{quantity:>6}"
              f"{price:>12.2f}{value:>15.2f}"
              f"{allocation:>14.2f}%")

    print("-" * 65)
    print(GREEN + f"Total Investment: ${total:,.2f}" + RESET)

def summary():
    print(CYAN + "\nINVESTMENT SUMMARY" + RESET)
    print("-" * 35)
    print("Investor:", investor)
    print("Unique stocks:", len(portfolio))
    print("Total shares:", sum(portfolio.values()))
    print(f"Total investment: ${total_investment():,.2f}")
    print("-" * 35)

def export_csv():
    if not portfolio:
        print(YELLOW + "No portfolio data to export!" + RESET)
        return

    filename = Path(__file__).resolve().parent / "portfolio_report.csv"

    try:
        with open(filename, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)

            writer.writerow([
                "Stock", "Quantity", "Price (USD)",
                "Investment (USD)", "Allocation (%)"
            ])

            total = total_investment()

            for stock, quantity in portfolio.items():
                value = stocks[stock] * quantity

                writer.writerow([
                    stock,
                    quantity,
                    stocks[stock],
                    value,
                    round(value / total * 100, 2)
                ])

            writer.writerow([
                "TOTAL", sum(portfolio.values()),
                "", total, 100
            ])

        print(GREEN + "\nCSV report exported successfully!" + RESET)
        print("File:", filename)

    except OSError as error:
        print(RED + f"Export failed: {error}" + RESET)

heading()

investor = input("Enter investor name: ").strip()

if not investor:
    investor = "Investor"

print(GREEN + "\nWelcome, " + investor + "!" + RESET)
print("Note: This project uses predefined sample stock prices.")

while True:
    heading()

    print("1. View Available Stocks")
    print("2. Add Stock")
    print("3. Remove Stock")
    print("4. View Portfolio")
    print("5. Investment Summary")
    print("6. Export CSV Report")
    print("7. Exit")

    choice = input("\nEnter your choice: ").strip()

    if choice == "1":
        show_stocks()

    elif choice == "2":
        add_stock()

    elif choice == "3":
        remove_stock()

    elif choice == "4":
        view_portfolio()

    elif choice == "5":
        summary()

    elif choice == "6":
        export_csv()

    elif choice == "7":
        summary()
        print(GREEN + "\nThank you, " + investor + "!" + RESET)
        break

    else:
        print(RED + "Invalid choice! Try again." + RESET)
