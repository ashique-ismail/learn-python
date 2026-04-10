"""Lists and Tuples - Examples"""

print("=" * 50)
print("Example 1: Creating and Accessing Lists")
print("=" * 50)

# Create lists
numbers = [1, 2, 3, 4, 5]
names = ["Alice", "Bob", "Charlie"]

# Access elements
print(f"First number: {numbers[0]}")
print(f"Last name: {names[-1]}")
print(f"Middle numbers: {numbers[1:4]}")
print()

print("=" * 50)
print("Example 2: List Methods")
print("=" * 50)

fruits = ["apple", "banana", "cherry"]
print(f"Original: {fruits}")

fruits.append("orange")
print(f"After append: {fruits}")

fruits.insert(1, "mango")
print(f"After insert: {fruits}")

fruits.remove("banana")
print(f"After remove: {fruits}")

fruits.sort()
print(f"After sort: {fruits}")
print()

print("=" * 50)
print("Example 3: Looping Over Lists")
print("=" * 50)

scores = [85, 92, 78, 95, 88]
print("Scores:")
for i, score in enumerate(scores, 1):
    print(f"  Test {i}: {score}")

print(f"\nAverage: {sum(scores) / len(scores):.1f}")
print()

print("=" * 50)
print("Example 4: Tuples (Immutable)")
print("=" * 50)

coordinates = (10, 20)
rgb_color = (255, 128, 0)

print(f"Point: x={coordinates[0]}, y={coordinates[1]}")
print(f"Color RGB: {rgb_color}")
# coordinates[0] = 15  # This would cause an error\!
