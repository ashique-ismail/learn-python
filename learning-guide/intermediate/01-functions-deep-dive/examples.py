"""Functions Deep Dive - Examples"""
def greet(name, greeting="Hello"):
    """Function with default parameter"""
    return f"{greeting}, {name}!"

def sum_all(*args):
    """Variable number of arguments"""
    return sum(args)

# Lambda function
square = lambda x: x ** 2

print(greet("Alice"))
print(sum_all(1, 2, 3, 4, 5))
print(square(5))
