import threading
import time


lock = threading.Semaphore(2)


def worker(number):
    # time.sleep(1)
    with lock:
        print(f"Worker {number} is working")
        time.sleep(2)
        print(f"Worker {number} has finished working")


thread_1 = threading.Thread(target=worker, args=(1,))
thread_2 = threading.Thread(target=worker, args=(2,))
thread_3 = threading.Thread(target=worker, args=(3,))
thread_4 = threading.Thread(target=worker, args=(4,))

thread_1.start()
thread_2.start()
thread_3.start()
thread_4.start()

thread_1.join()
thread_2.join()
thread_3.join()
thread_4.join()
