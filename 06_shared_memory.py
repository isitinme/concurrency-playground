import threading

counter = {"value": 0}

def increment() -> None:
    print(f"threa name: {threading.current_thread().name}")
    counter["value"] += 1

threads = [
    threading.Thread(target=increment, name=f"worker-{i}")
    for i in range(5)
]
for thread in threads:
    thread.start()
for thread in threads:
    thread.join()

print(f"counter value: {counter['value']}")