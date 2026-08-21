# Lesson 8: Calculator Program 🧮

## Overview
This lesson demonstrates an application of **decision-making structures (`if-elif-else`)** and **arithmetic operations** combined with user inputs to build a functional command-line calculator.

## Key Concepts & Syntax

### Preventing Division-by-Zero Errors
Dividing any number by zero in mathematics is undefined. In Python, attempting to do so (`num1 / 0`) raises a `ZeroDivisionError` and terminates the program abruptly.
To prevent this, we check if the divisor is `0` before executing the division operator:
```python
if num2 == 0:
    print("Error: Division by zero is not allowed.")
else:
    result = num1 / num2
```

### Boolean Success Flags
We use a flag `is_valid_operation` to ensure we only output a final calculation if the inputs and operators were correct.

## Exercise/Demonstration
Refer to [calculator.py](file:///e:/Python/src/08_Calculator/calculator.py) for the hands-on code examples.
