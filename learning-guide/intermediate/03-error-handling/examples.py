"""Error Handling Examples"""
# Basic exception handling
try:
    result = 10 / 2
    print(f"Result: {result}")
except ZeroDivisionError:
    print("Cannot divide by zero!")
    
# Multiple exceptions
try:
    value = int("123")
    print(f"Value: {value}")
except (ValueError, TypeError) as e:
    print(f"Error: {e}")
