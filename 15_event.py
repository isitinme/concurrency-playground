import threading
import time

# Event communicates that something has happened:
# event.set()      # Change flag to True and wake waiting threads
# event.clear()    # Change flag back to False
# event.wait()     # Block until flag becomes True

service_event = threading.Event()

def service() -> None:
    print("service has started")
    time.sleep(3)
    print("servcice is ready")
    service_event.set()

def client() -> None:
    print(f"client: {threading.current_thread().name} has started")
    service_event.wait()
    print(f"client: {threading.current_thread().name} has received service\'s signal")

service_thread = threading.Thread(target=service)
clients = [
    threading.Thread(
        target=client,
        name=f"client-{i}"
    ) for i in range(3)
]

service_thread.start()
for c in clients:
    c.start()

service_thread.join()
for c in clients:
    c.join()