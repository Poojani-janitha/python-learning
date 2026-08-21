# Lesson 3: Type Casting 💱

## Overview
**Type Casting** (or type conversion) is the process of converting the value of one data type (integer, string, float, etc.) to another data type.

There are two types of type casting in Python:
1. **Implicit Type Conversion**: Python automatically performs the conversion (e.g., adding an integer to a float yields a float).
2. **Explicit Type Conversion**: The programmer manually converts the data type using built-in constructor functions:
   - `int()`: Converts a value to an integer.
   - `float()`: Converts a value to a float.
   - `str()`: Converts a value to a string.
   - `bool()`: Converts a value to a boolean.

## Core Concepts & Syntax

### Truthy and Falsy Values
When casting values to booleans:
- **`False` values**: `False`, `0`, `0.0`, `""` (empty string), `None`, and empty collections.
- **`True` values**: Any non-zero numeric value, any non-empty string or collection.

```python
bool("")   # Returns False
bool(" ")  # Returns True (contains a space character)
bool(0)    # Returns False
bool(5)    # Returns True
```

## Exercise/Demonstration
Refer to [typecasting.py](file:///e:/Python/src/03_Type_Casting/typecasting.py) for the hands-on code examples.
