# xaloAC
"""Dependency Injection Container"""
from __future__ import annotations
from typing import Dict, Type, Any, Callable
from functools import lru_cache

class Container:
    """IoC Container with lifecycle management"""
    
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def __init__(self):
        if not hasattr(self, '_initialized'):
            self._bindings: Dict[Type, Callable] = {}
            self._singletons: Dict[Type, Any] = {}
            self._initialized = True
    
    def bind(self, interface: Type, factory: Callable[[Container], Any]):
        self._bindings[interface] = factory
    
    def singleton(self, interface: Type, factory: Callable[[Container], Any]):
        self._bindings[interface] = lru_cache(maxsize=1)(lambda: factory(self))
    
    def resolve(self, interface: Type) -> Any:
        if interface not in self._bindings:
            raise KeyError(f"No binding for {interface.__name__}")
        return self._bindings[interface]()

# Global container
container = Container()