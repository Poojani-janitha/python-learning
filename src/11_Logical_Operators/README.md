# Lesson 11: Logical Operators 🌦️

## Overview
Logical operators are used to connect and combine multiple conditional statements. In Python, these are written in plain English as words: `and`, `or`, and `not`.

## Core Concepts & Syntax

### 1. `or` Operator
Evaluates to `True` if **at least one** of the conditions is `True`.
```python
if temperature < 20 or is_raining:
    print("Action needed.")
```

### 2. `and` Operator
Evaluates to `True` only if **both** conditions are `True`.
```python
if temperature >= 28 and is_sunny:
    print("Action needed.")
```

### 3. `not` Operator
Inverts the truth value of a condition. If the condition is `True`, `not` makes it `False`, and vice versa.
```python
if not is_sunny:
    print("It's cloudy.")
```

## Operator Precedence
When combining operators, the order of evaluation is:
1. `not` (Highest precedence)
2. `and`
3. `or` (Lowest precedence)

You can use parentheses `()` to group expressions and force a specific order of evaluation.

## Exercise/Demonstration
Refer to [logical_operators.py](file:///e:/Python/src/11_Logical_Operators/logical_operators.py) for the hands-on code examples.
