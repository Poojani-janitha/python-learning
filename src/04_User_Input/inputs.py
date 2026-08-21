# Lesson 4: User Input - Basic Usage
# The input() function allows the user to type text into the console.
# Note: input() always returns a string (str). We must cast it to perform math.

# 1. Reading string input
name = input("What is your name? ")

# 2. Reading numeric input (Requires explicit type casting)
# We cast the returned string to int immediately to allow addition.
age = int(input("What is your age? ")) 

# 3. Performing arithmetic on the converted variable
future_age = age + 5

# 4. Displaying the output
print(f"Hello {name}!")
print(f"You are {age} years old. In 5 years, you will be {future_age} years old.")
