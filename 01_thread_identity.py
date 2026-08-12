# Python threading is best understood as concurrency inside one process: several threads share the same memory, while the operating system switches execution among them.
# threaing.Thread - is an OS-managed thread

import os
import threading
import time

# all the threads share the same memory, thus, each thread would read the same value here
now = round(time.time(), 2)

def show_context(label: str) -> None:
    thread = threading.current_thread()
    print(
        f"Start: {label}: \n"
        f"PID: {os.getpid()} \n"
        f"NOW: {now} \n"
        f"THREAD NAME: {thread.name} \n"
        f"THREAD ID: {thread.ident}"
    )
    time.sleep(1)
    print(
        f"Finish: {label} \n"
    )

def launch_workers(n: int) -> None:
    print(f"Launch {n} workers..")
    for i in range(0, n):
        name="my-worker-{}".format(i)
        worker = threading.Thread(
            target=show_context,
            args=("worker {}".format(i),),
            name=name
        )
        # start() does not wait for the worker to finish. The main thread continues immediately.
        worker.start()
        # join() blocks the calling thread until the target thread finishes.
        worker.join()

def main() -> None:
    show_context("main")
    launch_workers(5)
    print("Finished..")

if __name__ == "__main__":
    main()