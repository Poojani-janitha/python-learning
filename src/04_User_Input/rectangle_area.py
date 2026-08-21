# Lesson 4: User Input - Exercise (Rectangle Area Calculator)
# This script prompts the user for the length and width of a rectangle,
# casts the values to floats, calculates the area, and prints the result.

# 1. Prompt user for dimensions (converting string input to float)
length = float(input("Enter the length of the rectangle: "))
width = float(input("Enter the width of the rectangle: "))

# 2. Calculate area
area = length * width

# 3. Print the result
print(f"The area of the rectangle is: {area} square units")
