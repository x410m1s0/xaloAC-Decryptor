# xaloAC
"""Thread-safe Auto-Discovery Registry - v9.1"""
from __future__ import annotations
from typing import Dict, Type, Optional
from threading import Lock
import importlib
import pkgutil

class AnalyzerRegistry:
    """Auto-discovers analyzers via importlib - no manual registration needed."""
    
    _lock = Lock()
    _registry: Dict[str, Type] = {}
    _discovered = False
    
    @classmethod
    def discover(cls, package_path: str = "xaloac.analyzers") -> Dict[str, Type]:
        """Auto-discover all analyzers in the analyzers package."""
        if cls._discovered:
            return cls._registry
        
        with cls._lock:
            if cls._discovered:
                return cls._registry
            
            try:
                package = importlib.import_module(package_path)
                for _, module_name, _ in pkgutil.iter_modules(package.__path__):
                    module = importlib.import_module(f"{package_path}.{module_name}")
                    for attr_name in dir(module):
                        attr = getattr(module, attr_name)
                        if (isinstance(attr, type) and 
                            hasattr(attr, 'category') and 
                            attr_name.endswith('Analyzer') and
                            attr_name != 'BaseAnalyzer'):
                            cls._registry[attr.category] = attr
            except Exception:
                pass
            
            cls._discovered = True
            return cls._registry
    
    @classmethod
    def get(cls, category: str) -> Optional[Type]:
        cls.discover()
        with cls._lock:
            return cls._registry.get(category)
    
    @classmethod
    def get_all(cls) -> Dict[str, Type]:
        cls.discover()
        with cls._lock:
            return cls._registry.copy()
    
    @classmethod
    def reset(cls):
        """Reset registry (for testing)."""
        with cls._lock:
            cls._registry.clear()
            cls._discovered = False

# Same pattern for reporters
class ReporterRegistry:
    _lock = Lock()
    _registry: Dict[str, Type] = {}
    _discovered = False
    
    @classmethod
    def discover(cls, package_path: str = "xaloac.reports") -> Dict[str, Type]:
        if cls._discovered:
            return cls._registry
        
        with cls._lock:
            if cls._discovered:
                return cls._registry
            
            try:
                package = importlib.import_module(package_path)
                for _, module_name, _ in pkgutil.iter_modules(package.__path__):
                    if module_name in ('base', 'manager', 'registry', 'templates'):
                        continue
                    module = importlib.import_module(f"{package_path}.{module_name}")
                    for attr_name in dir(module):
                        attr = getattr(module, attr_name)
                        if (isinstance(attr, type) and 
                            hasattr(attr, 'format') and 
                            attr_name.endswith('Reporter') and
                            attr_name != 'BaseReporter'):
                            cls._registry[attr.format] = attr
            except Exception:
                pass
            
            cls._discovered = True
            return cls._registry
    
    @classmethod
    def get(cls, fmt: str) -> Optional[Type]:
        cls.discover()
        with cls._lock:
            return cls._registry.get(fmt)
    
    @classmethod
    def get_all(cls) -> Dict[str, Type]:
        cls.discover()
        with cls._lock:
            return cls._registry.copy()