# 03 - Error Handling

Write robust code that handles errors gracefully using try/except blocks.

## 🎯 Learning Objectives
1. Handle exceptions with try/except
2. Use finally for cleanup
3. Raise exceptions
4. Create custom exceptions

## Core Concepts

### Try-Except
```python
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero\!")
```

### Multiple Exceptions
```python
try:
    value = int("abc")
except (ValueError, TypeError) as e:
    print(f"Error: {e}")
```

### Finally Block
```python
try:
    file = open('data.txt')
    # process file
finally:
    file.close()  # Always executes
```

## 🔗 Practice
- [Problem 1](../../../problems/intermediate/03-error-handling/problem-1.md)
- [Problem 2](../../../problems/intermediate/03-error-handling/problem-2.md)
