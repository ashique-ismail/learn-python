"""
Loops - Code Examples

Demonstrates for loops, while loops, and loop control.
"""

# ==============================================================================
# Example 1: For Loops with range()
# ==============================================================================

print("=" * 50)
print("Example 1: For Loops with range()")
print("=" * 50)

# Basic for loop
print("Count from 0 to 4:")
for i in range(5):
    print(i, end=" ")
print("\n")

# Loop with start and stop
print("Count from 2 to 6:")
for i in range(2, 7):
    print(i, end=" ")
print("\n")

# Loop with step
print("Even numbers from 0 to 10:")
for i in range(0, 11, 2):
    print(i, end=" ")
print("\n")


# ==============================================================================
# Example 2: For Loops with Strings
# ==============================================================================

print("\n" + "=" * 50)
print("Example 2: Iterating Over Strings")
print("=" * 50)

word = "Python"
print(f"Letters in '{word}':")
for letter in word:
    print(letter, end=" ")
print("\n")


# ==============================================================================
# Example 3: While Loops
# ==============================================================================

print("\n" + "=" * 50)
print("Example 3: While Loops")
print("=" * 50)

count = 0
print("Counting with while loop:")
while count < 5:
    print(f"Count is: {count}")
    count += 1  # IMPORTANT: Update the condition\!


# ==============================================================================
# Example 4: Break and Continue
# ==============================================================================

print("\n" + "=" * 50)
print("Example 4: Break and Continue")
print("=" * 50)

# Using break
print("Break example (stop at 5):")
for i in range(10):
    if i == 5:
        break
    print(i, end=" ")
print("\n")

# Using continue
print("Continue example (skip 3 and 5):")
for i in range(8):
    if i == 3 or i == 5:
        continue
    print(i, end=" ")
print("\n")


# ==============================================================================
# Example 5: Nested Loops
# ==============================================================================

print("\n" + "=" * 50)
print("Example 5: Nested Loops")
print("=" * 50)

print("Multiplication table (3x3):")
for i in range(1, 4):
    for j in range(1, 4):
        product = i * j
        print(f"{i}×{j}={product:2}", end="  ")
    print()  # New line after each row


# ==============================================================================
# Example 6: Practical Application
# ==============================================================================

print("\n" + "=" * 50)
print("Example 6: Sum of Numbers")
print("=" * 50)

# Calculate sum of numbers 1 to 10
total = 0
for num in range(1, 11):
    total += num
print(f"Sum of 1 to 10: {total}")

# Find even numbers
print("\nEven numbers from 1 to 20:")
for num in range(1, 21):
    if num % 2 == 0:
        print(num, end=" ")
print()
