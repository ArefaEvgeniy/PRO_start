import threading
import time


lock = threading.Lock()


def print_numbers(n, name):
    for i in range(n):
        time.sleep(0.01)
        with lock:
            value = data[0]
            value += i
            time.sleep(0.01)
            data[0] = value

    time.sleep(0.01)
    print(f"{name} Total: {data[0]}")


data = [0]
start_time = time.time()
thread_1 = threading.Thread(target=print_numbers, args=(25, 1))
thread_2 = threading.Thread(target=print_numbers, args=(25, 2))
thread_3 = threading.Thread(target=print_numbers, args=(25, 3))
thread_4 = threading.Thread(target=print_numbers, args=(25, 4))

thread_1.start()
thread_2.start()
thread_3.start()
thread_4.start()

thread_1.join()
thread_2.join()
thread_3.join()
thread_4.join()

print(f"Execution time: {time.time() - start_time} seconds")

data = [0]
start_time = time.time()
print_numbers(25, name=1)
print_numbers(25, name=2)
print_numbers(25, name=3)
print_numbers(25, name=4)
print(f"Execution time: {time.time() - start_time} seconds")
