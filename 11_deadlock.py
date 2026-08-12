import threading

# A regular Lock cannot be acquired twice by the same thread.

# The sequence is:
# outer() acquires lock.
# outer() calls inner().
# inner() attempts to acquire the same lock.
# The lock is already occupied.
# The occupying thread is the same thread currently waiting.
# Nobody can make progress.

# The program will not exit naturally because the stuck worker is a non-daemon thread. Stop it with Ctrl+C.

lock = threading.Lock()

def inner() -> None:
    print("Inner: trying to acquire the lock")
    with lock:
        print("Innter: lock acquired")

def outer() -> None:
    print("Outer: tryin to acquire the lock")
    with lock:
        print("Outer: lock acuired")
        inner()

thread = threading.Thread(target=outer)
thread.start()
thread.join(timeout=2)

if thread.is_alive():
    print("Deadlock is detected")

print("finish")