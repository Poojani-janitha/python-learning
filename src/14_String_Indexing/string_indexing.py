# Lesson 14: String Indexing and Slicing
# Indexing is used to access individual characters of a string using their index (starts at 0).
# Slicing is used to extract a portion of a string.
# Syntax: string[start:end:step]
# - start: Starting index (inclusive, default is 0)
# - end: Ending index (exclusive, default is length of string)
# - step: Index increment (default is 1)

credit_card_number = "1234-5678-9012-3456"
print(f"Credit Card Number: {credit_card_number}\n")

# 1. Single character indexing (0 is the first character)
print(f"First character credit_card_number[0]: {credit_card_number[0]}")

# 2. Positive slicing (extract characters from index 5 to 8, index 9 is excluded)
print(f"Characters at [5:9]: '{credit_card_number[5:9]}' (expects: '5678')")

# 3. Negative indexing & slicing (extract the last 4 characters)
# -1 is the last character, -4 is the fourth from the last.
print(f"Last 4 characters [-4:]: '{credit_card_number[-4:]}' (expects: '3456')")

# 4. Slicing with start index only (goes until the end of the string)
print(f"From index 5 to end [5:]: '{credit_card_number[5:]}'")

# 5. Slicing with step value (extracts every second character)
print(f"Every second character [::2]: '{credit_card_number[::2]}'")

# 6. Reversing a string (step is -1, which iterates backwards)
print(f"Reversed string [::-1]: '{credit_card_number[::-1]}'")
