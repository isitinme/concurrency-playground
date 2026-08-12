# Threading

A collection of small, self-contained scripts exploring concurrency and threading concepts — mostly Python (`threading`/`queue` from the standard library), with a couple of comparison examples in Go (`sync`, goroutines, channels).

Each file is a standalone program covering one concept. Files are numbered roughly in teaching order; gaps in the numbering are intentional.

## Running

No dependencies, virtualenv, or `go.mod` — everything uses only the standard library.

```bash
python3 01_thread_identity.py
go run 07_race_condiiton.go
```

## Concepts covered

### [`01_thread_identity.py`](01_thread_identity.py) — creating threads, `start()`/`join()`, thread identity

```mermaid
sequenceDiagram
    participant Main
    participant Worker
    Main->>Worker: start()
    activate Worker
    Worker-->>Worker: print PID, thread name, ident
    Main->>Worker: join() (blocks)
    Worker-->>Main: finished
    deactivate Worker
    Note over Main,Worker: loop repeats per worker (start+join together = sequential)
```

### [`02_thread_lifecycle.py`](02_thread_lifecycle.py) — thread lifecycle, `is_alive()`

```mermaid
sequenceDiagram
    participant Main
    participant Thread
    Main->>Thread: start()
    Main->>Main: is_alive() == True
    Thread-->>Thread: sleep(2)
    Main->>Thread: join() (blocks)
    Thread-->>Main: finished
    Main->>Main: is_alive() == False
```

### [`03_concurrent_io.py`](03_concurrent_io.py) — concurrent I/O-bound work

```mermaid
graph TD
    subgraph Sequential["sequential (~15s)"]
        direction LR
        A0[task-0] --> A1[task-1] --> A2[task-2] --> A3[task-3] --> A4[task-4]
    end
    subgraph Threaded["threaded (~5s)"]
        direction LR
        M[main] --> B0[task-0]
        M --> B1[task-1]
        M --> B2[task-2]
        M --> B3[task-3]
        M --> B4[task-4]
    end
```

### [`06_shared_memory.py`](06_shared_memory.py) — shared memory between threads

```mermaid
graph LR
    T1[worker-0] --> C[("counter (shared dict)")]
    T2[worker-1] --> C
    T3[worker-2] --> C
    T4[worker-3] --> C
    T5[worker-4] --> C
```

### [`07_race_condiiton.go`](07_race_condiiton.go) & [`07_race_condition.py`](07_race_condition.py) — race condition on a shared counter

```mermaid
sequenceDiagram
    participant T1
    participant T2
    participant Counter
    T1->>Counter: read (0)
    T2->>Counter: read (0)
    T1->>Counter: write (1)
    T2->>Counter: write (1)
    Note over Counter: expected 2, got 1 — lost update
```

### [`08_lock.py`](08_lock.py) — `threading.Lock` protecting a critical section

```mermaid
sequenceDiagram
    participant T1
    participant T2
    participant Lock
    T1->>Lock: acquire()
    activate Lock
    T2->>Lock: acquire() — blocks
    T1->>T1: counter += 1
    T1->>Lock: release()
    deactivate Lock
    Lock-->>T2: acquired
    activate Lock
    T2->>T2: counter += 1
    T2->>Lock: release()
    deactivate Lock
```

### [`08_semaphore.go`](08_semaphore.go) — semaphore via buffered channel

```mermaid
graph TD
    Sem["semaphore (3 permits)"]
    U1[user 1] -->|acquire| Sem
    U2[user 2] -->|acquire| Sem
    U3[user 3] -->|acquire| Sem
    U4[user 4] -.waits.-> Sem
    U5[user 5] -.waits.-> Sem
```

### [`09_bank.py`](09_bank.py) — locking a real-world critical section

```mermaid
sequenceDiagram
    participant T1 as thread-0
    participant T2 as thread-1
    participant Bank
    Note over Bank: balance = 100
    T1->>Bank: acquire lock, read balance (100)
    T2--)Bank: blocked, waiting for lock
    T1->>Bank: withdraw 80 → balance = 20
    T1->>Bank: release lock
    T2->>Bank: acquire lock, read balance (20)
    T2->>Bank: balance < 80 → refuse
    T2->>Bank: release lock
```

