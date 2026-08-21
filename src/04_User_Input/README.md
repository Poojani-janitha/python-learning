# Lesson 4: User Input ⌨️

## Overview
The `input()` function is used to accept user inputs from the console. It pauses the program execution and waits for the user to type something and press the Enter key.

## Key Concepts & Syntax

### Default Return Type
The `input()` function **always returns a string (`str`)**, regardless of what the user types.
If you need to perform calculations with the input, you must explicitly convert (typecast) it to a numeric data type like `int` or `float`.

```python
# Reading a string
name = input("Enter your name: ")

# Reading and converting to integer
age = int(input("Enter your age: "))

# Reading and converting to float
price = float(input("Enter the price: "))
```

> [!WARNING]
> If the user enters a non-numeric string (e.g., "abc") when you try to cast it to `int` or `float`, Python will raise a `ValueError` and crash the program.

## Exercises/Demonstrations
- **Basic Input**: See [inputs.py](file:///e:/Python/src/04_User_Input/inputs.py)
- **Rectangle Area Calculator**: See [rectangle_area.py](file:///e:/Python/src/04_User_Input/rectangle_area.py)
