# Lesson 21: Indexing & Slicing in Python
# 
# Indexing allows accessing individual elements of a sequence (strings, lists, tuples) using `[]`.
# Syntax:
#   - [index]: Accesses a single character/element (0-indexed from left, -1 from right).
#   - [start:stop:step]: Slices a portion from `start` up to `stop` (exclusive) with `step`.
# Note: Strings are IMMUTABLE in Python! You cannot assign directly to an index (e.g. str[0] = 'X').

# --- Example 1: Basic Indexing (Positive & Negative) ---
name = "poojani janitha"

print("--- Initial String & Basic Indexing ---")
print("Full Name:", name)
print("First character (index 0):", name[0])
print("Second character (index 1):", name[1])
print("Last character (index -1):", name[-1])
print("Second-to-last character (index -2):", name[-2])
print()


# --- Example 2: Inspecting & Modifying String Casing ---
print("--- Inspecting Character Property ---")
if name[0].islower():
    name = name.capitalize()
    print("Capitalized Name:", name)
print()


# --- Example 3: String Splitting & Index Access ---
print("--- Splitting Name into First & Last Name ---")
name_list = name.split(" ")
first_name = name_list[0]
last_name = name_list[1]

print("First name:", first_name)
print("Last name:", last_name)
print()


# --- Example 4: String Slicing [start:stop] & Re-building ---
# Slicing syntax: [start:stop] (stop index is exclusive)
print("--- String Slicing [start:stop] ---")
print("First 3 characters of first_name ([:3]):", first_name[:3])
print("Characters from index 2 to end ([2:]):", first_name[2:])

# Custom formatting: Upper-case first 2 letters, then combine with remaining slice
formatted_first = first_name[:2].upper() + first_name[2:]
formatted_last = last_name[:2].upper() + last_name[2:]
print("Custom formatted full name:", formatted_first + formatted_last)
print()


# --- Example 5: Negative Indexing & Negative Slicing ---
print("--- Negative Indexing & Slicing ---")
print("Last 3 characters of first_name ([-3:]):", first_name[-3:])
last_character = first_name[-1]
second_last_character = first_name[-2]

print("Last character of first_name:", last_character)
print("Second last character of first_name:", second_last_character)
print()


# --- Example 6: Slicing with Step [start:stop:step] ---
print("--- Slicing with Step & Reversing ---")
sample_text = "PythonProgramming"
print("Original text:", sample_text)
print("Every 2nd character (::2):", sample_text[::2])
print("Reversed text (::-1):", sample_text[::-1])

