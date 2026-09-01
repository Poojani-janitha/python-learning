# Lesson 19: Sets in Python
# 
# A Set is a built-in data structure in Python that is:
#   - Unordered: Elements have no fixed order (order can vary).
#   - Unindexed: You cannot access items using index brackets like set[0].
#   - No Duplicates: Duplicate elements are automatically removed.
# Sets are created using curly braces `{}` or the `set()` constructor.

# --- Example 1: Creating a Set & Automatic Duplicate Removal ---
# Note: Duplicate entries ('fork', 'spoon', 'knife') are automatically ignored.
utensils = {"fork", "spoon", "knife", "fork", "spoon", "knife"}
dishes = {"plate", "bowl", "cup", "knife"}  # Includes 'knife' to demonstrate overlapping items

print("--- Initial Sets ---")
print("Utensils set (duplicates removed):", utensils)
print("Dishes set:", dishes)
print("Total utensils (len):", len(utensils))
print()


# --- Example 2: Adding and Removing Elements ---
print("--- Adding & Removing Elements ---")
utensils.add("chopstick")     # add(): Adds a single element to the set
print("After add('chopstick'):", utensils)

utensils.remove("knife")       # remove(): Removes element (raises KeyError if item doesn't exist)
print("After remove('knife'):", utensils)

utensils.discard("fork")       # discard(): Removes element safely (NO error if item doesn't exist)
print("After discard('fork'):", utensils)

popped_item = utensils.pop()   # pop(): Removes and returns an arbitrary element
print(f"After pop() (removed '{popped_item}'):", utensils)
print()


# --- Example 3: Set Operations (Union, Intersection, Difference, Symmetric Difference) ---
print("--- Set Mathematical Operations ---")
set1 = {"fork", "spoon", "knife"}
set2 = {"plate", "bowl", "cup", "knife"}

# Union (union() or |): Combines all unique elements from both sets
dinner_table = set1.union(set2)
print("Union (All unique items):", dinner_table)

# Intersection (intersection() or &): Returns elements common to both sets
common_items = set1.intersection(set2)
print("Intersection (Common items):", common_items)

# Difference (difference() or -): Returns items in set1 that are NOT in set2
unique_utensils = set1.difference(set2)
print("Difference (set1 - set2):", unique_utensils)

# Symmetric Difference (symmetric_difference() or ^): Items in either set, but NOT both
either_not_both = set1.symmetric_difference(set2)
print("Symmetric Difference (in either set, but not both):", either_not_both)
print()


# --- Example 4: Set Comparisons (Subset, Superset, Disjoint) ---
print("--- Set Comparisons ---")
small_set = {"fork", "spoon"}
big_set = {"fork", "spoon", "knife", "plate"}

print("Is small_set a subset of big_set?:", small_set.issubset(big_set))
print("Is big_set a superset of small_set?:", big_set.issuperset(small_set))
print("Are small_set and dishes disjoint (no common items)?:", small_set.isdisjoint(dishes))
print()


# --- Example 5: Empty Set Syntax Trap ---
# Important: `{}` creates an empty dictionary, NOT an empty set! Use `set()` for an empty set.
print("--- Empty Set Syntax ---")
empty_dict = {}
empty_set = set()
print("Type of {}:", type(empty_dict))
print("Type of set():", type(empty_set))
print()


# --- Example 6: Membership Testing & Iteration ---
# Sets offer fast O(1) membership lookup!
print("--- Membership & Iteration ---")
if "spoon" in set1:
    print("'spoon' is in set1!")

print("\nIterating through dinner_table set:")
for item in dinner_table:
    print(f" - {item}")