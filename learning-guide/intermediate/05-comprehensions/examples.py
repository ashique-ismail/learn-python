"""Comprehensions - Examples"""

# List comprehension
numbers = [x ** 2 for x in range(10)]
print(f"Squares: {numbers}")

# With condition
evens = [x for x in range(20) if x % 2 == 0]
print(f"Evens: {evens}")

# Dict comprehension
word_lengths = {word: len(word) for word in ["hello", "world", "python"]}
print(f"Lengths: {word_lengths}")
