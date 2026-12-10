import time
import asyncio


async def micro_task_1():
    print("Micro task 1 started")
    time.sleep(3)
    print("Micro task 1 completed")


async def micro_task_2():
    print("Micro task 2 started")
    time.sleep(3)
    print("Micro task 2 completed")


async def macro_task():
    print("Macro task started")
    print("Micro task 1 scheduled")
    asyncio.create_task(micro_task_1())
    print("Micro task 2 scheduled")
    asyncio.create_task(micro_task_2())
    print("Macro task continued")
    await asyncio.sleep(1)
    print("Macro task completed")


asyncio.run(macro_task())
