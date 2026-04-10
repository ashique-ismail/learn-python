# 05 - Lists and Tuples

Learn to work with sequences - Python's most fundamental data structures for storing collections of items.

## 🎯 Learning Objectives

1. Create and manipulate lists
2. Access elements using indexing and slicing
3. Use list methods (append, insert, remove, sort)
4. Understand tuples and their immutability
5. Iterate over lists with loops
6. Work with nested lists

## 📚 Prerequisites

- Completed [04-loops](../04-loops/)
- Comfortable with for loops

## 📝 Core Concepts

### Creating Lists

```python
# Empty list
my_list = []

# List with values
numbers = [1, 2, 3, 4, 5]
names = ["Alice", "Bob", "Charlie"]
mixed = [1, "hello", 3.14, True]
```

### Indexing

```python
numbers = [10, 20, 30, 40, 50]

# Access by index (0-based)
print(numbers[0])   # 10 (first element)
print(numbers[2])   # 30 (third element)
print(numbers[-1])  # 50 (last element)
print(numbers[-2])  # 40 (second from end)
```

### Slicing

```python
numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

print(numbers[2:5])    # [2, 3, 4]
print(numbers[:3])     # [0, 1, 2] (first 3)
print(numbers[7:])     # [7, 8, 9] (from index 7)
print(numbers[::2])    # [0, 2, 4, 6, 8] (every 2nd)
```

### List Methods

```python
fruits = ["apple", "banana"]

# Add elements
fruits.append("orange")        # Add to end
fruits.insert(1, "mango")      # Insert at index
fruits.extend(["grape", "kiwi"]) # Add multiple

# Remove elements
fruits.remove("banana")        # Remove by value
popped = fruits.pop()          # Remove last (returns it)
del fruits[0]                  # Delete by index

# Other operations
fruits.sort()                  # Sort in place
fruits.reverse()               # Reverse in place
count = fruits.count("apple")  # Count occurrences
index = fruits.index("orange") # Find index
```

### Tuples (Immutable Lists)

```python
# Create tuple
coordinates = (10, 20)
single = (42,)  # Note the comma\!

# Access like lists
print(coordinates[0])  # 10

# Cannot modify\!
# coordinates[0] = 15  # ERROR\!
```

### Looping Over Lists

```python
numbers = [1, 2, 3, 4, 5]

# Simple loop
for num in numbers:
    print(num)

# With index
for i in range(len(numbers)):
    print(f"Index {i}: {numbers[i]}")

# With enumerate (better\!)
for index, value in enumerate(numbers):
    print(f"Index {index}: {value}")
```

## 💡 When to Use

- **Lists**: Mutable collections, can add/remove/modify
- **Tuples**: Immutable collections, fixed data (coordinates, RGB colors)

## 🔗 Practice Problems

- [Problem 1](../../../problems/beginner/05-lists-tuples/problem-1.md)
- [Problem 2](../../../problems/beginner/05-lists-tuples/problem-2.md)

## 🎯 Next Steps

Move to [06-basic-functions](../06-basic-functions/) to learn code organization.
