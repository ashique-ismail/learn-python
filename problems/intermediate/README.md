# Intermediate Problems

Challenging problems for reinforcing intermediate Python concepts. These problems are designed for those working through the [Intermediate Learning Guide](../../learning-guide/intermediate/).

## 🎯 Focus Areas

- Advanced functions and scope
- File operations and I/O
- Error handling and exceptions
- More topics coming as learning guide expands

## 📚 Available Problem Sets

### [01 - Functions Deep Dive Problems](./01-functions-deep-dive/)
**Master function usage**

- Problem 1: Variable arguments and flexible functions
- Problem 2: Scope, closures, and function design

**Related Learning:** [01-functions-deep-dive](../../learning-guide/intermediate/01-functions-deep-dive/)

### [02 - File I/O Problems](./02-file-io/)
**Work with file operations**

- Problem 1: Reading and processing text files
- Problem 2: CSV and JSON data manipulation

**Related Learning:** [02-file-io](../../learning-guide/intermediate/02-file-io/)

### [03 - Error Handling Problems](./03-error-handling/)
**Build robust applications**

- Problem 1: Exception handling patterns
- Problem 2: Custom exceptions and validation

**Related Learning:** [03-error-handling](../../learning-guide/intermediate/03-error-handling/)

## 💡 Problem-Solving Approach for Intermediate

### Level Up Your Strategy

At this level, problems require:
- **Planning**: Sketch the solution before coding
- **Decomposition**: Break complex problems into functions
- **Error Handling**: Consider what could go wrong
- **Testing**: Think about edge cases upfront

### Recommended Process

1. **Understand Requirements**
   - What are the inputs and outputs?
   - What are the constraints?
   - What edge cases exist?

2. **Design the Solution**
   - What functions do you need?
   - What data structures are appropriate?
   - How will you handle errors?

3. **Implement Incrementally**
   - Write one function at a time
   - Test each function independently
   - Build up to complete solution

4. **Refactor**
   - Is the code readable?
   - Can it be simplified?
   - Is it following Python idioms?

5. **Optimize** (if needed)
   - Profile to find bottlenecks
   - Optimize only what matters
   - Don't sacrifice readability unnecessarily

## 🎓 Difficulty Levels

### ⭐⭐ Medium (20-30 minutes)
- Apply multiple intermediate concepts
- Requires good understanding of fundamentals
- Some problem-solving creativity needed

### ⭐⭐⭐ Hard (40-60 minutes)
- Complex logic or algorithms
- Multiple components working together
- Performance considerations may matter

## 🔧 Intermediate Skills to Practice

### Writing Clean Functions
```python
# Less clear
def f(x, y):
    return x + y if x > 0 else y

# More clear
def add_if_positive(first_number, second_number):
    """Add numbers if first is positive, otherwise return second."""
    if first_number > 0:
        return first_number + second_number
    return second_number
```

### Handling Errors Gracefully
```python
# Don't just catch everything
try:
    result = risky_operation()
except:  # Too broad!
    pass

# Be specific
try:
    result = risky_operation()
except FileNotFoundError:
    print("File not found, using default")
    result = default_value
except PermissionError:
    print("Permission denied")
    raise
```

### Using Context Managers
```python
# Manual file handling
file = open('data.txt', 'r')
try:
    data = file.read()
finally:
    file.close()

# Better with context manager
with open('data.txt', 'r') as file:
    data = file.read()
# File automatically closed
```

## 💪 Tips for Intermediate Success

### Write Tests
```python
def add(a, b):
    return a + b

# Test your functions
assert add(2, 3) == 5
assert add(-1, 1) == 0
assert add(0, 0) == 0
print("All tests passed!")
```

### Use Meaningful Names
```python
# Vague
def process(data):
    result = []
    for item in data:
        result.append(item * 2)
    return result

# Clear
def double_all_values(numbers):
    doubled = []
    for number in numbers:
        doubled.append(number * 2)
    return doubled
```

### Think About Edge Cases
- Empty inputs (empty list, empty string, None)
- Boundary values (0, -1, maximum values)
- Invalid inputs (wrong type, out of range)
- Unusual but valid inputs

### Profile Before Optimizing
```python
import time

start = time.time()
result = your_function()
end = time.time()
print(f"Took {end - start:.4f} seconds")
```

## 🐛 Common Intermediate Mistakes

### Mistake 1: Premature Optimization
**Problem:** Optimizing before knowing where the bottleneck is
**Solution:** Make it work, make it right, then make it fast

### Mistake 2: Catching Too Broadly
**Problem:** `except Exception:` catches everything
**Solution:** Catch specific exceptions you know how to handle

### Mistake 3: Not Using Standard Library
**Problem:** Reinventing solutions that exist in stdlib
**Solution:** Read Python docs, learn what's available

### Mistake 4: Mutable Default Arguments
**Problem:** `def func(items=[]):` causes bugs
**Solution:** Use `None` as default, create list inside function

## 📊 Tracking Progress

Monitor your growth:
- Track time spent per problem
- Note which concepts you find challenging
- Review problems after 1 week
- Can you solve them faster the second time?

## 🎯 Learning Goals

By completing intermediate problems, you will:
- Write more professional, maintainable code
- Handle files and data sources confidently
- Build robust error handling into applications
- Design multi-function solutions
- Think about code organization and structure
- Understand trade-offs between different approaches

## 🔗 Related Resources

- [Intermediate Learning Guide](../../learning-guide/intermediate/) - Concepts and explanations
- [Python Documentation](https://docs.python.org/3/) - Official Python docs
- [PEP 8](https://pep8.org/) - Style guide for Python code

## 🌟 Remember

Intermediate level is about more than syntax—it's about:
- **Design**: Structuring code well
- **Robustness**: Handling errors gracefully
- **Readability**: Writing code others can understand
- **Professionalism**: Following best practices

**"Good code is its own best documentation."** — Steve McConnell

---

**Ready for the challenge?** Start with [01-functions-deep-dive/problem-1.md](./01-functions-deep-dive/problem-1.md)!
