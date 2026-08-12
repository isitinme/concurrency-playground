import queue
import threading
import time
from typing import Optional

INVENTORY_CAPACITY = 20
NUM_OF_THREADS = 3
reservations = [3, 4, 2, 5, 1, 6, 3, 1, 2, 1]

# Requirements:
# Create an Inventory with 10 units.
# Put these reservation amounts into a queue
# Start three worker threads.
# Each worker retrieves an amount and calls inventory.reserve(amount).
# Print the worker name, requested amount, success, and remaining quantity.
# Use one None sentinel per worker.
# Join both the queue and all worker threads.

reserve_queue: queue.Queue[Optional[int]] = queue.Queue()

class Inventory:
    def __init__(self, quantity: int) -> None:
        self.quantity = quantity
        self.lock = threading.Lock()

    def reserve(self, amount: int) -> tuple[bool, int]:
        if amount < 0:
            raise ValueError("amount must be positive")

        self.lock.acquire()
        try:
            if (self.quantity - amount) <= 0:
                return (False, 0)
            time.sleep(0.1)
            self.quantity -= amount
            return (True, self.quantity)
        finally:
            self.lock.release()

inventory = Inventory(INVENTORY_CAPACITY)

def customer() -> None:
    name = threading.current_thread().name
    processed = 0
    total_reserved = 0

    while True:
        amount = reserve_queue.get() 
        try:
            if amount is None:
                print(
                    f"thread {name} received sentinel, stopping\n"
                    f"processed {processed} reservations, with {total_reserved} in total\n"
                )
                return

            print(f"thread {name} is going to reserve {amount} from inventory")
            success, remaining = inventory.reserve(amount)
            processed += 1
            total_reserved += amount

            print(
                f"thread: {name}\n"
                f"success: {success}\n"
                f"amount: {amount}\n"
                f"remaining quantity: {remaining}\n"
            )
        except Exception as error:
            print(f"{name}: reservation failed with error {error}")
        finally:
            reserve_queue.task_done()

threads = [
    threading.Thread(
        target=customer,
        name=f"customer-{i}"
    ) for i in range(NUM_OF_THREADS)
]
for t in threads:
    t.start()

for r in reservations:
    reserve_queue.put(r)
# wait for actual work
reserve_queue.join()

for _ in threads:
    reserve_queue.put(None)
# wait until sentinels are consumed
reserve_queue.join()

# wait until threads are done
for t in threads:
    t.join()

print(f"Inventory quantity remained: {inventory.quantity}")