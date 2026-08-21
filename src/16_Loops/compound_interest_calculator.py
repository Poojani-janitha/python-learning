# Lesson 17: Compound Interest Calculator
# This program calculates compound interest by repeatedly prompting the user 
# for valid input (greater than 0) using while loops.

# Initialize values to 0 to enter the validation loops
principal = 0.0  # Corrected spelling
rate = 0.0
time = 0.0

# 1. Prompt and validate principal amount
while principal <= 0:
    principal = float(input("Enter the principal amount: "))
    if principal <= 0:
        print("Principal amount cannot be less than or equal to 0.")

# 2. Prompt and validate interest rate
while rate <= 0:
    rate = float(input("Enter the interest rate (as a %): "))
    if rate <= 0:
        print("Interest rate cannot be less than or equal to 0.")

# 3. Prompt and validate time period
while time <= 0:
    time = float(input("Enter the time in years: "))
    if time <= 0:
        print("Time cannot be less than or equal to 0.")

# 4. Calculate compound interest
# Formula: A = P * (1 + R/100) ^ T
total = principal * pow((1 + rate / 100), time)

# 5. Output results
print("\n--- Summary ---")
print(f"Principal: ${principal:,.2f}")
print(f"Interest Rate: {rate}%")
print(f"Time Period: {time} years")
print(f"Balance after {time} years: ${total:.2f}")
