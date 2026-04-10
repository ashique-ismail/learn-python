# 07 - Dictionaries

Master Python's key-value data structure for organizing and accessing data efficiently.

## 🎯 Learning Objectives
1. Create and use dictionaries
2. Access, add, and modify values
3. Use dictionary methods
4. Iterate over dictionaries
5. Understand when to use dictionaries vs lists

## 📝 Core Concepts

### Creating Dictionaries
```python
# Empty dictionary
my_dict = {}

# With values
person = {
    "name": "Alice",
    "age": 25,
    "city": "New York"
}

# Using dict()
scores = dict(math=95, english=88, science=92)
```

### Accessing Values
```python
person = {"name": "Bob", "age": 30}

# Access by key
print(person["name"])  # Bob

# Safe access with get()
print(person.get("age"))     # 30
print(person.get("phone"))   # None (no error\!)
print(person.get("phone", "Not found"))  # Default value
```

### Modifying Dictionaries
```python
person = {"name": "Charlie"}

# Add new key-value
person["age"] = 35

# Modify existing
person["name"] = "Charles"

# Remove
del person["age"]
removed = person.pop("name")  # Remove and return
```

### Dictionary Methods
```python
person = {"name": "Diana", "age": 28, "city": "Boston"}

# Get all keys, values, items
keys = person.keys()      # dict_keys(['name', 'age', 'city'])
values = person.values()  # dict_values(['Diana', 28, 'Boston'])
items = person.items()    # dict_items([('name', 'Diana'), ...])

# Check if key exists
if "age" in person:
    print(f"Age: {person['age']}")
```

### Looping Over Dictionaries
```python
person = {"name": "Eve", "age": 32, "city": "Seattle"}

# Loop over keys
for key in person:
    print(key)

# Loop over values
for value in person.values():
    print(value)

# Loop over key-value pairs (best\!)
for key, value in person.items():
    print(f"{key}: {value}")
```

## 🔗 Practice Problems
- [Problem 1](../../../problems/beginner/07-dictionaries/problem-1.md)
- [Problem 2](../../../problems/beginner/07-dictionaries/problem-2.md)

## 🎯 Next Steps
Continue to [08-strings-advanced](../08-strings-advanced/)
