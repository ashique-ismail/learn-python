# 04 - Loops

Master the art of repetition in Python. Loops allow you to execute code multiple times, making your programs powerful and efficient.

## 🎯 Learning Objectives

1. Use for loops to iterate over sequences
2. Use while loops for conditional repetition
3. Understand loop control with break and continue
4. Work with range() for numeric loops
5. Use nested loops for complex iterations
6. Apply loops to solve real problems

## 📚 Prerequisites

- Completed [03-control-flow](../03-control-flow/)
- Understand if statements and boolean expressions

## 📝 Core Concepts

### For Loops

Iterate over sequences (strings, ranges, etc.):

```python
# Loop over a range
for i in range(5):
    print(i)  # Output: 0, 1, 2, 3, 4

# Loop over a string
for letter in "Python":
    print(letter)  # Output: P, y, t, h, o, n
```

### While Loops

Repeat while a condition is true:

```python
count = 0
while count < 5:
    print(count)
    count += 1  # Don't forget to update\!
```

### Loop Control

**break** - Exit the loop early:
```python
for i in range(10):
    if i == 5:
        break
    print(i)  # Output: 0, 1, 2, 3, 4
```

**continue** - Skip to next iteration:
```python
for i in range(5):
    if i == 2:
        continue
    print(i)  # Output: 0, 1, 3, 4 (skips 2)
```

### Range Function

Generate number sequences:
```python
range(5)        # 0, 1, 2, 3, 4
range(2, 7)     # 2, 3, 4, 5, 6
range(0, 10, 2) # 0, 2, 4, 6, 8 (step by 2)
```

### Nested Loops

Loop inside a loop:
```python
for i in range(3):
    for j in range(2):
        print(f"i={i}, j={j}")
```

## 💡 Common Mistakes

- **Infinite loops**: Forgetting to update while loop condition
- **Off-by-one errors**: range(5) gives 0-4, not 1-5
- **Modifying loop variable**: Don't change the for loop variable inside the loop

## 🔗 Practice Problems

- [Problem 1: Sum of Numbers](../../../problems/beginner/04-loops/problem-1.md)
- [Problem 2: Pattern Printing](../../../problems/beginner/04-loops/problem-2.md)

## 🎯 Next Steps

Move on to [05-lists-tuples](../05-lists-tuples/) to learn about storing multiple values.
