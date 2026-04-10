# 05 - List Comprehensions

Write more Pythonic code with comprehensions for creating lists, dicts, and sets.

## 🎯 Learning Objectives
1. Use list comprehensions
2. Create dictionary comprehensions
3. Write set comprehensions
4. Apply conditional comprehensions
5. Understand when to use comprehensions

## 📝 Core Concepts

### List Comprehensions
```python
# Without comprehension
squares = []
for x in range(10):
    squares.append(x ** 2)

# With comprehension (Pythonic\!)
squares = [x ** 2 for x in range(10)]

# With condition
evens = [x for x in range(20) if x % 2 == 0]

# With transformation
words = ["hello", "world"]
upper = [w.upper() for w in words]
```

### Dictionary Comprehensions
```python
# Create dict from lists
keys = ['a', 'b', 'c']
values = [1, 2, 3]
my_dict = {k: v for k, v in zip(keys, values)}

# Square numbers
squares = {x: x**2 for x in range(5)}
# {0: 0, 1: 1, 2: 4, 3: 9, 4: 16}
```

### Set Comprehensions
```python
# Unique squares
squares = {x**2 for x in range(-5, 6)}
```

## 🔗 Practice
- [Problem 1](../../../problems/intermediate/05-comprehensions/problem-1.md)
- [Problem 2](../../../problems/intermediate/05-comprehensions/problem-2.md)
