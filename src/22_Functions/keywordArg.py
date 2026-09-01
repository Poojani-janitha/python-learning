# Lesson 22 (Part 3): Keyword Arguments in Python
# 
# Arguments passed to functions can be:
#   1. Positional Arguments: Order MATTERS. Bound by position.
#   2. Keyword Arguments: Preceded by an identifier (`key=value`). Order does NOT matter!
# 
# Rule: Positional arguments MUST always come before Keyword arguments!

# --- Example 1: Positional vs Keyword Arguments ---
def hello(first, middle, last):
    """Prints a greeting combining first, middle, and last names."""
    print(f"Hello, {first} {middle} {last}!")

print("--- Positional Arguments (Order Matters) ---")
# If positional order is wrong, the output becomes incorrect!
hello("Pooja", "Sharma", "Bhatt")

print("\n--- Keyword Arguments (Order Does NOT Matter) ---")
# Using key=value pairs ensures parameters receive correct values regardless of order
hello(first="Pooja", middle="Sharma", last="Bhatt")
hello(last="Bhatt", first="Pooja", middle="Sharma")
print()


# --- Example 2: Combining Positional and Keyword Arguments ---
print("--- Mixing Positional & Keyword Arguments ---")
# Rule: Positional arguments MUST come before keyword arguments.
hello("Pooja", last="Bhatt", middle="Sharma")
print()


# --- Example 3: Built-in Keyword Arguments in print() ---
print("--- Built-in Keyword Arguments (sep and end) ---")
print("Python", "Java", "C++", sep=" | ", end=" <-- Programming Languages\n")
print()


# --- Example 4: Keyword-Only Parameters (* Parameter) ---
# Parameters placed after `*` MUST be passed using keyword arguments.
def create_user(username, email, *, role="User", is_active=True):
    """Forces 'role' and 'is_active' to be passed as keyword arguments."""
    print(f"User: {username} | Email: {email} | Role: {role} | Active: {is_active}")

print("--- Keyword-Only Parameters ---")
create_user("poojani", "pooja@example.com", role="Admin")