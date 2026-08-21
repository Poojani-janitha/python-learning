# Lesson 11: Logical Operators
# Logical operators are used to combine conditional statements: 'and', 'or', and 'not'.

temperature = 23  # Corrected spelling
is_raining = True  # Corrected spelling
is_sunny = True

print(f"Current temperature: {temperature}°C")
print(f"Is raining? {is_raining}")
print(f"Is sunny? {is_sunny}")

# --- 1. 'or' operator (At least one condition must be True) ---
print("\n--- Testing 'or' Operator ---")
if temperature < 20 or is_raining:
    print("It is a cold or wet day. (Stay inside!)")
else:
    print("It is not a cold/wet day.")

# --- 2. 'and' operator (Both conditions must be True) ---
print("\n--- Testing 'and' Operator ---")
if temperature >= 28 and is_sunny:
    print("It is hot and sunny outside. (Wear sunscreen!)")  # Corrected spelling
else:
    print("It is not hot and sunny.")

# --- 3. 'not' operator (Reverses the boolean state: True becomes False, False becomes True) ---
print("\n--- Testing 'not' Operator ---")
if not is_sunny:
    print("It's cloudy. (Corrected spelling)")
else:
    print("It is sunny.")
