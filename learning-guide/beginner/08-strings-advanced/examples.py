"""Strings Advanced - Examples"""

print("Example 1: String Methods")
text = "  Python Programming  "
print(f"Original: '{text}'")
print(f"Lower: '{text.lower()}'")
print(f"Stripped: '{text.strip()}'")
print()

print("Example 2: F-Strings")
name, age, city = "Alice", 25, "NYC"
print(f"{name} is {age} years old and lives in {city}")
print(f"Next year: {age + 1}")
print()

print("Example 3: Split and Join")
sentence = "Python is awesome"
words = sentence.split()
print(f"Words: {words}")
print(f"Joined with '-': {'-'.join(words)}")
