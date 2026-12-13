# xaloAC
"""İlerleme takipçisi"""
import threading
from typing import Optional, Callable

class ProgressTracker:
    def __init__(self, total: int, callback: Optional[Callable] = None):
        self.total = max(total, 1)
        self.current = 0
        self.callback = callback
        self.lock = threading.Lock()
    
    def update(self, increment: int = 1, message: str = ""):
        with self.lock:
            self.current = min(self.current + increment, self.total)
            percent = int(self.current / self.total * 100)
            if self.callback:
                self.callback(percent, message)
    
    def done(self):
        with self.lock:
            self.current = self.total
            if self.callback:
                self.callback(100, "Tamamlandi")