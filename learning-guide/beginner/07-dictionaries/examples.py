"""Dictionaries - Examples"""

print("Example 1: Creating and Accessing")
student = {
    "name": "Alex",
    "grade": 10,
    "gpa": 3.8
}
print(f"Student: {student['name']}, GPA: {student['gpa']}")
print()

print("Example 2: Adding and Modifying")
inventory = {"apples": 10, "bananas": 5}
print(f"Initial: {inventory}")
inventory["oranges"] = 7
inventory["apples"] = 15
print(f"Updated: {inventory}")
print()

print("Example 3: Looping")
prices = {"apple": 0.50, "banana": 0.30, "orange": 0.60}
for item, price in prices.items():
    print(f"{item}: ${price}")
