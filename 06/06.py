import time
import asyncio


async def micro_task_1():
    print("Micro task 1 completed")


async def micro_task_2():
    print("Micro task 2 completed")


async def macro_task():
    print("Macro task started")
    print("Micro task 1 scheduled")
    asyncio.create_task(micro_task_1())
    print("Micro task 2 scheduled")
    asyncio.create_task(micro_task_2())
    print("Macro task continued")
    await asyncio.sleep(4)
    print("Macro task completed")


async def main():
    print("Starting main")
    start = time.time()
    print("Macro task scheduled")
    task = asyncio.create_task(macro_task())
    print("Main continued")
    await task
    print("Main completed")
    print(f"Total time taken: {time.time() - start} seconds")


asyncio.run(main())
