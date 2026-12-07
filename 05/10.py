import multiprocessing
import time


def worker(number):
    print(f"Worker {number} is working")
    time.sleep(2)
    print(f"Worker {number} has finished working")


if __name__ == "__main__":
    time_start = time.time()

    processes = []
    for i in range(4):
        process = multiprocessing.Process(target=worker, args=(i,))
        processes.append(process)
        process.start()

    for i in processes:
        i.join()

    print(f"Execution time: {time.time() - time_start} seconds")
