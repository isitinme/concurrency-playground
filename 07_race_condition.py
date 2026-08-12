# 07_race_condition.py

import threading
import time


counter = 0


def increment_many_times(iterations: int) -> None:
    global counter

    for _ in range(iterations):
        current = counter

        # Encourage Python to switch to another thread.
        time.sleep(0)

        counter = current + 1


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
print(f"lost:     {expected - counter}")