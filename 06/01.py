import time


def task(name, delay):
    print(f"Task {name} started")
    time.sleep(delay)
    print(f"Task {name} completed")


start = time.time()
task("Task 1", 2)
task("Task 2", 2)
print(f"Total time taken: {time.time() - start} seconds")
