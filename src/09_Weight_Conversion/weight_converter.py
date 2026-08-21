# Lesson 9: Weight Conversion Program
# Converts weight from Kilograms to Pounds or vice versa.
# Includes case-insensitive unit check and validation for invalid inputs.

weight = float(input("Enter the weight value: "))
unit = input("Enter the unit - Kilograms (K) or Pounds (L): ")

# Make the unit check case-insensitive using .upper()
unit_upper = unit.upper()

if unit_upper == "K":
    # 1 kg = 2.205 lbs
    converted_weight = weight * 2.205
    print(f"Your weight in Pounds (lbs) is: {round(converted_weight, 2)}")
elif unit_upper == "L":
    # 1 lb = 1 / 2.205 kg
    converted_weight = weight / 2.205
    print(f"Your weight in Kilograms (kg) is: {round(converted_weight, 2)}")
else:
    print(f"Error: '{unit}' is not a valid unit. Please use 'K' or 'L'.")