### [`11_deadlock.py`](11_deadlock.py) — deadlock from reacquiring a non-reentrant lock

```mermaid
sequenceDiagram
    participant Outer
    participant Lock
    Outer->>Lock: acquire() [1st]
    activate Lock
    Outer->>Outer: call inner()
    Outer->>Lock: acquire() [2nd, same thread]
    Note over Outer,Lock: same thread waits on itself forever → deadlock
    Note over Outer,Lock: detected via join(timeout=2)
```

### [`12_rlock.py`](12_rlock.py) — `threading.RLock` reentrant locking

```mermaid
sequenceDiagram
    participant Outer
    participant RLock
    Outer->>RLock: acquire() [count=1]
    Outer->>Outer: call inner()
    Outer->>RLock: acquire() [count=2, same owner OK]
    Outer->>RLock: release() [count=1]
    Outer->>RLock: release() [count=0]
    Note over Outer,RLock: no deadlock — thread finishes normally
```

### [`13_lock_timeout.py`](13_lock_timeout.py) — `Lock.acquire(timeout=...)`

```mermaid
sequenceDiagram
    participant Holder
    participant Waiter
    participant Lock
    Holder->>Lock: acquire()
    activate Lock
    Holder->>Holder: sleep(3)
    Waiter->>Lock: acquire(timeout=1)
    Note over Waiter,Lock: 1s elapses, still locked
    Lock-->>Waiter: timeout → False
    Waiter->>Waiter: give up
    Holder->>Lock: release()
    deactivate Lock
```

### [`14_inventory.py`](14_inventory.py) — protecting an invariant under contention

```mermaid
sequenceDiagram
    participant C1 as customer-0
    participant C2 as customer-1
    participant Inv as Inventory (qty=10)
    C1->>Inv: acquire lock, reserve(3)
    C2--)Inv: blocked, waiting
    Inv-->>C1: check ok, sleep(0.1), qty=7
    C1->>Inv: release lock
    C2->>Inv: acquire lock, reserve(3)
    Inv-->>C2: check ok, sleep(0.1), qty=4
    C2->>Inv: release lock
```

### [`15_event.py`](15_event.py) — `threading.Event` signaling

```mermaid
sequenceDiagram
    participant Service
    participant Client1 as client-0
    participant Client2 as client-1
    participant Event
    Client1->>Event: wait()
    Client2->>Event: wait()
    Service->>Service: sleep(3)
    Service->>Event: set()
    Event-->>Client1: wake up
    Event-->>Client2: wake up
```

### [`16_graceful_shutdown.py`](16_graceful_shutdown.py) — cancellable polling loop via `Event`

```mermaid
sequenceDiagram
    participant Main
    participant Worker
    participant Stop as stop_requested (Event)
    Main->>Worker: start()
    loop every 0.5s until set
        Worker->>Stop: wait(timeout=0.5)
        Stop-->>Worker: still False, keep working
    end
    Main->>Stop: set() (after 3s)
    Stop-->>Worker: True → exit loop
    Worker-->>Main: join() returns
```

### [`17_worker_pool.py`](17_worker_pool.py) — worker pool with `queue.Queue`

```mermaid
graph LR
    Q["work_queue: task-0..task-5"]
    Q --> W1[worker-0]
    Q --> W2[worker-1]
    Q --> W3[worker-2]
    W1 -->|task_done| Q
    W2 -->|task_done| Q
    W3 -->|task_done| Q
```

### [`18_inventory_queue.py`](18_inventory_queue.py) — producer/consumer with locked inventory and sentinel shutdown

```mermaid
graph LR
    Q["reserve_queue: 3,4,2,5,1,6,3,1,2,1"]
    Q --> C1[customer-0]
    Q --> C2[customer-1]
    Q --> C3[customer-2]
    C1 --> Inv[("Inventory (lock)")]
    C2 --> Inv
    C3 --> Inv
    N["None sentinel x3"] --> Q
```
