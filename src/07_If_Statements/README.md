# Lesson 7: If Statements 🤔

## Overview
An `if` statement is used for decision-making. It runs a block of code only if the specified condition evaluates to `True`.

## Core Concepts & Syntax

### Basic Structure
- **`if`**: Evaluates the initial condition.
- **`elif`** (short for else if): Evaluates subsequent conditions if the previous conditions were `False`. You can have multiple `elif` blocks.
- **`else`**: Executes if all preceding conditions evaluate to `False`.

```python
if condition1:
    # Executes if condition1 is True
elif condition2:
    # Executes if condition1 is False AND condition2 is True
else:
    # Executes if all conditions above are False
```

### Indentation
Python relies on indentation (whitespace at the beginning of a line) to define the scope of the code block. Standard indentation is 4 spaces. Incorrect indentation will cause an `IndentationError`.

### Comparison Operators
- `==` Equal to
- `!=` Not equal to
- `<` Less than
- `>` Greater than
- `<=` Less than or equal to
- `>=` Greater than or equal to

## Exercise/Demonstration
Refer to [if_statements.py](file:///e:/Python/src/07_If_Statements/if_statements.py) for the hands-on code examples.
