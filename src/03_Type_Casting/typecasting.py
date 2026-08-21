# Lesson 3: Type Casting
# Type casting is the process of converting a value from one data type to another.
# We use functions like str(), int(), float(), and bool().

# --- Original variables and types ---
name = "pooja"
age = 20
gpa = 3.5
is_student = True

print("--- Original Types ---")
print(f"name: {name} (type: {type(name)})")
print(f"age: {age} (type: {type(age)})")
print(f"gpa: {gpa} (type: {type(gpa)})")
print(f"is_student: {is_student} (type: {type(is_student)})")

# --- Explicit Type Casting ---
print("\n--- Explicit Type Casting ---")

# 1. Float to Integer (Truncates decimals)
gpa_as_int = int(gpa)
print(f"GPA {gpa} cast to int: {gpa_as_int} (type: {type(gpa_as_int)})")

# 2. Integer to String (Enables string concatenation instead of addition)
age_as_str = str(age)
print(f"Age {age} cast to str: '{age_as_str}' (type: {type(age_as_str)})")
age_concatenated = age_as_str + "5"  # Concatenation
print(f"Concatenating age_as_str + '5': '{age_concatenated}'")

# 3. String/Number to Boolean
# Any empty sequence or 0 evaluates to False. Non-empty/non-zero values evaluate to True.
name_as_bool = bool(name)
print(f"Non-empty name '{name}' cast to bool: {name_as_bool}")

empty_str_bool = bool("")
print(f"Empty string '' cast to bool: {empty_str_bool}")

zero_bool = bool(0)
print(f"Number 0 cast to bool: {zero_bool}")

non_zero_bool = bool(42)
print(f"Number 42 cast to bool: {non_zero_bool}")

# --- Implicit Type Casting (Additional Concept) ---
# Python automatically converts one data type to another without programmer intervention.
print("\n--- Implicit Type Casting ---")
x = 10     # int
y = 2.5    # float
result = x + y
print(f"Adding int ({x}) and float ({y}) results in: {result} (type: {type(result)})")
