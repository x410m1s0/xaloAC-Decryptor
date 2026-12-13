# xaloAC
"""İlerleme takipçisi"""
import threading
from typing import Optional, Callable
from utils.logger import setup_logger

logger = setup_logger(__name__)

class ProgressTracker:
    def __init__(self, total: int, callback: Optional[Callable] = None):
        self.total = total
        self.current = 0
        self.callback = callback
        self.lock = threading.Lock()
    
    def update(self, increment: int = 1, message: str = ""):
        with self.lock:
            self.current += increment
            percent = int(self.current / self.total * 100) if self.total > 0 else 0
            
            if self.callback:
                self.callback(percent, message)
            
            logger.debug(f"Progress: {self.current}/{self.total} ({percent}%) {message}")
    
    def done(self):
        with self.lock:
            self.current = self.total
            if self.callback:
                self.callback(100, "Tamamlandi")