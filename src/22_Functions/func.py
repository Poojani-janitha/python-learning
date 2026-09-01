# Lesson 22: Functions in Python
# 
# A Function is a reusable block of code designed to perform a specific task.
# Functions only execute when explicitly called.
# Benefits:
#   - Eliminates duplicate code (DRY Principle: Don't Repeat Yourself).
#   - Improves code organization, modularity, and maintainability.
# Defined using the `def` keyword.

# --- Example 1: Basic Function (No Parameters, No Return) ---
def hello():
    """Prints a simple generic greeting message."""
    print("Hello! Welcome to Python Functions.")

print("--- Calling Basic Function ---")
hello()
print()


# --- Example 2: Function with a Single Parameter ---
# 'name' is a parameter (variable placeholder)
def hello_name(name):
    """Greets a user by name."""
    print(f"Hello, {name}!")

print("--- Function with Parameter ---")
hello_name("poojani")  # "poojani" is the argument (actual value)
print()


# --- Example 3: Function with Multiple Parameters ---
def hello_name_age(name, age):
    """Prints a personalized greeting with name and age."""
    print(f"Hello, {name}! Your age is {age}.")

print("--- Function with Multiple Parameters ---")
hello_name_age("poojani", 20)
print()


# --- Example 4: Default Parameter Values ---
# Default parameters are used when no argument is provided during invocation.
def greet_user(name="Guest", age=18):
    """Greets a user with default fallback values if none provided."""
    print(f"Welcome, {name}! (Age registered: {age})")

print("--- Default Parameter Values ---")
greet_user()                  # Uses default values ("Guest", 18)
greet_user("Janitha", 25)     # Overrides default values
print()


# --- Example 5: Functions with Return Values ---
# 'return' sends a result back to the caller instead of just printing it.
def add_numbers(a, b):
    """Adds two numbers and returns the result."""
    return a + b

def multiply_numbers(a, b):
    """Multiplies two numbers and returns the result."""
    return a * b

print("--- Return Values ---")
result_sum = add_numbers(15, 25)
print("Result of addition (15 + 25):", result_sum)

result_mult = multiply_numbers(4, 5)
print("Result of multiplication (4 * 5):", result_mult)
print()


# --- Example 6: Returning Multiple Values ---
# Python can return multiple values as a tuple.
def calculate(a, b):
    """Performs addition and multiplication simultaneously."""
    sum_val = a + b
    product_val = a * b
    return sum_val, product_val  # Returns a tuple (sum_val, product_val)

print("--- Returning Multiple Values ---")
s, p = calculate(10, 3)
print(f"For numbers 10 and 3 -> Sum: {s}, Product: {p}")



def add(a,b):
    return a+b;

a=add(1,2)
print("The sum of",a)
