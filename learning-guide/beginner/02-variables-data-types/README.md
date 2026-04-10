# 02 - Variables and Data Types

Learn to store and work with different types of data in Python. Variables are containers that hold information, and understanding data types is fundamental to programming.

## 🎯 Learning Objectives

1. Create and use variables to store data
2. Understand Python's basic data types (int, float, str, bool)
3. Perform type conversion between different types
4. Use the `type()` function to check data types
5. Follow Python naming conventions for variables
6. Perform basic operations with different data types

## 📚 Prerequisites

- Completed [01-hello-python](../01-hello-python/)
- Comfortable with `print()` and running Python scripts

## 📝 Core Concepts

### Variables

Variables store data that can be used and modified throughout your program.

```python
# Variable assignment
name = "Alice"
age = 25
height = 5.6
is_student = True

# Using variables
print(name)  # Output: Alice
print(age)   # Output: 25
```

### Data Types

**Integer (int):** Whole numbers
```python
count = 42
temperature = -5
```

**Float:** Decimal numbers
```python
price = 19.99
pi = 3.14159
```

**String (str):** Text
```python
greeting = "Hello"
message = 'Python is fun\!'
```

**Boolean (bool):** True or False
```python
is_active = True
has_permission = False
```

### Type Checking and Conversion

```python
# Check type
print(type(42))  # <class 'int'>

# Convert types
number_str = "123"
number_int = int(number_str)  # Convert to integer

age = 25
age_str = str(age)  # Convert to string
```

## 🔗 Practice Problems

- [Problem 1](../../../problems/beginner/02-variables-data-types/problem-1.md)
- [Problem 2](../../../problems/beginner/02-variables-data-types/problem-2.md)

## 🎯 Next Steps

Move on to [03-control-flow](../03-control-flow/) to learn decision-making in Python.
