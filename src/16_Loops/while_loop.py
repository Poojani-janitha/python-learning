# Lesson 16: While Loops
# A while loop executes a block of code as long as its condition remains True.
# Make sure to update the condition variables inside the loop to avoid infinite loops!

# --- Example 1: Force User Name Input ---
name = input("Enter your name: ")
while name == "":
    print("You did not enter a name. Please try again.")
    name = input("Enter your name: ")
print(f"Hello, {name}!\n")

# --- Example 2: Validate Age (No Negatives Allowed) ---
age = int(input("Enter your age: "))
while age < 0:
    print("Age cannot be negative. Please try again.")
    age = int(input("Enter your age: "))
print(f"You are {age} years old.\n")

# --- Example 3: Limit Range (Select number 1-10) ---
num = int(input("Enter a number between 1 and 10: "))
while num < 1 or num > 10:
    print("Number must be between 1 and 10. Please try again.")
    num = int(input("Enter a number between 1 and 10: "))
print(f"You entered {num}.")
