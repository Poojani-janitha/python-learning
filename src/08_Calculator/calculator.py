# Lesson 8: Calculator Program
# A simple calculator that performs addition, subtraction, multiplication, and division.
# This version includes input validation and prevents division-by-zero crashes.

operator = input("Enter an operator (+, -, *, /): ")
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

# Track whether the operation was valid and successful
is_valid_operation = True
result = 0.0

if operator == "+":
    result = num1 + num2
elif operator == "-":
    result = num1 - num2
elif operator == "*":
    result = num1 * num2
elif operator == "/":
    # Prevent division by zero runtime error
    if num2 == 0:
        print("Error: Division by zero is not allowed.")
        is_valid_operation = False
    else:
        result = num1 / num2
else:
    print("Error: Please enter a valid operator (+, -, *, /).")
    is_valid_operation = False

# Only print the result if the calculation was successful
if is_valid_operation:
    print(f"Result: {num1} {operator} {num2} = {result}")
