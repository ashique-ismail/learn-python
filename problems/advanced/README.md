# Advanced Problems

Expert-level problems for mastering advanced Python concepts. These problems are designed for those working through the [Advanced Learning Guide](../../learning-guide/advanced/).

## 🎯 Focus Areas

- Decorators and closures
- Context managers and resource management
- Generators, iterators, and lazy evaluation
- More topics coming as learning guide expands

## 📚 Available Problem Sets

### [01 - Decorators and Closures Problems](./01-decorators-closures/)
**Master meta-programming**

- Problem 1: Building function decorators
- Problem 2: Advanced decorator patterns with state

**Related Learning:** [01-decorators-closures](../../learning-guide/advanced/01-decorators-closures/)

### [02 - Context Managers Problems](./02-context-managers/)
**Resource management mastery**

- Problem 1: Custom context manager implementation
- Problem 2: Complex resource handling scenarios

**Related Learning:** [02-context-managers](../../learning-guide/advanced/02-context-managers/)

### [03 - Generators and Iterators Problems](./03-generators-iterators/)
**Lazy evaluation and memory efficiency**

- Problem 1: Custom iterator implementation
- Problem 2: Generator-based data pipelines

**Related Learning:** [03-generators-iterators](../../learning-guide/advanced/03-generators-iterators/)

## 💡 Problem-Solving Approach for Advanced

### Expert-Level Strategy

Advanced problems require:
- **Deep Understanding**: Know how Python works internally
- **Design Patterns**: Choose appropriate abstractions
- **Performance**: Consider time and space complexity
- **Pythonic Solutions**: Write idiomatic, elegant code
- **Trade-offs**: Balance simplicity, performance, and maintainability

### Recommended Process

1. **Analyze Deeply**
   - What are the requirements and constraints?
   - What are the performance implications?
   - What edge cases and error conditions exist?
   - What are the design trade-offs?

2. **Design Elegantly**
   - What Python features best fit this problem?
   - What abstractions make sense?
   - How can this be Pythonic?
   - What's the simplest correct solution?

3. **Implement Carefully**
   - Write clean, documented code
   - Handle edge cases explicitly
   - Consider thread safety if relevant
   - Add comprehensive error handling

4. **Test Thoroughly**
   - Unit tests for all code paths
   - Edge case testing
   - Performance testing
   - Error condition testing

5. **Optimize Judiciously**
   - Profile to find actual bottlenecks
   - Optimize algorithmically first
   - Consider memory vs. speed trade-offs
   - Document optimization choices

## 🎓 Difficulty Levels

### ⭐⭐⭐ Hard (40-90 minutes)
- Complex use of advanced Python features
- Requires solid understanding of internals
- Multiple components interacting
- Performance considerations important

### ⭐⭐⭐⭐ Expert (1-3 hours)
- Extremely challenging algorithms or designs
- Requires deep Python expertise
- May need research and experimentation
- Production-quality code expected

## 🔧 Advanced Skills to Practice

### Decorator Design
```python
from functools import wraps

def retry(max_attempts=3):
    """Decorator that retries function on failure."""
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt == max_attempts - 1:
                        raise
                    print(f"Attempt {attempt + 1} failed: {e}")
        return wrapper
    return decorator
```

### Context Manager Protocol
```python
class DatabaseConnection:
    def __init__(self, connection_string):
        self.connection_string = connection_string
        self.connection = None
    
    def __enter__(self):
        self.connection = connect(self.connection_string)
        return self.connection
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.connection:
            if exc_type is None:
                self.connection.commit()
            else:
                self.connection.rollback()
            self.connection.close()
        return False  # Don't suppress exceptions
```

### Generator Patterns
```python
def batch_processor(items, batch_size):
    """Yield items in batches for memory efficiency."""
    batch = []
    for item in items:
        batch.append(item)
        if len(batch) >= batch_size:
            yield batch
            batch = []
    if batch:  # Don't forget remaining items
        yield batch
```

## 💪 Tips for Advanced Success

### Understand the Why
Don't just memorize patterns—understand when and why to use them.

