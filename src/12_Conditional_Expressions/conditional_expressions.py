# Lesson 12: Conditional Expressions
# A conditional expression (often called a ternary operator) is a one-line shortcut 
# for an if-else statement.
# Syntax: value_if_true if condition else value_if_false

num = 5
print(f"Number to test: {num}")

# 1. Simple inline conditional printing
print("Positive" if num > 0 else "Negative")

# 2. Assigning the result of a conditional expression to a variable
result = "EVEN" if num % 2 == 0 else "ODD"
print(f"The number {num} is {result}.")

# 3. Comparing two numbers
a = 5
b = 7
min_num = a if a < b else b
max_num = a if a > b else b

print(f"a: {a}, b: {b}")
print(f"Minimum: {min_num}")
print(f"Maximum: {max_num}")
