import threading
import time


def print_numbers(n, name):
    global total
    for i in range(n):
        time.sleep(0.02)
        total += i
    print(f"{name} Total: {total}")


total = 0
start_time = time.time()
thread_1 = threading.Thread(target=print_numbers, args=(200, 1))
thread_2 = threading.Thread(target=print_numbers, args=(300, 2))
thread_3 = threading.Thread(target=print_numbers, args=(100, 3))
thread_4 = threading.Thread(target=print_numbers, args=(500, 4))

thread_1.start()
thread_2.start()
thread_3.start()
thread_4.start()

thread_1.join()
thread_2.join()
thread_3.join()
thread_4.join()

print("Total:", total)
print(f"Execution time: {time.time() - start_time} seconds")

total = 0
start_time = time.time()
print_numbers(200, name=1)
print_numbers(300, name=2)
print_numbers(100, name=3)
print_numbers(500, name=4)
print("Total:", total)
print(f"Execution time: {time.time() - start_time} seconds")
