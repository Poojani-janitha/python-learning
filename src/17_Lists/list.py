# Lesson 17: Lists in Python
# 
# A List is a built-in data structure in Python that is:
#   - Ordered: Elements maintain their insertion order.
#   - Changeable (Mutable): You can add, remove, or modify items.
#   - Allows Duplicates: Multiple items can have the same value.
# Lists are created using square brackets `[]`.

# --- Example 1: Creating a List & Accessing Elements ---
food = ["pizza", "burger", "pasta", "taco", "sushi"]
print("--- Initial List & Basic Access ---")
print("Full List:", food)
print("First item (index 0):", food[0])
print("Second item (index 1):", food[1])
print("Last item (negative index -1):", food[-1])
print("Total number of items (len):", len(food))
print()


# --- Example 2: List Slicing ---
# Slicing extracts a sub-list using [start:stop:step]
print("--- List Slicing ---")
print("First 2 items (0:2):", food[0:2])
print("Items from index 2 to end (2:):", food[2:])
print("Reversed list (::-1):", food[::-1])
print()


# --- Example 3: Modifying Elements ---
print("--- Modifying Elements ---")
food[0] = "burrito"  # Replacing "pizza" at index 0
print("After modifying index 0:", food)
print()


# --- Example 4: Adding Elements (append, insert, extend) ---
print("--- Adding Elements ---")
food.append("ice cream")      # append(): Adds item to the end of the list
food.insert(1, "ramen")       # insert(): Inserts item at a specific index
print("After append and insert:", food)

drinks = ["soda", "coffee"]
food.extend(drinks)           # extend(): Appends elements from another iterable
print("After extend with drinks list:", food)
print()


# --- Example 5: Removing Elements (remove, pop, clear) ---
print("--- Removing Elements ---")
food.remove("burger")         # remove(): Removes the first occurrence of a specific value
print("After remove('burger'):", food)

popped_item = food.pop()       # pop(): Removes and returns the last item
print(f"After pop() (removed '{popped_item}'):", food)

popped_at_index = food.pop(0)  # pop(index): Removes and returns item at given index
print(f"After pop(0) (removed '{popped_at_index}'):", food)
print()


# --- Example 6: Searching & Utility Methods (index, count, sort, reverse) ---
print("--- Utility Methods ---")
print("Index of 'pasta':", food.index("pasta"))
print("Count of 'pasta':", food.count("pasta"))

food.sort()                    # sort(): Sorts the list in ascending/alphabetical order in-place
print("Alphabetically sorted:", food)

food.reverse()                 # reverse(): Reverses the order of elements in-place
print("Reversed list:", food)
print()


# --- Example 7: Checking Membership ('in' operator) ---
print("--- Checking Membership ---")
if "pasta" in food:
    print("Yes, 'pasta' is in the list!")
if "pizza" not in food:
    print("'pizza' is not in the list.")
print()


# --- Example 8: Iterating through a List ---
print("--- Iterating through List ---")
print("1. Direct item iteration:")
for item in food:
    print(f"  - {item}")

print("\n2. Iteration with index (enumerate):")
for index, item in enumerate(food):
    print(f"  Index {index}: {item}")