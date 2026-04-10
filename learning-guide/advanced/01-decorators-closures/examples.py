"""Decorators and Closures Examples"""
from functools import wraps

def simple_decorator(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("Before function")
        result = func(*args, **kwargs)
        print("After function")
        return result
    return wrapper

@simple_decorator
def greet(name):
    print(f"Hello, {name}!")
    
greet("Alice")
