# 06 - Basic Functions

Learn to organize your code into reusable blocks with functions. This is the bridge to writing professional Python code.

## 🎯 Learning Objectives

1. Define functions with def keyword
2. Use parameters and arguments
3. Return values from functions
4. Understand function scope
5. Write docstrings for documentation
6. Call functions and use their return values

## 📚 Prerequisites

- Completed [05-lists-tuples](../05-lists-tuples/)
- Comfortable with variables and basic data types

## 📝 Core Concepts

### Defining Functions

```python
def greet():
    """Simple function with no parameters"""
    print("Hello, World\!")

# Call the function
greet()  # Output: Hello, World\!
```

### Parameters and Arguments

```python
def greet_person(name):
    """Function with one parameter"""
    print(f"Hello, {name}\!")

greet_person("Alice")  # Output: Hello, Alice\!

def add_numbers(a, b):
    """Function with multiple parameters"""
    result = a + b
    print(f"{a} + {b} = {result}")

add_numbers(5, 3)  # Output: 5 + 3 = 8
```

### Return Values

```python
def add(a, b):
    """Return the sum"""
    return a + b

# Use the return value
result = add(10, 20)
print(result)  # 30

# Can use in expressions
total = add(5, 3) + add(2, 4)
print(total)  # 14
```

### Default Parameters

```python
def greet(name, greeting="Hello"):
    """Function with default parameter"""
    return f"{greeting}, {name}\!"

print(greet("Bob"))              # Hello, Bob\!
print(greet("Alice", "Hi"))      # Hi, Alice\!
```

### Function Scope

```python
# Global variable
x = 10

def my_function():
    # Local variable
    y = 5
    print(f"Inside function: x={x}, y={y}")

my_function()  # Can access x, has y
# print(y)     # ERROR: y doesn't exist outside function
```

### Docstrings

```python
def calculate_area(radius):
    """
    Calculate the area of a circle.
    
    Args:
        radius: The radius of the circle
        
    Returns:
        The area of the circle
    """
    return 3.14159 * radius ** 2
```

## 💡 Why Functions?

1. **Reusability** - Write once, use many times
2. **Organization** - Break complex problems into pieces
3. **Testing** - Easier to test small functions
4. **Readability** - Named functions explain what code does

## 🔗 Practice Problems

- [Problem 1](../../../problems/beginner/06-basic-functions/problem-1.md)
- [Problem 2](../../../problems/beginner/06-basic-functions/problem-2.md)

## 🎯 Next Steps

Move to [07-dictionaries](../07-dictionaries/) to learn key-value data structures.
