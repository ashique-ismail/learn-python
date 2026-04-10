# 05 - Async/Await

Master asynchronous programming with asyncio for concurrent operations.

## 🎯 Learning Objectives
1. Understand async/await syntax
2. Create coroutines with async def
3. Use asyncio.run() and event loop
4. Handle multiple async operations with asyncio.gather()
5. Know when to use async vs threading vs multiprocessing

## 📝 Core Concepts

### Basic Async Function
```python
import asyncio

async def greet(name):
    """Async function (coroutine)"""
    print(f"Hello, {name}\!")
    await asyncio.sleep(1)  # Non-blocking sleep
    print(f"Goodbye, {name}\!")

# Run async function
asyncio.run(greet("Alice"))
```

### Multiple Concurrent Operations
```python
import asyncio

async def fetch_data(id):
    print(f"Fetching data {id}...")
    await asyncio.sleep(1)
    return f"Data {id}"

async def main():
    # Run concurrently
    results = await asyncio.gather(
        fetch_data(1),
        fetch_data(2),
        fetch_data(3)
    )
    print(results)

asyncio.run(main())
```

### When to Use Async
- **Async**: I/O-bound tasks (network, files, databases)
- **Threading**: I/O-bound with blocking libraries
- **Multiprocessing**: CPU-bound tasks

## 🔗 Practice
- [Problem 1](../../../problems/advanced/05-async-await/problem-1.md)
- [Problem 2](../../../problems/advanced/05-async-await/problem-2.md)
