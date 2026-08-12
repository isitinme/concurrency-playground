import threading
import time

lock = threading.Lock()


def holder() -> None:
    with lock:
        print("Holder acquired the lock")
        time.sleep(3)
        print("Holder released the lock")

def waiter() -> None:
    print("waiter is trying to acquire the lock")
    acquired = lock.acquire(timeout=1) # The waiter times out after approximately one second instead of blocking indefinitely.
    if not acquired:
        print("waiter: timeout")
        return
    try:
        print("waiter acquired the lock")
    finally:
        lock.release()

holder = threading.Thread(target=holder)
waiter = threading.Thread(target=waiter)

holder.start()
time.sleep(0.5)
waiter.start()
holder.join()
waiter.join()