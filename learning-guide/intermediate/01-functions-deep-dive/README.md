# 01 - Functions Deep Dive

Master Python functions with parameters, return values, scope, and advanced patterns.

## 🎯 Learning Objectives
1. Write functions with parameters and return values
2. Understand *args and **kwargs
3. Master variable scope (LEGB rule)
4. Use lambda functions
5. Apply functional programming concepts

## Core Concepts

### Function Parameters
```python
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}\!"

print(greet("Alice"))              # Hello, Alice\!
print(greet("Bob", "Hi"))          # Hi, Bob\!
```

### *args and **kwargs
```python
def sum_all(*args):
    return sum(args)

def print_info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

sum_all(1, 2, 3, 4)                # 10
print_info(name="Alice", age=25)   # name: Alice, age: 25
```

### Lambda Functions
```python
square = lambda x: x ** 2
print(square(5))  # 25
```

## 🔗 Practice
- [Problem 1](../../../problems/intermediate/01-functions-deep-dive/problem-1.md)
- [Problem 2](../../../problems/intermediate/01-functions-deep-dive/problem-2.md)
