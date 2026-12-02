
# Malik Enterprise Recharge Card Discount System

# Input
amount = float(input("Enter recharge card amount (NGN): "))

# Check discount eligibility
if amount < 0:
    print("Invalid amount. Please enter a positive amount.")

elif amount > 5000 and amount < 10000:
    discount_rate = 0.05

elif amount >= 10000 and amount <= 15000:
    discount_rate = 0.10

elif amount > 15000 and amount <= 20000:
    discount_rate = 0.20

elif amount > 20000:
    discount_rate = 0.25

else:
    discount_rate = 0.00

# Calculate discount and final payment
if amount >= 0:
    discount = amount * discount_rate
    final_payment = amount - discount

    # Display results
    print("----- MALIK ENTERPRISE -----")
    print("Original Amount: NGN", amount)
    print("Discount: ", discount_rate * 100, "%")
    print("Discount Amount: NGN", discount)
    print("Final Payment: NGN", final_payment)
