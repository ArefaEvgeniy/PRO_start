import time
import asyncio


async def task(name, delay):
    print(f"Task {name} started")
    await asyncio.sleep(delay)
    print(f"Task {name} completed")


async def main():
    await asyncio.gather(task("Task 1", 2), task("Task 2", 2))


start = time.time()
asyncio.run(main())
print(f"Total time taken: {time.time() - start} seconds")
