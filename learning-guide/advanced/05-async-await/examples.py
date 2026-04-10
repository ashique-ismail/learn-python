"""Async/Await - Examples"""

import asyncio
import time

async def task(name, delay):
    """Async task with delay"""
    print(f"{name} starting...")
    await asyncio.sleep(delay)
    print(f"{name} done\!")
    return f"Result from {name}"

async def main():
    """Run multiple tasks concurrently"""
    start = time.time()
    
    results = await asyncio.gather(
        task("Task1", 1),
        task("Task2", 2),
        task("Task3", 1)
    )
    
    elapsed = time.time() - start
    print(f"\nCompleted in {elapsed:.2f}s")
    print(f"Results: {results}")

# Run
asyncio.run(main())
