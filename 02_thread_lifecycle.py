# 03_join.py

import threading
import time


def download(name: str, duration: float) -> None:
    print(f"{name}: started")
    time.sleep(duration)
    print(f"{name}: finished")


thread = threading.Thread(
    target=download,
    args=("file-A", 2),
)

print("main: starting worker")
thread.start()

print("main: worker is running")
print(f"main: is_alive={thread.is_alive()}")

thread.join()

print(f"main: is_alive={thread.is_alive()}")
print("main: worker has completed")