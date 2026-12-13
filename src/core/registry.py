# xaloAC
"""Thread-safe Analyzer Registry"""
from typing import Dict, Type, Optional
from threading import Lock
from .interfaces import IAnalyzer

class AnalyzerRegistry:
    _lock = Lock()
    _registry: Dict[str, Type[IAnalyzer]] = {}
    
    @classmethod
    def register(cls, category: str):
        """Decorator - Thread-safe"""
        def wrapper(analyzer_cls: Type[IAnalyzer]):
            with cls._lock:
                cls._registry[category] = analyzer_cls
            return analyzer_cls
        return wrapper
    
    @classmethod
    def get(cls, category: str) -> Optional[Type[IAnalyzer]]:
        with cls._lock:
            return cls._registry.get(category)
    
    @classmethod
    def discover(cls):
        """entry_points() ile plugin keşfi"""
        import sys
        if sys.version_info >= (3, 10):
            from importlib.metadata import entry_points
            eps = entry_points(group="xaloac.plugins")
        else:
            from importlib.metadata import entry_points
            eps = entry_points().get("xaloac.plugins", [])
        
        for ep in eps:
            try:
                ep.load()
            except Exception as e:
                pass