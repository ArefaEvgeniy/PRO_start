import multiprocessing
import time
import random


def worker(q: multiprocessing.Queue, number: int):
    print(f"Worker {number} is working")
    time.sleep(random.randint(1, 3))
    result = f"Worker {number} has finished working"
    q.put(result)
    print(f"Worker {number} has finished working")


if __name__ == "__main__":
    time_start = time.time()

    q = multiprocessing.Queue()
    processes = []
    for i in range(4):
        process = multiprocessing.Process(target=worker, args=(q, i+1))
        processes.append(process)
        process.start()

    for i in processes:
        i.join()

    results = []
    while not q.empty():
        results.append(q.get())

    print(f"Execution time: {time.time() - time_start} seconds")
    for item in results:
        print(item)
