import threading

class ReentrantMutex:
    def __init__(self):
        self._lock = threading.Lock()
        self._condition = threading.Condition(self._lock)
        self._owner = None
        self._count = 0
    
    def acquire(self):
        current = threading.current_thread()
        with self._lock:
            if self._owner == current:
                self._count += 1
                return
            while self._count > 0:
                self._condition.wait()
            self._owner = current
            self._count = 1
    
    def release(self):
        current = threading.current_thread()
        with self._lock:
            if self._owner != current:
                raise RuntimeError("cannot release un-acquired lock")
            self._count -= 1
            if self._count == 0:
                self._owner = None
                self._condition.notify()
    
    def is_locked(self):
        with self._lock:
            return self._count > 0
    
    def owned_by_current_thread(self):
        with self._lock:
            return self._owner == threading.current_thread()