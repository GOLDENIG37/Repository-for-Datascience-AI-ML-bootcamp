# Ask for initial investment amount
# Ask for annual interest rate (as percentage)
# Ask for number of years
# Calculate value each year, with compound interest
# Display year by year growth
# Show total profit at the end

investment_amount = float(input("Enter initial investment amount: "))
interest_rate = float(input("Enter annual interest rate (%): "))
years = int(input("Enter number of years: "))


print("\n" + "=" * 50)
print("INVESTMENT GROWTH PROJECTION")
print("=" * 50)
print(f"Initial Investment: NGN{investment_amount:,.2f}")
print(f"Interest Rate: {interest_rate}% ")
print(f"Investment period: {years} years ")

current_amt = investment_amount

#   use for loop  to calculate and display year by year growth

for year in range(1, years + 1):
    interest_earned = current_amt * (interest_rate/100)

    current_amt = current_amt * (1 + interest_rate / 100)

    #Display year by year growth
    print(f"Year {year}: CC{current_amt:,.2f} | Interest: ₦{interest_earned:,.2f} ")

total_profit = current_amt - investment_amount
    # print("=" * 50)


print(f"Final Amount: ₦{current_amt:,.2f}")
print(f"Total Profit: ₦{total_profit:,.2f}")
print(f"ROI: {(total_profit/investment_amount)*100:,.2f}")