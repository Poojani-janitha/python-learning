# Lesson 15: Format Specifiers 💬

## Overview
**Format specifiers** are used within f-strings to format variables. They control precision, alignment, padding, signs, and commas for numerical values.

## Syntax
```python
f"{value:flags}"
```

## Available Formatting Flags
- **`:.Nf`**: Rounds float value to exactly `N` decimal places.
- **`:N`**: Allocates `N` characters of width (right-aligned by default).
- **`:<N`**: Left-aligns value within `N` spaces of width.
- **`:>N`**: Right-aligns value within `N` spaces of width.
- **`:^N`**: Center-aligns value within `N` spaces of width.
- **`:0N`**: Pads numbers with leading zeros up to `N` characters of width.
- **`:+`**: Displays a sign (`+` for positive numbers, `-` for negative numbers).
- **`:,`**: Places commas as a thousands separator.

## Combined Formatting
You can combine these flags in the format specifier (e.g. `:+,.2f` applies sign display, comma separation, and rounds to 2 decimal places).

```python
price = 12345.6789
print(f"Price: {price:+,.2f}") # Output: +12,345.68
```

## Exercise/Demonstration
Refer to [format_specifiers.py](file:///e:/Python/src/15_Format_Specifiers/format_specifiers.py) for the hands-on code examples.
