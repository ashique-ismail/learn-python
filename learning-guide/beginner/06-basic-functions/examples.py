"""Basic Functions - Examples"""

print("=" * 50)
print("Example 1: Simple Functions")
print("=" * 50)

def say_hello():
    """Function with no parameters"""
    print("Hello, World\!")

say_hello()
print()

print("=" * 50)
print("Example 2: Parameters and Return")
print("=" * 50)

def add(a, b):
    """Add two numbers and return result"""
    return a + b

def multiply(a, b):
    """Multiply two numbers"""
    return a * b

result1 = add(5, 3)
result2 = multiply(4, 7)
print(f"5 + 3 = {result1}")
print(f"4 × 7 = {result2}")
print()

print("=" * 50)
print("Example 3: Default Parameters")
print("=" * 50)

def greet(name, greeting="Hello"):
    """Greet someone with custom or default greeting"""
    return f"{greeting}, {name}\!"

print(greet("Alice"))           # Uses default
print(greet("Bob", "Hi"))       # Custom greeting
print()

print("=" * 50)
print("Example 4: Practical Function")
print("=" * 50)

def calculate_average(numbers):
    """Calculate average of a list of numbers"""
    if len(numbers) == 0:
        return 0
    return sum(numbers) / len(numbers)

scores = [85, 92, 78, 90, 88]
avg = calculate_average(scores)
print(f"Scores: {scores}")
print(f"Average: {avg:.1f}")
print()

print("=" * 50)
print("Example 5: Multiple Return Values")
print("=" * 50)

def get_min_max(numbers):
    """Return both min and max"""
    return min(numbers), max(numbers)

values = [12, 45, 23, 67, 34]
minimum, maximum = get_min_max(values)
print(f"Values: {values}")
print(f"Min: {minimum}, Max: {maximum}")
