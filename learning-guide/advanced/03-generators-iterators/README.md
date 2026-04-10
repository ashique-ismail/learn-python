# 03 - Generators and Iterators

Master lazy evaluation and memory-efficient data processing with generators.

## 🎯 Learning Objectives
1. Understand the iterator protocol
2. Create custom iterators
3. Use generator functions with yield
4. Write generator expressions
5. Apply itertools patterns

## Core Concepts

### Iterator Protocol
```python
class Counter:
    def __init__(self, max):
        self.max = max
        self.current = 0
        
    def __iter__(self):
        return self
        
    def __next__(self):
        if self.current >= self.max:
            raise StopIteration
        self.current += 1
        return self.current
```

### Generator Functions
```python
def count_up_to(max):
    count = 1
    while count <= max:
        yield count
        count += 1

for num in count_up_to(5):
    print(num)
```

### Generator Expressions
```python
squares = (x**2 for x in range(10))
print(next(squares))  # 0
print(next(squares))  # 1
```

## 🔗 Practice
- [Problem 1](../../../problems/advanced/03-generators-iterators/problem-1.md)
- [Problem 2](../../../problems/advanced/03-generators-iterators/problem-2.md)
