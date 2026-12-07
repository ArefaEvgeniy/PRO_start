import threading
import time


def demon():
    i = 0
    while i < 10:
        print("Demon is working...")
        time.sleep(1)
        i += 1


demon_thread = threading.Thread(target=demon)
demon_thread.daemon = True
demon_thread.start()

print("Main is working...")
time.sleep(5)
print("Main finished working")
