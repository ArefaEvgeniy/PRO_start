import time
import threading


def task(name, delay):
    print(f"Task {name} started")
    time.sleep(delay)
    print(f"Task {name} completed")


threads = []
start = time.time()
for i in range(2):
    t = threading.Thread(target=task, args=(f"Task {i + 1}", 2))
    threads.append(t)
    t.start()

for t in threads:
    t.join()
print(f"Total time taken: {time.time() - start} seconds")
