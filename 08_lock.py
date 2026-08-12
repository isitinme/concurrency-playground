# 08_lock.py

import threading
import time

counter = 0
# A lock ensures that only one thread at a time enters a protected section of code.
counter_lock = threading.Lock()

def increment_many_times(iterations: int) -> None:
    global counter
    for _ in range(iterations):
        # The code protected by a lock is called a critical section
        # Keep critical sections as small as correctness permits.
        # with counter_lock:
            # current = counter
            # time.sleep(0)
            # counter = current + 1

        counter_lock.acquire() # acquire semaphore, decrementing its counter, wait(S)
        try:
            counter += 1 # critical section
        finally:
            counter_lock.release() # release semaphore, incrementing its counter, signal(S)

thread_count = 5
increments_per_thread = 1_000

threads = [
    threading.Thread(
        target=increment_many_times,
        args=(increments_per_thread,),
        name=f"worker-{i}",
    )
    for i in range(thread_count)
]

for thread in threads:
    thread.start()

for thread in threads:
    thread.join()

expected = thread_count * increments_per_thread

print(f"expected: {expected}")
print(f"actual:   {counter}")