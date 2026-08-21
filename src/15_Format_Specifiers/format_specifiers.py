# Lesson 15: Format Specifiers
# Format specifiers inside f-strings are used to format values (decimals, alignment, signs, commas, etc.).
# Syntax: {value:flags}

price1 = 3.14159
price2 = -987.65
price3 = 12.34
big_number = 1000000.789

print(f"price1: {price1}")
print(f"price2: {price2}")
print(f"price3: {price3}")
print(f"big_number: {big_number}\n")

# 1. Decimal Precision (:.Nf) - rounds value to N decimal places
print(f"Price1 (2 decimal places) :.2f  -> ${price1:.2f}")
print(f"Price2 (2 decimal places) :.2f  -> ${price2:.2f}")
print(f"Price3 (1 decimal place)  :.1f  -> ${price3:.1f}")

# 2. Width Allocation (:N) - allocates N spaces, right-aligning by default
print(f"Price1 (width 10 spaces)  :10   -> '{price1:10}'")

# 3. Left-alignment (:<N)
print(f"Price1 (left-aligned 10)  :<10  -> '{price1:<10}'")

# 4. Center-alignment (:^N)
print(f"Price1 (center-aligned 10):^10  -> '{price1:^10}'")

# 5. Zero Padding (:0N) - fills allocated width with leading zeros
print(f"Price1 (zero-padded 10)   :010  -> '{price1:010}'")

# 6. Show Sign flag (:+) - forces showing positive (+) and negative (-) signs
print(f"Price1 (force sign)       :+    -> {price1:+}")
print(f"Price2 (force sign)       :+    -> {price2:+}")

# 7. Thousands Separator (:,) - adds commas in large numbers
print(f"Big Number (with commas)  :,    -> {big_number:,}")

# 8. Combining Flags - showing sign, adding commas, and rounding to 2 decimals
print(f"Combined (sign, comma, .2f):+,.2f -> {big_number:+,.2f}")
