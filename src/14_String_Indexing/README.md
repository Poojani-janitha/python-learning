# Lesson 14: String Indexing ✂️

## Overview
**Indexing** allows you to access individual characters within a sequence (like a string or a list) by referencing their position. In Python, indexing starts at `0` for the first element.

**Slicing** allows you to extract a substring from a string.

## Slicing Syntax
```python
string[start:end:step]
```
- **`start`**: The index where the slice begins (inclusive). Defaults to `0`.
- **`end`**: The index where the slice ends (exclusive). Defaults to the end of the string.
- **`step`**: Determines the stride or increment. Defaults to `1`.

## Key Slicing Examples
Given the string `s = "1234-5678"`:
- **Single Item**: `s[0]` -> `"1"`
- **Negative Index**: `s[-1]` -> `"8"` (accesses from the end)
- **Substring**: `s[5:9]` -> `"5678"`
- **Everything from Index**: `s[5:]` -> `"5678"`
- **Every Nth Character**: `s[::2]` -> `"13-68"`
- **Reversing a String**: `s[::-1]` -> `"8765-4321"`

## Exercise/Demonstration
Refer to [string_indexing.py](file:///e:/Python/src/14_String_Indexing/string_indexing.py) for the hands-on code examples.
