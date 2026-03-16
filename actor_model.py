#!/usr/bin/env python3
"""Actor model concurrency framework."""
import threading, queue, sys

class Actor:
    def __init__(self, name="actor"):
        self.name = name; self.mailbox = queue.Queue(); self._running = True
        self._thread = threading.Thread(target=self._loop, daemon=True); self._thread.start()
    def _loop(self):
        while self._running:
            try:
                msg = self.mailbox.get(timeout=0.1)
                self.receive(msg)
            except queue.Empty: continue
    def receive(self, msg): pass
    def send(self, msg): self.mailbox.put(msg)
    def stop(self): self._running = False

class PrintActor(Actor):
    def receive(self, msg): print(f"[{self.name}] {msg}")

class CounterActor(Actor):
    def __init__(self, name="counter"):
        super().__init__(name); self.count = 0
    def receive(self, msg):
        if msg == "inc": self.count += 1
        elif msg == "get": print(f"[{self.name}] count={self.count}")

class RouterActor(Actor):
    def __init__(self, workers):
        super().__init__("router"); self.workers = workers; self.idx = 0
    def receive(self, msg):
        self.workers[self.idx % len(self.workers)].send(msg); self.idx += 1

if __name__ == "__main__":
    import time
    workers = [PrintActor(f"worker-{i}") for i in range(3)]
    router = RouterActor(workers)
    for i in range(9): router.send(f"message-{i}")
    counter = CounterActor()
    for _ in range(5): counter.send("inc")
    counter.send("get")
    time.sleep(0.3)
    for w in workers: w.stop()
    router.stop(); counter.stop()
