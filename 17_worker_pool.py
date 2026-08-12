# 19_worker_pool.py

import queue
import threading
import time

work_queue: queue.Queue[str] = queue.Queue()

def worker() -> None:
    while True:
        task = work_queue.get()

        try:
            print(
                f"{threading.current_thread().name}: "
                f"started {task}"
            )

            time.sleep(2)

            print(
                f"{threading.current_thread().name}: "
                f"finished {task}"
            )
        finally:
            work_queue.task_done()


workers = [
    threading.Thread(
        target=worker,
        name=f"worker-{i}",
        daemon=True,
    )
    for i in range(3)
]

for thread in workers:
    thread.start()

started_at = time.perf_counter()

for task_id in range(6):
    work_queue.put(f"task-{task_id}")

work_queue.join()

elapsed = time.perf_counter() - started_at
print(f"main: completed in {elapsed:.2f}s")