# Lesson 13: String Methods 〰️

## Overview
Python provides a rich set of built-in methods to manipulate and inspect strings. A critical concept is that **strings are immutable**. This means when you call a string method, it does not change the original string; instead, it returns a new string.

## Core Concepts & Syntax

### Popular String Methods
- `upper()`: Returns the string in uppercase.
- `lower()`: Returns the string in lowercase.
- `find(substring)`: Returns the lowest index of the substring if found, or `-1` if not found.
- `replace(old, new)`: Returns a copy of the string with all occurrences of `old` replaced by `new`.
- `isdigit()`: Returns `True` if the string consists of only digits.
- `isalpha()`: Returns `True` if the string consists of only alphabetic characters.
- `count(substring)`: Returns the number of occurrences of the substring.
- `strip()`: Removes leading and trailing whitespace.
- `capitalize()`: Capitalizes the first character and lowers the rest.

### Checking for Specific Characters
- **To check if a character exists**: Use the `in` operator (e.g. `" " in username`).
- **To check if a string contains any digits**: Use a generator expression with `any()` (e.g. `any(char.isdigit() for char in username)`).

## Exercises/Demonstrations
- **String Methods Overview**: See [string_methods.py](file:///e:/Python/src/13_String_Methods/string_methods.py)
- **Username Validator**: See [validate_username.py](file:///e:/Python/src/13_String_Methods/validate_username.py)
