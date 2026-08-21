# Lesson 6: Arithmetic & Math 📐

## Overview
Python supports various arithmetic operations and provides mathematical functions through built-in capabilities and the standard `math` module.

## Core Concepts & Syntax

### Arithmetic Operators
- `+` Addition
- `-` Subtraction
- `*` Multiplication
- `/` Division (always returns a float, e.g. `4 / 2` is `2.0`)
- `//` Integer Division (floored division, e.g. `5 // 2` is `2`)
- `%` Modulo (returns the remainder of division, e.g. `5 % 2` is `1`)
- `**` Exponentiation (power, e.g. `2 ** 3` is `8`)

### Assignment Operators (Shorthands)
- `x += 1` (equivalent to `x = x + 1`)
- `x -= 1`
- `x *= 2`
- `x /= 2`
- `x //= 2`
- `x **= 2`

### Built-in Math Functions
- `round(number[, ndigits])`: Rounds a number to a specified number of decimals.
- `abs(number)`: Returns the absolute (positive) value of a number.
- `pow(base, exp)`: Raises base to power exp.
- `max(a, b, c, ...)`: Returns the maximum value.
- `min(a, b, c, ...)`: Returns the minimum value.

### The `math` Module
To use advanced math operations, you must import the `math` module:
- `math.pi`: The mathematical constant $\pi$ (approx. 3.14159).
- `math.e`: Euler's number $e$ (approx. 2.71828).
- `math.sqrt(x)`: Returns the square root of $x$.
- `math.ceil(x)`: Rounds $x$ up to the nearest integer.
- `math.floor(x)`: Rounds $x$ down to the nearest integer.

> [!IMPORTANT]
> **Warning on File Naming**: Never name your script `math.py` when using `import math`. Doing so creates a circular dependency where Python imports your own file instead of the built-in standard library module, causing errors like `AttributeError: module 'math' has no attribute 'pi'`.

## Exercises/Demonstrations
- **Arithmetic & Built-ins**: See [arithmetic.py](file:///e:/Python/src/06_Arithmetic_Math/arithmetic.py)
- **Circle & Hypotenuse Calculations**: See [math_functions.py](file:///e:/Python/src/06_Arithmetic_Math/math_functions.py)
