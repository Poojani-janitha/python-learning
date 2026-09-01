# Lesson 20: Dictionaries in Python
# 
# A Dictionary is a built-in data structure in Python that stores data in Key: Value pairs.
# Characteristics:
#   - Changeable (Mutable): You can add, update, or remove key-value pairs.
#   - Ordered: Maintains insertion order (Python 3.7+).
#   - Unique Keys: Keys must be unique and immutable (strings, numbers, tuples).
# Dictionaries are created using curly braces `{}` with `key: value` pairs.

# --- Example 1: Creating a Dictionary & Accessing Values ---
capitals = {
    "Delhi": "New Delhi",
    "UP": "Lucknow",
    "Maharashtra": "Mumbai"
}

print("--- Initial Dictionary & Basic Access ---")
print("Capitals Dictionary:", capitals)
print("Total key-value pairs (len):", len(capitals))

# Direct key access (raises KeyError if key is not found)
print("\nDirect Access (capitals['Delhi']):", capitals["Delhi"])

# Safe access using get() method (prevents KeyError and returns a default fallback)
print("Safe Access (get existing):", capitals.get("UP"))
print("Safe Access (get missing key):", capitals.get("Bihar", "No state found"))
print()


# --- Example 2: Inspecting Keys, Values, and Items ---
print("--- Dictionary Views ---")
print("All Keys (.keys()):", capitals.keys())
print("All Values (.values()):", capitals.values())
print("All Key-Value Pairs (.items()):", capitals.items())
print()


# --- Example 3: Adding & Updating Key-Value Pairs ---
print("--- Adding & Updating Items ---")
# Method 1: Direct Assignment
capitals["Punjab"] = "Chandigarh"
print("After direct assignment (Punjab):", capitals)

# Method 2: update() Method (Adds new key-value pairs or updates existing ones)
capitals.update({"Haryana": "Gurugram"})
capitals.update({"Himachal Pradesh": "Shimla"})
print("After update():", capitals)
print()


# --- Example 4: Removing Key-Value Pairs (pop, popitem, del, clear) ---
print("--- Removing Items ---")
# pop(key): Removes specified key and returns its value
popped_val = capitals.pop("Haryana")
print(f"After pop('Haryana') (removed '{popped_val}'):", capitals)

# popitem(): Removes and returns the last inserted (key, value) pair
last_item = capitals.popitem()
print(f"After popitem() (removed last item {last_item}):", capitals)

# del keyword: Deletes a specific key-value pair
del capitals["Punjab"]
print("After del capitals['Punjab']:", capitals)
print()


# --- Example 5: Checking Membership ('in' operator) ---
# Checking if a KEY exists in the dictionary
print("--- Membership Checks ---")
if "Delhi" in capitals:
    print("'Delhi' is present in the capitals dictionary.")
if "Bihar" not in capitals:
    print("'Bihar' is not present in the capitals dictionary.")
print()


# --- Example 6: Iterating through a Dictionary ---
print("--- Iterating through Dictionary ---")
print("1. Loop through Keys:")
for state in capitals:
    print(f"  - State: {state}")

print("\n2. Loop through Values:")
for city in capitals.values():
    print(f"  - Capital City: {city}")

print("\n3. Loop through Key-Value Pairs (.items()):")
for state, capital in capitals.items():
    print(f"  {state} -> {capital}")
print()


# --- Example 7: Copying and Clearing a Dictionary ---
print("--- Copying & Clearing ---")
capitals_copy = capitals.copy()  # Create a shallow copy
print("Copied Dictionary:", capitals_copy)

capitals.clear()  # Empty all items from dictionary
print("Original Dictionary after clear():", capitals)