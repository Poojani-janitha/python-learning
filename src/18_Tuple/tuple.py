# Lesson 18: Tuples in Python
# 
# A Tuple is a built-in data structure in Python that is:
#   - Ordered: Elements maintain their defined order.
#   - Unchangeable (Immutable): Items CANNOT be modified, added, or removed after creation.
#   - Allows Duplicates: Multiple items can have identical values.
# Tuples are created using parentheses `()`.

# --- Example 1: Creating a Tuple & Accessing Elements ---
student = ("Aarav", 21, "Computer Science", "Aarav")

print("--- Initial Tuple & Basic Access ---")
print("Complete Tuple:", student)
print("First element (index 0):", student[0])
print("Second element (index 1):", student[1])
print("Last element (negative index -1):", student[-1])
print("Total number of items (len):", len(student))
print()


# --- Example 2: Tuple Slicing ---
print("--- Tuple Slicing ---")
print("First 2 elements (0:2):", student[0:2])
print("Reversed tuple (::-1):", student[::-1])
print()


# --- Example 3: Built-in Tuple Methods (count, index) ---
# Tuples only have 2 built-in methods because they are immutable.
print("--- Built-in Methods ---")
print("Count of 'Aarav':", student.count("Aarav"))
print("Index of 'Computer Science':", student.index("Computer Science"))
print()


# --- Example 4: Immutability & Modifying a Tuple ---
# Direct assignment like `student[0] = "Alex"` causes a TypeError.
# Workaround: Convert to list, modify the list, then convert back to tuple.
print("--- Modifying a Tuple (Workaround) ---")
temp_list = list(student)
temp_list[1] = 22             # Update age from 21 to 22
temp_list.append("Semester 4") # Add new item
student = tuple(temp_list)

print("Updated Tuple:", student)
print()


# --- Example 5: Tuple Unpacking ---
print("--- Tuple Unpacking ---")
# Unpacking extracts tuple items directly into variables
name, age, course, duplicate, semester = student
print(f"Name: {name}, Age: {age}, Course: {course}")

# Extended unpacking with asterisk (*)
numbers = (1, 2, 3, 4, 5)
first, *middle, last = numbers
print(f"First: {first}, Middle: {middle}, Last: {last}")
print()


# --- Example 6: Single-Element Tuple Traps ---
# A tuple with 1 item MUST include a trailing comma; otherwise Python treats it as a string/int.
print("--- Single-Element Tuples ---")
not_a_tuple = ("apple")    # Type: str
is_a_tuple = ("apple",)    # Type: tuple (note the comma)
print(f"('apple') type: {type(not_a_tuple)}")
print(f"('apple',) type: {type(is_a_tuple)}")
print()


# --- Example 7: Operations & Iteration ---
print("--- Tuple Operations & Iteration ---")
tuple_a = (1, 2, 3)
tuple_b = (4, 5)

# Concatenation (+) and Repetition (*)
combined = tuple_a + tuple_b
repeated = tuple_b * 3
print("Combined Tuples (+):", combined)
print("Repeated Tuple (*3):", repeated)

# Membership check ('in')
if "Aarav" in student:
    print("\n'Aarav' is present in the student tuple.")

# Iterating through a tuple
print("\nIterating through tuple:")
for item in student:
    print(f" - {item}")


