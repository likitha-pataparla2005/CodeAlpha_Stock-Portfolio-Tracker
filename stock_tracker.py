# =====================================
# STOCK PORTFOLIO TRACKER
# CodeAlpha Internship Project
# =====================================

# Predefined stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "AMZN": 200,
    "MSFT": 300,
    "GOOGLE": 150
}

# Variable to store total investment
total_investment = 0

# List to store investment details
investment_details = []

print("📈 Welcome to Stock Portfolio Tracker\n")

# Display available stocks
print("Available Stocks:")
print("-" * 30)

for stock, price in stock_prices.items():
    print(f"{stock} : ${price}")

print("-" * 30)
print("Type 'DONE' to finish.\n")

# User input loop
while True:

    # Take stock name input
    stock_name = input("Enter stock name: ").upper()

    # Exit condition
    if stock_name == "DONE":
        break

    # Check stock availability
    if stock_name in stock_prices:

        # Take quantity input
        quantity = int(input(f"Enter quantity of {stock_name}: "))

        # Calculate investment value
        investment = stock_prices[stock_name] * quantity

        # Add to total investment
        total_investment += investment

        # Store details
        investment_details.append(
            f"{stock_name} | Quantity: {quantity} | Investment: ${investment}"
        )

        print("✅ Stock added successfully!\n")

    else:
        print("❌ Stock not available.\n")

# Display investment summary
print("\n📊 INVESTMENT SUMMARY")
print("-" * 40)

for detail in investment_details:
    print(detail)

print("-" * 40)
print(f"💰 Total Investment Value: ${total_investment}")

# Save report to text file
file = open("investment_report.txt", "w")

file.write("STOCK PORTFOLIO REPORT\n")
file.write("-" * 40 + "\n")

for detail in investment_details:
    file.write(detail + "\n")

file.write("-" * 40 + "\n")
file.write(f"Total Investment Value: ${total_investment}")

file.close()

print("\n📁 Report saved as 'investment_report.txt'")