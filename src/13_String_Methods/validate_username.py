# Lesson 13: String Methods - Exercise (Username Validator)
# This script validates a username based on three specific rules:
# 1. Username cannot be more than 12 characters long.
# 2. Username must not contain spaces.
# 3. Username must not contain digits (must be alphabetical).
#
# Note: Fixed critical logical errors from the original script:
# - Original checked 'not username.isdigit()' which incorrectly triggered 
#   for any non-digit string (e.g., standard alphabetical usernames).
# - Original checked 'not username.isalpha()' to test for spaces, which is too broad.

username = input("Enter your username: ")

# We will use a flag to track validation status
is_valid = True

# Rule 1: Length check (cannot exceed 12 characters)
if len(username) > 12:
    print("Invalid: Username cannot be more than 12 characters.")
    is_valid = False

# Rule 2: Space check
if " " in username:
    print("Invalid: Username must not contain spaces.")
    is_valid = False

# Rule 3: Digit check (no digits allowed)
# any() combined with isdigit() checks if at least one character in the string is a digit.
if any(char.isdigit() for char in username):
    print("Invalid: Username must not contain digits.")
    is_valid = False

# Summary result
if is_valid:
    print(f"Success! '{username}' is a valid username.")
else:
    print("Validation failed. Please try again.")
