"""More Data Structures - Examples"""

print("Example 1: Sets")
fruits = {"apple", "banana", "orange", "apple"}
print(f"Set: {fruits}")  # Duplicates removed
fruits.add("mango")
print(f"After add: {fruits}")
print()

print("Example 2: Set Operations")
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
print(f"A: {a}, B: {b}")
print(f"Union: {a | b}")
print(f"Intersection: {a & b}")
print(f"Difference: {a - b}")
print()

print("Example 3: Nested Data")
students = [
    {"name": "Alice", "grade": 90},
    {"name": "Bob", "grade": 85}
]
for student in students:
    print(f"{student['name']}: {student['grade']}")
