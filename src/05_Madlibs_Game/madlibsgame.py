# Lesson 5: Madlibs Game
# A word game where you create a story by filling in the blanks 
# with different types of words (nouns, verbs, adjectives, etc.) based on prompts.

# 1. Gather word prompts from the user
adjective1 = input("Enter an adjective (description): ")
noun1 = input("Enter a noun (person, place, or thing): ")
adjective2 = input("Enter another adjective: ")
verb1 = input("Enter a verb ending in 'ing' (action): ")
adjective3 = input("Enter one more adjective: ")

# 2. Print the final story using formatted string interpolation (f-strings)
print("\n--- Here is your Madlibs Story ---")
print(f"Today I went to a {adjective1} zoo.")
print(f"In an exhibit, I saw a {noun1}.")  # Fixed spacing before the noun
print(f"The {noun1} was {adjective2} and {verb1}.")
print(f"I was feeling extremely {adjective3}!")
