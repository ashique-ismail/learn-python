"""Generators and Iterators Examples"""

# Generator function
def fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b

# Use generator
for num in fibonacci(10):
    print(num, end=" ")
print()

# Generator expression
squares = (x**2 for x in range(5))
print(list(squares))
