# Lesson 17 (Part 2): 2D Lists (Multidimensional Lists)
# 
# A 2D list is a list containing other lists (a list of lists).
# It is commonly used to represent grids, tables, matrices, or categorized data.
# Elements are accessed using two sets of square brackets: [row_index][column_index].

# --- Example 1: Creating a 2D List ---
drinks = ["coke", "sprite", "water"]
dinner = ["burger", "pasta", "pizza"]
desserts = ["ice cream", "cake", "cookies"]

# Combine individual 1D lists into a single 2D list (list of lists)
food = [drinks, dinner, desserts]

print("--- Initial 2D List ---")
print("Complete 2D list:", food)
print("Number of rows (len):", len(food))
print()


# --- Example 2: Accessing Rows and Specific Elements ---
# Syntax: list_name[row][column]
print("--- Accessing Rows and Elements ---")
print("First row (drinks):", food[0])
print("Second row (dinner):", food[1])
print("Third row (desserts):", food[2])

print("\nAccessing specific elements [row][col]:")
print("Row 0, Col 1 (drinks -> sprite):", food[0][1])
print("Row 1, Col 2 (dinner -> pizza):", food[1][2])
print("Row 2, Col 0 (desserts -> ice cream):", food[2][0])
print("Last row, last column:", food[-1][-1])
print()


# --- Example 3: Modifying Elements in a 2D List ---
print("--- Modifying Elements ---")
food[0][0] = "pepsi"  # Change "coke" to "pepsi" in row 0
print("After updating row 0, col 0 (coke -> pepsi):", food[0])

food[2] = ["donut", "pie", "brownie"]  # Replace entire desserts row
print("After replacing entire 3rd row:", food[2])
print()


# --- Example 4: Adding and Removing Elements ---
print("--- Adding & Removing Items ---")
food[0].append("lemonade")     # Add an item to a specific row (drinks)
print("After appending 'lemonade' to drinks:", food[0])

side_dishes = ["fries", "garlic bread", "soup"]
food.append(side_dishes)       # Add a new row to the 2D list
print("After adding a new row (side_dishes):", food)

popped_item = food[1].pop()    # Remove item from dinner row
print(f"Popped '{popped_item}' from dinner row:", food[1])
print()


# --- Example 5: Iterating through a 2D List ---
print("--- Iterating through a 2D List ---")
print("1. Direct Nested Loop (Item by Item):")
for category in food:
    for item in category:
        print(item, end="  ")
    print()  # New line for each category/row

print("\n2. Matrix View using Row & Column Indices:")
for row in range(len(food)):
    print(f"Row {row}: ", end="")
    for col in range(len(food[row])):
        print(f"[{food[row][col]}]", end=" ")
    print()
print()


# --- Example 6: Representing a Number Grid / Matrix ---
print("--- Number Grid / Matrix Example ---")
num_grid = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print("Center element (Row 1, Col 1):", num_grid[1][1])
print("Printing Matrix:")
for row in num_grid:
    for num in row:
        print(num, end=" ")
    print()