import multiprocessing
import threading
import time


def func(start, end):
    s = 0
    for i in range(start, end):
        s += i
    return s


if __name__ == "__main__":
    N = 100000000

    # Single process execution
    start_time = time.time()
    result = func(1, N)
    print(f"Single process result: {result}")
    print(f"Single process execution time: {time.time() - start_time} seconds")

    # Multi-threading execution
    start_time = time.time()
    num_threads = 4
    chunk_size = N // num_threads
    for i in range(num_threads):
        start = i * chunk_size
        end = (i + 1) * chunk_size if i < num_threads - 1 else N
        thread = threading.Thread(target=func, args=(start, end))
        thread.start()
        thread.join()
    print(f"Multi-threading execution time: {time.time() - start_time} seconds")

    # Multi-processing execution
    start_time = time.time()
    num_processes = 4
    chunk_size = N // num_processes
    ranges = [(i * chunk_size, (i + 1) * chunk_size) for i in range(num_processes)]
    print(ranges)

    with multiprocessing.Pool(processes=num_processes) as pool:
        results = pool.starmap(func, ranges)
    result = sum(results)
    print(f"Multi-processing result: {result}")
    print(f"Multi-processing execution time: {time.time() - start_time} seconds")
