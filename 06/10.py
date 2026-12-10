import random
import asyncio


response_number = 1


async def user(name, queue):
    print(f"User {name} started")
    global response_number
    for _ in range(5):
        await asyncio.sleep(random.randint(1, 3))
        task = f"Task {response_number} from User {name}"
        response_number += 1
        await queue.put(task)
        print(f"User {name} added {task} to the queue, len(queue) = {queue.qsize()}")
    print(f"User {name} completed")


async def db(queue):
    print("DB started")
    while True:
        task = await queue.get()
        print(f"DB processing {task}, len(queue) = {queue.qsize()}")
        await asyncio.sleep(1)
        print(f"DB completed {task}")
        queue.task_done()


async def main():
    queue = asyncio.Queue(maxsize=10)
    users = [user(i, queue) for i in range(1, 8)]
    await asyncio.gather(db(queue), *users)


asyncio.run(main())
