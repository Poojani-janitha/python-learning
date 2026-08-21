# Lesson 12: Conditional Expressions ❓

## Overview
A **conditional expression** (also known as a ternary operator in other languages) is a one-line shortcut for a basic `if-else` statement. It evaluates a condition and returns one value if `True`, and another if `False`.

## Syntax
```python
value_if_true if condition else value_if_false
```

## Key Examples
1. **Direct Printing**:
   ```python
   print("Even" if num % 2 == 0 else "Odd")
   ```
2. **Variable Assignment**:
   ```python
   min_value = a if a < b else b
   ```

## Best Practices
Conditional expressions are useful for keeping your code concise, but they should only be used for simple assignments or statements. If you have complex logic or multiple nested conditions, use standard `if-elif-else` blocks for readability.

## Exercise/Demonstration
Refer to [conditional_expressions.py](file:///e:/Python/src/12_Conditional_Expressions/conditional_expressions.py) for the hands-on code examples.
