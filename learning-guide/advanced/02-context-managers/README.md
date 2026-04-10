# 02 - Context Managers

Master resource management with context managers and the `with` statement.

## 🎯 Learning Objectives
1. Understand the context manager protocol
2. Implement __enter__ and __exit__
3. Use contextlib module
4. Handle exceptions in context managers
5. Create reusable context managers

## Core Concepts

### Basic Context Manager
```python
class FileManager:
    def __init__(self, filename, mode):
        self.filename = filename
        self.mode = mode
        
    def __enter__(self):
        self.file = open(self.filename, self.mode)
        return self.file
        
    def __exit__(self, exc_type, exc_val, exc_tb):
        self.file.close()
        return False

with FileManager('data.txt', 'w') as f:
    f.write("Hello\!")
```

### contextlib
```python
from contextlib import contextmanager

@contextmanager
def temp_change(obj, attr, value):
    old_value = getattr(obj, attr)
    setattr(obj, attr, value)
    yield
    setattr(obj, attr, old_value)
```

## 🔗 Practice
- [Problem 1](../../../problems/advanced/02-context-managers/problem-1.md)
- [Problem 2](../../../problems/advanced/02-context-managers/problem-2.md)
