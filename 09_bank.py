import threading
import time

class Bank:
    def __init__(self, balance: int) -> None:
        self.balance = balance
        self.lock = threading.Lock()

    def _withdraw(self, amount: int) -> bool:
        """
        Non locked impementation
        """
        print(f"thread {threading.current_thread().name} has read the balance and it is {self.balance}")
        if self.balance < amount:
            return False
        time.sleep(0.01)
        self.balance -= amount
        return True

    def withdraw(self, amount: int) -> bool:
        """
        Locked impementation
        """
        with self.lock:
            print(f"thread {threading.current_thread().name} has read the balance and it is {self.balance}")
            if self.balance < amount:
                return False
            time.sleep(0.01)
            self.balance -= amount
            return True

bank = Bank(100)

threads = [
    threading.Thread(
        target=bank.withdraw,
        args=(80,),
        name=f"thread-{i}"
    ) for i in range(2)
]
for thread in threads:
    thread.start()
for thread in threads:
    thread.join()

print(f"Bank balance afterall: {bank.balance}")