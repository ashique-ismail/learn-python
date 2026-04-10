# Problem 2: Pattern Printer - Hints

## 💡 Hint 1: Alignment with Spaces

To create patterns, use spaces to position characters:
```python
print("    *")     # 4 spaces, then star
print("   ***")    # 3 spaces, then 3 stars
print("  *****")   # 2 spaces, then 5 stars
```

## 💡 Hint 2: Structure

Each pattern section:
1. Print pattern label
2. Print pattern lines (with spaces for alignment)
3. Print blank line
4. Move to next pattern

## 💡 Hint 3: Example Structure

```python
print("Pattern 1: Pyramid")
print("    *")      # Start with most spaces
print("   ***")     # Decrease spaces, increase stars
# ... continue pattern
print()             # Blank line

print("Pattern 2: Box")
# ... box pattern
```

## 💡 Hint 4: Complete Framework

Count your spaces carefully to align patterns properly. Use a consistent number of spaces for each level of indentation.
