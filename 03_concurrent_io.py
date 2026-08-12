# 04_concurrent_io.py

# This is why threads work particularly well for:
# HTTP requests
# Database queries
# File operations
# Socket communication
# Waiting on external programs

import threading
import time

TASK_NUMBER = 5

def io_operation(task_id: int) -> None:
    timeout = task_id + 1
    thread_name = threading.current_thread().name
    print(f"task {task_id}: started, timeout: {timeout}, thread name: {thread_name}")
    time.sleep(timeout)  # Simulates waiting for network, disk, or database I/O
    print(f"task {task_id}: finished")


def run_sequentially() -> None:
    started_at = time.perf_counter()

    for task_id in range(TASK_NUMBER):
        io_operation(task_id)

    elapsed = time.perf_counter() - started_at
    print(f"sequential time: {elapsed:.2f}s")


def run_with_threads() -> None:
    started_at = time.perf_counter()

    threads = [
        threading.Thread(
            target=io_operation,
            args=(task_id,),
            name=f"worker-{task_id}",
        )
        for task_id in range(TASK_NUMBER)
    ]

    for thread in threads:
        thread.start()
        print(f"{thread.name} has been launched")

    for thread in threads:
        thread.join()

    elapsed = time.perf_counter() - started_at
    print(f"threaded time: {elapsed:.2f}s")

print("SEQUENTIAL")
run_sequentially()

print("\nTHREADED")
run_with_threads()