# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repository is

A personal study collection of small, self-contained scripts exploring concurrency and threading concepts, primarily in Python (`threading`/`queue` stdlib) with a couple of comparison examples in Go (`sync`/goroutines). There is no shared library code, no package structure, and no build system — each numbered file is a standalone program covering one concept, runnable independently.

Files are numbered roughly in teaching order (identity → lifecycle → I/O concurrency → shared memory races → locks/semaphores → deadlocks → coordination primitives → worker pools). Gaps in the numbering (e.g. no 04, 05, 10) are intentional — not missing files.

## Running examples

No dependency manager, virtualenv, or `go.mod` exists — everything uses only the standard library.

```bash
# Run any Python example directly
python3 01_thread_identity.py

# Run any Go example directly
go run 07_race_condiiton.go
```

Notes when running specific files:
- `07_race_condiiton.go` (typo in filename is intentional/original) and `07_race_condition.py` are paired examples of the same unsynchronized-counter race, one in Go one in Python — compare output non-determinism between runs.
- `11_deadlock.py` intentionally hangs the worker thread (a `Lock` reacquired by the same thread). The script itself detects this via `thread.join(timeout=2)` and prints "Deadlock is detected" rather than hanging forever — this is expected behavior, not a bug to fix.
- `08_lock.py`, `14_inventory.py`, `18_inventory_queue.py` deliberately use `time.sleep(...)` inside critical sections to widen race windows and make non-atomic read-modify-write bugs observable; do not "optimize" these sleeps away when reading/editing these files, that defeats their teaching purpose.

## Conventions used across files

- Each file is fully self-contained (imports, module-level code, and often a `main()` or bare top-level script body) — there is no cross-file importing.
- Files favor a narrative style: comments above tricky primitives explain the underlying mechanism (e.g. how a `Lock` maps to `acquire`/`release` = `wait(S)`/`signal(S)`, how `RLock` tracks owning thread + acquisition count, how `Event` is a set/clear/wait flag). When adding new examples, keep this pattern of explaining *why* a primitive behaves as it does, not just *what* the code does.
- Worker-pool style examples (`17_worker_pool.py`, `18_inventory_queue.py`) use `queue.Queue` with `task_done()`/`join()` for completion tracking, and `None` sentinels (one per worker) to signal shutdown — follow this same pattern for new producer/consumer examples rather than introducing a different shutdown mechanism.
- Threads doing bounded/pool work are typically created with `daemon=True` (see `17_worker_pool.py`); ad-hoc one-off threads in the simpler examples are not.
