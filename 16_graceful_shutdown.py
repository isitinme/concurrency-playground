import threading
import time

# this pattern appears in:
# Background monitoring
# Polling workers
# Resource cleanup
# Application shutdown
# Long-lived network connections

stop_requested = threading.Event()

def worker() -> None:
    print("worker started")
    counter = 0

    while not stop_requested.wait(timeout=0.5):
        counter += 1
        print(f"count: {counter}")

    print("worked finished")

worker_thread = threading.Thread(target=worker)
worker_thread.start()

try:
    time.sleep(3)
finally:
    stop_requested.set()
    worker_thread.join()

print("main finished")