### Read CPython Source
Understanding how features are implemented helps you use them effectively.

### Benchmark Everything
```python
import timeit

# Compare approaches
approach1_time = timeit.timeit(lambda: approach1(), number=10000)
approach2_time = timeit.timeit(lambda: approach2(), number=10000)
print(f"Approach 1: {approach1_time:.4f}s")
print(f"Approach 2: {approach2_time:.4f}s")
```

### Know the Standard Library
Many "advanced" solutions already exist in Python's stdlib.

### Write Production-Quality Code
- Comprehensive docstrings
- Type hints
- Error handling
- Unit tests
- Performance documentation

## 🐛 Common Advanced Pitfalls

### Pitfall 1: Overusing Advanced Features
**Problem:** Using decorators/metaclasses when simple code would work
**Solution:** Choose the simplest solution that meets requirements

### Pitfall 2: Ignoring Memory Usage
**Problem:** Loading entire datasets into memory
**Solution:** Use generators for large data processing

### Pitfall 3: Premature Abstraction
**Problem:** Creating complex abstractions before understanding needs
**Solution:** Start simple, refactor when patterns emerge

### Pitfall 4: Not Using Type Hints
**Problem:** Complex code without type annotations
**Solution:** Use type hints for better IDE support and catching errors

```python
from typing import Iterator, Callable

def process_items(
    items: Iterator[int],
    transformer: Callable[[int], str]
) -> list[str]:
    """Process items with type safety."""
    return [transformer(item) for item in items]
```

### Pitfall 5: Ignoring asyncio When Appropriate
**Problem:** Using threading for I/O-bound tasks
**Solution:** Consider async/await for concurrent I/O operations

## 📊 Performance Analysis

### Complexity Analysis
Always analyze and document:
- **Time Complexity**: O(n), O(log n), O(n²), etc.
- **Space Complexity**: Memory usage
- **Best/Average/Worst Cases**: Different scenarios

### Profiling Tools
```python
# Time profiling
import cProfile
cProfile.run('your_function()')

# Memory profiling
from memory_profiler import profile

@profile
def memory_intensive_function():
    # Your code here
    pass
```

## 🎯 Learning Goals

By completing advanced problems, you will:
- Master Python's most powerful features
- Write production-quality, maintainable code
- Understand performance implications deeply
- Design elegant, Pythonic solutions
- Handle complex real-world scenarios
- Contribute to advanced codebases confidently

## 📚 Recommended Resources

### Documentation
- [Python Data Model](https://docs.python.org/3/reference/datamodel.html)
- [Iterator Protocol](https://docs.python.org/3/library/stdtypes.html#iterator-types)
- [Context Manager Protocol](https://docs.python.org/3/reference/datamodel.html#context-managers)
- [Descriptor Protocol](https://docs.python.org/3/howto/descriptor.html)

### PEPs (Python Enhancement Proposals)
- PEP 343: with statement
- PEP 255: Generators
- PEP 318: Decorators
- PEP 484: Type Hints

### Books
- *Fluent Python* - Luciano Ramalho
- *Effective Python* - Brett Slatkin
- *Python Cookbook* - David Beazley

## 🔗 Beyond Problems

Advanced mastery comes from:
- **Reading Code**: Study open-source projects
- **Contributing**: Fix bugs, add features
- **Teaching**: Write tutorials, mentor others
- **Building**: Create libraries and tools

## 🌟 The Path to Mastery

Advanced Python is not about knowing every feature—it's about:
- **Judgment**: Knowing when to use advanced features
- **Simplicity**: Choosing simple solutions over complex ones
- **Performance**: Understanding trade-offs
- **Maintainability**: Writing code others can understand

**"Debugging is twice as hard as writing the code in the first place. Therefore, if you write the code as cleverly as possible, you are, by definition, not smart enough to debug it."** — Brian Kernighan

Write code that's clever where it matters, but simple everywhere else.

---

**Ready for the ultimate challenge?** Start with [01-decorators-closures/problem-1.md](./01-decorators-closures/problem-1.md)!
