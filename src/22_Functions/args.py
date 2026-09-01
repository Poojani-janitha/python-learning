# Lesson 22 (Part 4): *args and **kwargs in Python
# 
# *args   : Arbitrary Positional Arguments. Packs varying number of positional arguments into a TUPLE.
# **kwargs: Arbitrary Keyword Arguments. Packs varying number of keyword arguments into a DICTIONARY.
# 
# Both allow functions to accept a dynamic/flexible number of arguments.

# --- Example 1: Using *args (Variable Positional Arguments) ---
def add(*args):
    """Calculates the sum of any number of numerical arguments."""
    print(f"Passed args (Type: {type(args)}): {args}")
    total = 0
    for arg in args:
        total += arg
    return total

print("--- *args Example (Summing Numbers) ---")
print("Sum of (1, 3, 2, 5, 6):", add(1, 3, 2, 5, 6))
print("Sum of (10, 20):", add(10, 20))
print("Sum with no arguments:", add())
print()


# --- Example 2: *args with Regular Parameters ---
def display_shopping_list(store_name, *items):
    """Displays store name and a variable list of shopping items."""
    print(f"Shopping List for {store_name}:")
    for index, item in enumerate(items, start=1):
        print(f"  {index}. {item}")

print("--- *args with Regular Parameter ---")
display_shopping_list("Supermarket", "Milk", "Bread", "Eggs", "Cheese")
print()


# --- Example 3: Using **kwargs (Variable Keyword Arguments) ---
def print_user_profile(**kwargs):
    """Prints user profile details passed as arbitrary keyword arguments."""
    print(f"Passed kwargs (Type: {type(kwargs)}): {kwargs}")
    for key, value in kwargs.items():
        print(f"  {key.capitalize()}: {value}")

print("--- **kwargs Example (User Profile) ---")
print_user_profile(name="Poojani", age=21, city="Delhi", occupation="Developer")
print()


# --- Example 4: Combining Standard Parameters, *args, and **kwargs ---
# Order Rule: standard_params, *args, default_params, **kwargs
def shipping_label(name, *items, destination="Home", **delivery_notes):
    """Combines regular parameters, *args, default parameters, and **kwargs."""
    print(f"Shipping Label for: {name}")
    print(f"Destination: {destination}")
    print("Items to ship:")
    for item in items:
        print(f" - {item}")
    print("Delivery Notes:")
    for key, note in delivery_notes.items():
        print(f" - {key}: {note}")

print("--- Combining Standard Params, *args, and **kwargs ---")
shipping_label("Janitha", "Laptop", "Mouse", "Keyboard", destination="Office", express=True, instructions="Leave at front desk")