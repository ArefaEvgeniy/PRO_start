import time
import multiprocessing


def task(name, delay):
    print(f"Task {name} started")
    time.sleep(delay)
    print(f"Task {name} completed")


if __name__ == "__main__":
    processes = []
    start = time.time()
    for i in range(2):
        p = multiprocessing.Process(target=task, args=(f"Task {i + 1}", 2))
        processes.append(p)
        p.start()
    for p in processes:
        p.join()
    print(f"Total time taken: {time.time() - start} seconds")
