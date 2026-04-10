# Key Concepts
```python
# Define coroutine
async def my_coroutine():
    await some_async_operation()
    return result

# Run coroutine
asyncio.run(my_coroutine())

# Multiple concurrent operations
await asyncio.gather(coro1(), coro2(), coro3())
```

💡 **Use async for:** Network I/O, database queries, file operations
