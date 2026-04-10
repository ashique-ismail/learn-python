# 03 - Control Flow

Learn to make your programs intelligent by adding conditional logic. Control flow allows your programs to make decisions and execute different code based on conditions.

## 🎯 Learning Objectives

1. Use if, elif, and else statements
2. Understand boolean expressions and comparison operators
3. Use logical operators (and, or, not)
4. Create nested conditional statements
5. Write programs that make decisions

## 📝 Core Concepts

### If Statements
```python
age = 18
if age >= 18:
    print("You are an adult")
```

### If-Else
```python
temperature = 25
if temperature > 30:
    print("It's hot\!")
else:
    print("It's comfortable")
```

### If-Elif-Else
```python
score = 85
if score >= 90:
    print("Grade: A")
elif score >= 80:
    print("Grade: B")
elif score >= 70:
    print("Grade: C")
else:
    print("Grade: F")
```

### Comparison Operators
- `==` (equal), `\!=` (not equal)
- `>` (greater), `<` (less)
- `>=` (greater or equal), `<=` (less or equal)

### Logical Operators
```python
age = 20
has_license = True

if age >= 18 and has_license:
    print("Can drive")
```

## 🔗 Practice Problems

- [Problem 1](../../../problems/beginner/03-control-flow/problem-1.md)
- [Problem 2](../../../problems/beginner/03-control-flow/problem-2.md)
