import multiprocessing
import time


def producer(q):
    for i in range(5):
        print("Generating data in func_1...")
        time.sleep(1)
        print(f"func_1: Putting data {i} into queue")
        q.put(f"func_1: {i}")
        time.sleep(0.5)
    for _ in range(3):
        q.put("exit")


def consumer(q, number):
    for _ in range(5):
        print(f"Cnsumer {number}: Waiting for data...")
        item = q.get()
        if item == "exit":
            print(f"Consumer {number}: Exiting...")
            break
        print(f"Consumer {number}: Got data: {item}")
        time.sleep(0.5)


if __name__ == "__main__":
    q = multiprocessing.Queue()
    p1 = multiprocessing.Process(target=producer, args=(q,))
    p2 = multiprocessing.Process(target=consumer, args=(q, 1))
    p3 = multiprocessing.Process(target=consumer, args=(q, 2))
    p4 = multiprocessing.Process(target=consumer, args=(q, 3))

    p1.start()
    p2.start()
    p3.start()
    p4.start()

    p1.join()
    p2.join()
    p3.join()
    p4.join()
