# Lesson 16-18: Loops ♾️🔁

## Overview
Loops are control structures used to repeat a block of code. Python supports two main types of loops:
1. **`while` loops**: Repeats code as long as a condition is `True`. Used when the number of iterations is not known beforehand.
2. **`for` loops**: Iterates over a sequence (such as a range of numbers, characters in a string, or elements in a list). Used when the number of iterations is pre-determined.

---

## Lesson 16: While Loops
Executes code as long as its condition is `True`.
```python
while condition:
    # code to repeat
```

> [!CAUTION]
> Always ensure the loop's condition will eventually evaluate to `False`. Otherwise, you will create an **infinite loop**, which runs forever and can crash your system.

### Validation Loops
A common use case for `while` loops is validating user input, forcing the user to re-enter values until they are correct. See [while_loop.py](file:///e:/Python/src/16_Loops/while_loop.py).

---

## Lesson 17: Compound Interest Calculator
This practical application uses several `while` loops to validate user input (ensuring principal, rate, and time are all $> 0$) before performing the compound interest calculations.

### Formula
$$A = P \times \left(1 + \frac{R}{100}\right)^T$$
- $A$: Final Balance
- $P$: Principal Amount
- $R$: Interest Rate (%)
- $T$: Time (years)

See [compound_interest_calculator.py](file:///e:/Python/src/16_Loops/compound_interest_calculator.py).

---

## Lesson 18: For Loops & Range
Iterates over a sequence. We often pair `for` loops with the `range()` function.

### The `range()` Function
`range(start, stop, step)` generates a sequence of numbers:
- **`start`**: Inclusive (default: `0`).
- **`stop`**: Exclusive (required).
- **`step`**: Increment value (default: `1`).

```python
# Iterates 1, 3, 5, 7, 9
for i in range(1, 10, 2):
    print(i)
```

### Loop Control Statements
- **`continue`**: Skips the current iteration and jumps to the next one.
- **`break`**: Terminates the loop immediately.
- **`pass`**: A null statement that serves as a placeholder.

See [for_loop.py](file:///e:/Python/src/16_Loops/for_loop.py).
