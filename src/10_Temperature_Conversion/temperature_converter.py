# Lesson 10: Temperature Conversion Program (New)
# Converts temperatures between Celsius (C) and Fahrenheit (F).

temp = float(input("Enter the temperature value: "))
unit = input("Is this temperature in Celsius (C) or Fahrenheit (F)? ")

# Convert to uppercase to make the check case-insensitive
unit_upper = unit.upper()

if unit_upper == "C":
    # Celsius to Fahrenheit conversion formula: (C * 9/5) + 32
    converted_temp = (temp * 9 / 5) + 32
    print(f"{temp}°C is equal to {round(converted_temp, 2)}°F")
elif unit_upper == "F":
    # Fahrenheit to Celsius conversion formula: (F - 32) * 5/9
    converted_temp = (temp - 32) * 5 / 9
    print(f"{temp}°F is equal to {round(converted_temp, 2)}°C")
else:
    print(f"Error: '{unit}' is not a valid unit. Please enter 'C' or 'F'.")
