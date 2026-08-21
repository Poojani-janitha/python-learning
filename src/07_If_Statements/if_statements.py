# Lesson 7: If Statements (Conditionals)
# Conditional statements allow you to execute code blocks only if certain conditions are met.
# It uses 'if', 'elif' (else if), and 'else'.

# --- Example 1: Age Verification ---
age = int(input("Please enter your age: "))

if age >= 18:
    print("Verification: You are now signed up!")
elif age < 0:
    print("Verification: You haven't been born yet!")  # Corrected spelling
else:
    print("Verification: You are not eligible to sign up.")

# --- Example 2: Simple User Choice ---
response = input("Would you like food? (y/n): ")  # Corrected spelling

# We check if the response is "y"
if response == "y":
    print("Here, have some food!")
else:
    print("No food for you!")

# --- Example 3: Checking Boolean Flags ---
for_sale = True

if for_sale:
    print("Status: This item is for sale.")
else:
    print("Status: This item is not for sale.")
