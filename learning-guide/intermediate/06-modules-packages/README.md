# 06 - Modules and Packages

Organize code into modules and use Python's import system.

## 🎯 Learning Objectives
1. Create and import modules
2. Use from/import statements
3. Understand __name__ == "__main__"
4. Organize code into packages
5. Use standard library modules

## 📝 Core Concepts

### Creating Modules
```python
# mymodule.py
def greet(name):
    return f"Hello, {name}\!"

PI = 3.14159

# main.py
import mymodule
print(mymodule.greet("Alice"))
print(mymodule.PI)

# Or
from mymodule import greet, PI
print(greet("Bob"))
```

### Standard Library
```python
import math
import random
import datetime
import json

print(math.sqrt(16))
print(random.randint(1, 10))
print(datetime.datetime.now())
```

## 🔗 Practice
- [Problem 1](../../../problems/intermediate/06-modules-packages/problem-1.md)
- [Problem 2](../../../problems/intermediate/06-modules-packages/problem-2.md)
