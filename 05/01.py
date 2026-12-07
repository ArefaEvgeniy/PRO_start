import threading
import time


def print_numbers():
    total = 0
    for i in range(500):
        time.sleep(0.02)
        total += i
    print(f"Total: {total}")


start_time = time.time()
thread_1 = threading.Thread(target=print_numbers)
thread_2 = threading.Thread(target=print_numbers)
thread_3 = threading.Thread(target=print_numbers)
thread_4 = threading.Thread(target=print_numbers)

thread_1.start()
thread_2.start()
thread_3.start()
thread_4.start()

thread_1.join()
thread_2.join()
thread_3.join()
thread_4.join()

print(f"Execution time: {time.time() - start_time} seconds")

start_time = time.time()
print_numbers()
print_numbers()
print_numbers()
print_numbers()
print(f"Execution time: {time.time() - start_time} seconds")
