# Lesson 6: Arithmetic Operators & Basic Math Functions
# This script demonstrates standard arithmetic operations, assignment operators,
# and basic built-in math functions.

# --- 1. Arithmetic Operators & Assignment Operators ---
friends = 0
print(f"Initial friends: {friends}")

# Addition and addition assignment
friends = friends + 6
friends += 1
print(f"After addition (+, +=): {friends}")

# Subtraction assignment
friends -= 1
print(f"After subtraction (-=): {friends}")

# Multiplication assignment
friends *= 3
print(f"After multiplication (*=): {friends}")

# Division assignment (always returns a float in Python 3.x)
friends /= 2
print(f"After division (/=): {friends}")

# Exponentiation (Power) assignment
friends **= 2
print(f"After exponentiation (**=): {friends}")

# Modulo operator (remainder of division)
remainder = 10 % 3
print(f"10 % 3 = {remainder} (remainder of division)")

# Integer division (floor division, discards remainder)
floor_div = 10 // 3
print(f"10 // 3 = {floor_div} (integer division)")


# --- 2. Built-in Math Functions ---
x = 3.92
y = -4
z = 5

print("\n--- Built-in Math Functions ---")
print(f"x = {x}, y = {y}, z = {z}")

# round() - round a number to the nearest integer
print(f"round(x) -> {round(x)}")

# abs() - absolute value of a number (distance from 0, converts negative to positive)
print(f"abs(y) -> {abs(y)}")

# pow(base, exponent) - raise a number to a power
print(f"pow(z, 2) -> {pow(z, 2)}")

# max() - find the largest value among inputs
print(f"max(x, y, z) -> {max(x, y, z)}")

# min() - find the smallest value among inputs
print(f"min(x, y, z) -> {min(x, y, z)}")
