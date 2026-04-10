# 08 - Strings Advanced

Deep dive into string manipulation, formatting, and methods.

## 🎯 Learning Objectives
1. Use string methods for manipulation
2. Format strings with f-strings
3. Split and join strings
4. Understand string slicing
5. Work with string methods (upper, lower, strip, replace)

## 📝 Core Concepts

### String Methods
```python
text = "  Hello World  "

# Case conversion
print(text.lower())      # "  hello world  "
print(text.upper())      # "  HELLO WORLD  "
print(text.title())      # "  Hello World  "

# Whitespace
print(text.strip())      # "Hello World"
print(text.lstrip())     # "Hello World  "
print(text.rstrip())     # "  Hello World"

# Searching
print(text.find("World"))      # 8 (index)
print(text.startswith("  H"))  # True
print(text.endswith("ld  "))   # True

# Replacing
print(text.replace("World", "Python"))  # "  Hello Python  "
```

### String Formatting
```python
name = "Alice"
age = 25

# f-strings (modern, best\!)
print(f"Name: {name}, Age: {age}")
print(f"Next year: {age + 1}")

# format() method
print("Name: {}, Age: {}".format(name, age))

# % formatting (old style)
print("Name: %s, Age: %d" % (name, age))
```

### Split and Join
```python
# Split string into list
sentence = "Python is awesome"
words = sentence.split()  # ["Python", "is", "awesome"]

csv = "apple,banana,cherry"
fruits = csv.split(",")   # ["apple", "banana", "cherry"]

# Join list into string
words = ["Hello", "World"]
sentence = " ".join(words)  # "Hello World"
```

## 🔗 Practice
- [Problem 1](../../../problems/beginner/08-strings-advanced/problem-1.md)
- [Problem 2](../../../problems/beginner/08-strings-advanced/problem-2.md)

## 🎯 Next Steps
Move to [09-more-data-structures](../09-more-data-structures/)
