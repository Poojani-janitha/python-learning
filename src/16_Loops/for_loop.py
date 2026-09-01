# Lesson 18: For Loops
# A for loop is used to iterate over a sequence (such as a list, string, or range of numbers).
# Unlike a while loop, which runs as long as a condition is True, a for loop runs a pre-determined number of times.

# --- Example 1: Basic range (0 to 9) ---
print("--- Counting from 0 to 9 ---")
for x in range(10):
    print(x, end=" ")
print("\n")



# --- Example 2: Range with custom Start and Stop (1 to 10) ---
# Note: The stop value is exclusive.
print("--- Counting from 1 to 10 ---")
for x in range(1, 11):
    print(x, end=" ")
print("\n")

# --- Example 3: Range with Step (Count by twos) ---
print("--- Counting by twos from 1 to 10 ---")
for x in range(1, 11, 2):
    print(x, end=" ")
print("\n")

# --- Example 4: Counting in Reverse ---
print("--- Counting backwards from 10 to 1 ---")
for x in range(10, 0, -1):
    print(x, end=" ")
print("\n")

# --- Example 5: Iterating over a string ---
print("--- Iterating over a string ---")
name = "pooja"
for char in name:
    print(char.upper(), end="-")
print("\n")

# --- Example 6: Loop Control Statements (break and continue) ---
print("--- Demonstration of break & continue ---")
# 'continue' skips the current iteration and moves to the next one
# 'break' terminates the loop prematurely
for x in range(1, 11):
    if x == 5:
        print("(Skipping 5 with 'continue')", end=" ")
        continue
    if x == 8:
        print("(Terminating loop at 8 with 'break')")
        break
    print(x, end=" ")
