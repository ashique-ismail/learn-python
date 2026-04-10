# 09 - More Data Structures

Learn about sets and advanced list/dict operations.

## 🎯 Learning Objectives
1. Use sets for unique collections
2. Perform set operations (union, intersection, difference)
3. Understand nested data structures
4. Choose the right data structure

## 📝 Core Concepts

### Sets (Unique Collections)
```python
# Create set
fruits = {"apple", "banana", "orange"}
numbers = {1, 2, 3, 2, 1}  # Duplicates removed -> {1, 2, 3}

# Add and remove
fruits.add("mango")
fruits.remove("banana")  # Error if not found
fruits.discard("grape")  # No error if not found

# Set operations
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print(a | b)  # Union: {1, 2, 3, 4, 5, 6}
print(a & b)  # Intersection: {3, 4}
print(a - b)  # Difference: {1, 2}
```

### Nested Data Structures
```python
# List of dictionaries
students = [
    {"name": "Alice", "grade": 90},
    {"name": "Bob", "grade": 85}
]

# Dictionary of lists
grades = {
    "Alice": [90, 85, 92],
    "Bob": [88, 78, 95]
}
```

### Choosing Data Structures
- **List**: Ordered, allows duplicates
- **Tuple**: Immutable list
- **Set**: Unique values, fast lookup
- **Dict**: Key-value pairs

## 🔗 Practice
- [Problem 1](../../../problems/beginner/09-more-data-structures/problem-1.md)
- [Problem 2](../../../problems/beginner/09-more-data-structures/problem-2.md)

## 🎯 Next Steps
You've completed the beginner level\! Move to [Intermediate Level](../../intermediate/)
