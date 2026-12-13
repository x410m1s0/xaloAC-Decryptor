# xaloAC
"""Thread-safe Reporter Registry"""
from typing import Type, List
from threading import Lock
from .base import BaseReporter

class ReporterRegistry:
    _lock = Lock()
    _registry: List[Type[BaseReporter]] = []
    
    @classmethod
    def register(cls, reporter_cls: Type[BaseReporter]):
        with cls._lock:
            cls._registry.append(reporter_cls)
        return reporter_cls
    
    @classmethod
    def get_all(cls) -> List[Type[BaseReporter]]:
        with cls._lock:
            return cls._registry.copy()