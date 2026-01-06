import threading
import time

class CountingSemaphore:
    def __init__(self, initial_value=1):
        self._value = initial_value
        self._lock = threading.Lock()
        self._condition = threading.Condition(self._lock)
    
    def acquire(self, timeout=None):
        with self._lock:
            if timeout is None:
                while self._value <= 0:
                    self._condition.wait()
            else:
                end = time.time() + timeout
                while self._value <= 0:
                    remaining = end - time.time()
                    if remaining <= 0:
                        return False
                    self._condition.wait(remaining)
            self._value -= 1
            return True
    
    def release(self):
        with self._lock:
            self._value += 1
            self._condition.notify()
    
    def get_value(self):
        with self._lock:
            return self._value