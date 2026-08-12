import threading

rlock = threading.RLock()

# Internally, an RLock keeps track of:
# Which thread owns it.
# How many times that thread acquired it.
# It becomes available to other threads only after the owner releases it the same number of times.

def inner() -> None:
    print("Inner: trying to acquire lock")
    with rlock:
        print("Inner: lock acuired")

def outer() -> None:
    print("Outer: trying to acquire lock")
    with rlock:
        print("Outer: lock acquired")
        inner()

thread = threading.Thread(target=outer)
thread.start()
thread.join()

if thread.is_alive():
    print("Deadlock detecred")
else:
    print("RLock was acquired and released two times. The thread finished. The main thread also finished")