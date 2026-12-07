import threading
import time


lock = threading.RLock()


def task():
    print("Task started")
    lock.acquire()
    print("Lock acquired")
    # lock.release()
    # print("Lock released")

    print("-------------")

    lock.acquire()
    print("Lock acquired")
    lock.release()
    print("Lock released")
    lock.release()
    print("Lock released")


thread_1 = threading.Thread(target=task)
thread_2 = threading.Thread(target=task)

thread_1.start()
thread_2.start()

thread_1.join()
thread_2.join()
