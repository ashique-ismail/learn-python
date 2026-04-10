# 01 - Decorators and Closures

Master Python's powerful decorator pattern and understand closures for meta-programming.

## 🎯 Learning Objectives
1. Understand and create closures
2. Write function decorators
3. Use decorators with arguments
4. Apply functools.wraps
5. Create class decorators

## Core Concepts

### Closures
```python
def outer(x):
    def inner(y):
        return x + y
    return inner

add_5 = outer(5)
print(add_5(10))  # 15
```

### Decorators
```python
def timer_decorator(func):
    def wrapper(*args, **kwargs):
        # timing logic
        result = func(*args, **kwargs)
        return result
    return wrapper

@timer_decorator
def my_function():
    pass
```

### Decorators with Arguments
```python
def repeat(times):
    def decorator(func):
        def wrapper(*args, **kwargs):
            for _ in range(times):
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator

@repeat(3)
def greet():
    print("Hello\!")
```

## 🔗 Practice
- [Problem 1](../../../problems/advanced/01-decorators-closures/problem-1.md)
- [Problem 2](../../../problems/advanced/01-decorators-closures/problem-2.md)
