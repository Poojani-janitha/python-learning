# Lesson 2: Variables ❎

## Overview
A **variable** is a container for storing data values. In Python, variables are created when you assign a value to them. Python is dynamically typed, meaning you do not need to specify the data type of a variable when you declare it, and it can change types during execution.

## Key Data Types
1. **String (`str`)**: Text enclosed in single or double quotes.
   - Example: `name = "pooja"`
2. **Integer (`int`)**: Whole numbers, positive or negative, without decimals.
   - Example: `age = 20`
3. **Float (`float`)**: Real numbers containing one or more decimals.
   - Example: `price = 9.99`
4. **Boolean (`bool`)**: Logical values representing `True` or `False`.
   - Example: `is_student = True`

## Core Concepts & Syntax

### F-strings (Formatted String Literals)
F-strings provide a concise and convenient way to embed expressions inside string literals. You prefix the string with `f` or `F` and write Python expressions inside `{}`.
```python
name = "pooja"
print(f"Hello {name}!")
```

### Multiple Assignment
Python allows you to assign values to multiple variables in a single line.
- **Different values**:
  ```python
  x, y, z = 1, 2, 3
  ```
- **Same value**:
  ```python
  a = b = c = 0
  ```

## Exercise/Demonstration
Refer to [variables.py](file:///e:/Python/src/02_Variables/variables.py) for the hands-on code examples.
