# Lesson 13: String Methods
# Strings in Python are immutable (cannot be changed in place).
# All string methods return a new string, leaving the original string unchanged.

name = input("Enter your name: ")

# 1. upper() - Convert string to uppercase
upper_name = name.upper()
print(f"your name in upper case is: '{upper_name}'")

# 2. lower() - Convert string to lowercase
lower_name = name.lower()
print(f"your name in lower case is: '{lower_name}'")

# 3. find(substring) - Find the first occurrence of a substring (returns -1 if not found)
# Note: Fixed original code mismatch (it searched for 'l' but printed 'a')
index_of_l = name.find("l")
print(f"the index of 'l' in your name is: {index_of_l}")

# 4. replace(old, new) - Replace occurrences of a substring
replaced_name = name.replace("a", "A")
print(f"your name with 'a' replaced by 'A' is: '{replaced_name}'")

# 5. isdigit() - Checks if the string contains only numeric digits
if name.isdigit():
    print("your name contains only digits")
else:
    print("your name does not contain only digits")

# 6. isalpha() - Checks if the string contains only alphabetical characters (no spaces, numbers, or punctuation)
if name.isalpha():
    print("your name contains only alphabets")
else:
    print("your name does not contain only alphabets (or contains spaces/digits)")

# 7. count(substring) - Counts occurrences of a substring
count_a = name.count("a")
print(f"the number of times 'a' appears in your name is: {count_a}")

# --- Additional Useful String Methods ---
# 8. strip() - Removes leading and trailing whitespaces
clean_name = name.strip()
print(f"your name with leading/trailing whitespaces removed: '{clean_name}'")

# 9. capitalize() - Capitalizes the first character and makes the rest lowercase
capitalized_name = name.strip().capitalize()
print(f"your name capitalized: '{capitalized_name}'")
