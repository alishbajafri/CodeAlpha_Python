import csv
import os

def stock_tracker():
    stock_prices = {
        "AAPL": 180,
        "TSLA": 250,
        "GOOGL": 140,
        "MSFT": 330,
        "AMZN": 145
    }

    while True:
        os.system("cls" if os.name == "nt" else "clear")
        print("=" * 50)
        print(" 📈 Welcome to Stock Portfolio Tracker 📈 ")
        print("=" * 50)
        print("Available Stocks & Prices:")
        for stock, price in stock_prices.items():
            print(f"  {stock}: ${price}")
        print("=" * 50)

        portfolio = {}
        total_value = 0

        print("\n👉 Enter your stocks one by one.")
        print("   Type 'done' when you are finished.\n")

        while True:
            stock = input("Enter stock symbol (or 'done'): ").upper().strip()
            if stock == "DONE":
                break
            if stock not in stock_prices:
                print("❌ Stock not found! Please pick from the list above.")
                continue

            try:
                qty = int(input(f"How many shares of {stock}? "))
                if qty <= 0:
                    print("❌ Quantity must be greater than 0.")
                    continue
            except ValueError:
                print("❌ Please enter a valid number.")
                continue

            portfolio[stock] = portfolio.get(stock, 0) + qty
            total_value += stock_prices[stock] * qty
            print(f"✅ Added {qty} shares of {stock}.")

        if not portfolio:
            print("\n⚠️ You didn’t add any stocks!")
        else:
            print("\n📊 Your Portfolio Summary:")
            for stock, qty in portfolio.items():
                value = stock_prices[stock] * qty
                print(f"  {stock}: {qty} shares × ${stock_prices[stock]} = ${value}")
            print(f"\n💰 Total Investment Value = ${total_value}")

            save = input("\nDo you want to save your portfolio? (y/n): ").lower().strip()
            if save == "y":
                file_type = input("Save as TXT or CSV? ").lower().strip()
                if file_type == "txt":
                    with open("portfolio.txt", "w") as f:
                        f.write("Your Portfolio:\n")
                        for stock, qty in portfolio.items():
                            f.write(f"{stock}: {qty} shares × ${stock_prices[stock]} = ${stock_prices[stock] * qty}\n")
                        f.write(f"\nTotal Investment Value = ${total_value}")
                    print("✅ Portfolio saved to portfolio.txt")
                elif file_type == "csv":
                    with open("portfolio.csv", "w", newline="") as f:
                        writer = csv.writer(f)
                        writer.writerow(["Stock", "Quantity", "Price", "Value"])
                        for stock, qty in portfolio.items():
                            writer.writerow([stock, qty, stock_prices[stock], stock_prices[stock] * qty])
                        writer.writerow(["Total", "", "", total_value])
                    print("✅ Portfolio saved to portfolio.csv")
                else:
                    print("❌ Invalid choice. File not saved.")

        again = input("\nDo you want to track another portfolio? if yes then press y: ").strip().lower()
        if again != "y":
            print("\n👋 Thanks for using Stock Portfolio Tracker! Goodbye!")
            break

stock_tracker()
