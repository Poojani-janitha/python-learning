# Lesson 2: Variables
# A variable is a container for a value (string, integer, float, boolean).
# In Python, variables are dynamically typed, meaning you don't need to declare their type.

# --- 1. Strings (text) ---
first_name = "pooja"
print(f"First Name: {first_name}")
print(f"Hello {first_name}!")  # Using an f-string (formatted string literal)

# --- 2. Integers (whole numbers) ---
age = 20
print(f"Your age in 5 years will be: {age + 5}")

# --- 3. Floats (decimal numbers) ---
price = 9.99
print(f"The price is: ${price}")
print(f"The price formatted to 2 decimal places: ${price:.2f}")

# --- 4. Booleans (True or False) ---
is_student = True
print(f"Are you a student? {is_student}") 

if is_student:
    print("Verification: You are a student.")
else:
    print("Verification: You are not a student.")

# --- 5. Multiple Assignment (Additional Concept) ---
# You can assign values to multiple variables in one line.
x, y, z = 1, 2, 3
print(f"x: {x}, y: {y}, z: {z}")

# You can also assign the same value to multiple variables.
a = b = c = 0
print(f"a: {a}, b: {b}, c: {c}")
