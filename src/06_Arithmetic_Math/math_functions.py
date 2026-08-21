# Lesson 6: Advanced Math Functions (using the 'math' module)
# Note: This file is named math_functions.py to avoid shadowing the built-in math module.
# If you name your file math.py, Python will try to import it instead of the system library.

import math

print("--- Standard Math Constants ---")
print(f"math.pi (pi): {math.pi}")
print(f"math.e (Euler's number): {math.e}")

print("\n--- Math Module Functions ---")
# math.sqrt(x) - returns the square root of x
print(f"math.sqrt(16): {math.sqrt(16)}")

# math.pow(x, y) - returns x raised to the power y (as a float)
print(f"math.pow(2, 3): {math.pow(2, 3)}")

# math.ceil(x) - rounds a number UP to the nearest integer
print(f"math.ceil(3.1): {math.ceil(3.1)}")

# math.floor(x) - rounds a number DOWN to the nearest integer
print(f"math.floor(3.7599952): {math.floor(3.7599952)}")

# --- Exercise 1: Circle Circumference & Area ---
print("\n--- Circle Circumference & Area Calculator ---")
radius = float(input("Enter the radius of the circle: "))

circumference = 2 * math.pi * radius
area = math.pi * math.pow(radius, 2)

print(f"Circumference of the circle: {round(circumference, 2)} units")
print(f"Area of the circle: {round(area, 2)} square units")

# --- Exercise 2: Hypotenuse of a Right-Angled Triangle ---
print("\n--- Hypotenuse Calculator (Pythagorean Theorem) ---")
a = float(input("Enter side a length: "))
b = float(input("Enter side b length: "))

c = math.sqrt(math.pow(a, 2) + math.pow(b, 2))
print(f"The length of the hypotenuse c is: {round(c, 2)}")
