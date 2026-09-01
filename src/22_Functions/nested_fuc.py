# Lesson 22 (Part 2): Nested Function Calls & Inner Functions
# 
# 1. Nested Function Calls: Function calls placed inside other function calls.
#    - Evaluated from innermost to outermost: inner_func() -> outer_func().
#    - Reduces intermediate variables and makes code concise.
# 
# 2. Inner / Nested Functions: Functions defined inside another function.
#    - Useful for encapsulation, helper functions, and variable scoping.

# --- Example 1: Step-by-Step Execution vs Nested Function Calls ---
# Step-by-Step approach (Multi-line with temporary variables)
print("--- Step-by-Step Execution ---")
num_input = "-3.14159"  # Simulated input value
num_float = float(num_input)
num_abs = abs(num_float)
num_rounded = round(num_abs)
print("Step-by-step result:", num_rounded)

# Nested Function Calls approach (Single-line execution from inside-out)
# Execution Order: string -> float() -> abs() -> round() -> print()
print("\n--- Nested Function Calls (1-Liner) ---")
print("Nested result:", round(abs(float(num_input))))
print()


# --- Example 2: Inner / Nested Functions (Function Scoping) ---
# An inner function is defined within an outer function and can access outer scope variables.
def outer_greeting(name):
    """Outer function containing a nested helper function."""
    
    def format_name():
        """Inner helper function (encapsulated inside outer_greeting)."""
        return name.strip().title()
    
    formatted = format_name()
    print(f"Hello, {formatted}! Welcome to nested functions.")

print("--- Calling Outer Function with Nested Helper ---")
outer_greeting("  poojani janitha  ")
print()


# --- Example 3: Practical Inner Function (Discount & Tax Calculation) ---
def calculate_price(price, tax_rate, discount):
    """Calculates final price using nested helper functions."""
    
    def apply_discount():
        return price * (1 - discount)
    
    def apply_tax(discounted_price):
        return discounted_price * (1 + tax_rate)
    
    final_amount = apply_tax(apply_discount())
    return round(final_amount, 2)

print("--- Nested Math Helper Functions ---")
total_bill = calculate_price(100.0, tax_rate=0.05, discount=0.10)
print(f"Final bill amount (Base $100, 10% off, 5% tax): ${total_bill}")

