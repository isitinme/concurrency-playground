import threading
import time

class Inventory:
    def __init__(self, quantity: int) -> None:
        self.quantity = quantity
        self.lock = threading.Lock()

    def reserve(self, amount: int) -> bool:
        # Requirements:
        # Start with quantity=10.
        # Create five threads.
        # Every thread attempts to reserve 3.
        # A reservation succeeds only if enough quantity remains.
        # The inventory must never become negative.
        # Insert time.sleep(0.1) between checking and modifying the quantity to expose an unsafe implementation.
        if amount < 0:
            raise ValueError("amount must be positive")

        self.lock.acquire()
        try:
            if (self.quantity - amount) < 0:
                return False
            time.sleep(0.1)
            self.quantity -= amount
            return True
        finally:
            self.lock.release()

inventory = Inventory(10)

def customer(amount: int) -> None:
    success = inventory.reserve(amount)
    print(
        f"thread: {threading.current_thread().name}\n"
        f"success: {success}"
    )

threads = [
    threading.Thread(
        target=customer,
        args=(3,),
        name=f"customer-{i}"
    ) for i in range(5)
]
for t in threads:
    t.start()
for t in threads:
    t.join()

print(f"Inventory quantity remained: {inventory.quantity}")