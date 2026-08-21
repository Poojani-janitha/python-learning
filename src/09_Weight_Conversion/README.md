# Lesson 9: Weight Conversion Program 🏋️

## Overview
This program converts weights between Kilograms (`K` or `kg`) and Pounds (`L` or `lbs`). It demonstrates unit checking, case insensitivity, and calculations with float precision.

## Key Concepts & Syntax

### Case Insensitivity in User Inputs
When comparing string input, the case matters (e.g. `'k' == 'K'` is `False`). We can handle case-insensitive input checking by converting strings to uppercase using the `.upper()` method (or lowercase using `.lower()`).

```python
unit = input("Enter unit (K or L): ").upper()
if unit == "K":
    # checks for both 'k' and 'K'
```

### Conversions
- **Kilograms to Pounds**: Multiply by $2.205$.
- **Pounds to Kilograms**: Divide by $2.205$.

## Exercise/Demonstration
Refer to [weight_converter.py](file:///e:/Python/src/09_Weight_Conversion/weight_converter.py) for the hands-on code examples.
