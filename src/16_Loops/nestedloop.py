# Lesson 19: Nested Loops & Loop Control Statements (break, continue, pass)
# 
# Nested Loops: A loop inside another loop. The inner loop finishes all its iterations 
#               for each single iteration of the outer loop.
# Loop Controls: 
#   - break: Terminates the loop entirely.
#   - continue: Skips the rest of the current iteration and jumps to the next iteration.
#   - pass: A null statement that acts as a placeholder when code is syntactically required.

# --- Example 1: Nested Loops (Printing a Grid Pattern) ---
# Outer loop controls the rows, inner loop controls the columns.
print("--- Grid Pattern using Nested Loops ---")
rows = int(input("Enter no. of rows: "))
cols = int(input("Enter no. of cols: "))

for r in range(rows):
    for c in range(cols):
        print("*", end="")
    print()  # Moves to the next line after completing a row
print()


# --- Example 2: Input Validation with Loop & 'break' ---
# 'break' exits the loop immediately when valid input is provided.
print("--- Using 'break' to Exit Loop ---")
while True:
    name = input("Enter your name: ")
    if name != "":
        break
print(f"Hello, {name}!\n")


# --- Example 3: Filtering Output with 'continue' ---
# 'continue' skips printing hyphens from the phone number.
print("--- Using 'continue' to Skip Characters ---")
phoneno = "0137-123456"
for char in phoneno:
    if char == "-":
        continue  # Skip processing the hyphen
    print(char, end="")
print("\n")


# --- Example 4: Using 'pass' as a Placeholder ---
# 'pass' does nothing; it serves as a placeholder for future logic.
print("--- Using 'pass' in a Loop ---")
for i in range(1, 21):
    if i == 13:
        pass  # Placeholder for number 13 (does nothing)
    else:
        print(i, end=" ")
print("\n")