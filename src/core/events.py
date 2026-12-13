# xaloAC
"""Thread-safe EventBus"""
from typing import Dict, List, Callable, Any
from threading import Lock
from .interfaces import IEventBus

class EventBus(IEventBus):
    def __init__(self):
        self._lock = Lock()
        self._handlers: Dict[str, List[Callable]] = {}
    
    def emit(self, event: str, data: Any = None):
        with self._lock:
            handlers = self._handlers.get(event, []).copy()
        for handler in handlers:
            try:
                handler(data)
            except Exception as e:
                pass
    
    def subscribe(self, event: str, callback: Callable):
        with self._lock:
            if event not in self._handlers:
                self._handlers[event] = []
            self._handlers[event].append(callback)