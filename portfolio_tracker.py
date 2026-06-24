import csv
import sys

# Hardcoded dictionary of stock prices
STOCK_PRICES = {
    "AAPL": 180.0,
    "TSLA": 250.0,
    "MSFT": 300.0,
    "AMZN": 175.0,
    "GOOGL": 150.0,
    "NVDA": 800.0,
    "META": 450.0
}

def display_available_stocks():
    print("\n--- Available Stocks and Prices ---")
    for stock, price in STOCK_PRICES.items():
        print(f"  {stock}: ${price:.2f}")
    print("-----------------------------------")

def get_portfolio_input():
    portfolio = {}
    display_available_stocks()
    print("\nEnter your stocks. Type 'done' when you are finished.")
    
    while True:
        symbol = input("Enter stock symbol (e.g., AAPL): ").strip().upper()
        if symbol == 'DONE':
            break
        if not symbol:
            continue
        
        if symbol not in STOCK_PRICES:
            print(f"Error: '{symbol}' is not in our database. Please choose from: {', '.join(STOCK_PRICES.keys())}")
            continue
        
        # Ask for quantity
        try:
            quantity_str = input(f"Enter quantity for {symbol}: ").strip()
            if not quantity_str:
                print("Error: Quantity cannot be empty.")
                continue
            quantity = float(quantity_str)
            if quantity <= 0:
                print("Error: Quantity must be greater than zero.")
                continue
        except ValueError:
            print("Error: Invalid quantity. Please enter a number.")
            continue
        
        # Add to portfolio, accumulate if entered multiple times
        portfolio[symbol] = portfolio.get(symbol, 0.0) + quantity
        print(f"Added {quantity} shares of {symbol} to your portfolio.")
        
    return portfolio

def calculate_portfolio_details(portfolio):
    details = []
    total_value = 0.0
    for symbol, quantity in portfolio.items():
        price = STOCK_PRICES[symbol]
        value = quantity * price
        details.append({
            "symbol": symbol,
            "price": price,
            "quantity": quantity,
            "value": value
        })
        total_value += value
    return details, total_value

def display_portfolio(details, total_value):
    print("\n" + "=" * 50)
    print(f"{'STOCK PORTFOLIO SUMMARY':^50}")
    print("=" * 50)
    print(f"{'Stock':<10} | {'Price':<10} | {'Quantity':<10} | {'Value':<12}")
    print("-" * 50)
    for item in details:
        print(f"{item['symbol']:<10} | ${item['price']:8.2f} | {item['quantity']:10.2f} | ${item['value']:10.2f}")
    print("-" * 50)
    print(f"{'Total Portfolio Value:':<35} ${total_value:10.2f}")
    print("=" * 50)

def save_portfolio(details, total_value):
    while True:
        choice = input("\nWould you like to save the results to a file? (y/n): ").strip().lower()
        if choice in ['n', 'no']:
            print("Portfolio not saved.")
            break
        elif choice in ['y', 'yes']:
            file_format = input("Choose file format: 1 for Text (.txt), 2 for CSV (.csv): ").strip()
            if file_format == '1':
                filename = "portfolio_summary.txt"
                try:
                    with open(filename, "w") as f:
                        f.write("=" * 50 + "\n")
                        f.write(f"{'STOCK PORTFOLIO SUMMARY':^50}\n")
                        f.write("=" * 50 + "\n")
                        f.write(f"{'Stock':<10} | {'Price':<10} | {'Quantity':<10} | {'Value':<12}\n")
                        f.write("-" * 50 + "\n")
                        for item in details:
                            f.write(f"{item['symbol']:<10} | ${item['price']:8.2f} | {item['quantity']:10.2f} | ${item['value']:10.2f}\n")
                        f.write("-" * 50 + "\n")
                        f.write(f"{'Total Portfolio Value:':<35} ${total_value:10.2f}\n")
                        f.write("=" * 50 + "\n")
                    print(f"Successfully saved to {filename}")
                except Exception as e:
                    print(f"Error saving file: {e}")
                break
            elif file_format == '2':
                filename = "portfolio_summary.csv"
                try:
                    with open(filename, "w", newline="") as f:
                        writer = csv.writer(f)
                        writer.writerow(["Stock", "Price", "Quantity", "Value"])
                        for item in details:
                            writer.writerow([item['symbol'], item['price'], item['quantity'], item['value']])
                        writer.writerow([])
                        writer.writerow(["Total Portfolio Value", "", "", f"{total_value:.2f}"])
                    print(f"Successfully saved to {filename}")
                except Exception as e:
                    print(f"Error saving file: {e}")
                break
            else:
                print("Invalid choice. Please enter 1 or 2.")
        else:
            print("Invalid choice. Please enter y or n.")

def main():
    print("Welcome to the Stock Portfolio Tracker!")
    portfolio = get_portfolio_input()
    if not portfolio:
        print("\nPortfolio is empty. Goodbye!")
        return
    
    details, total_value = calculate_portfolio_details(portfolio)
    display_portfolio(details, total_value)
    save_portfolio(details, total_value)
    print("\nThank you for using Stock Portfolio Tracker!")

if __name__ == "__main__":
    main()
