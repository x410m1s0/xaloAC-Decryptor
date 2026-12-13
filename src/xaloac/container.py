# xaloAC
"""DI Container - Gerçek Constructor Injection"""
from typing import Dict, Type, Any, Callable
from functools import lru_cache

class Container:
    """IoC Container - Constructor Injection"""
    
    def __init__(self):
        self._bindings: Dict[Type, Callable] = {}
        self._instances: Dict[Type, Any] = {}
    
    def bind(self, interface: Type, factory: Callable):
        """Bir interface'e somut implementasyon bağla"""
        self._bindings[interface] = factory
    
    def singleton(self, interface: Type, factory: Callable):
        """Singleton olarak bağla"""
        self._bindings[interface] = lru_cache(maxsize=1)(factory)
    
    def resolve(self, interface: Type) -> Any:
        """Interface'in somut implementasyonunu döndür"""
        if interface not in self._bindings:
            raise KeyError(f"Bagli degil: {interface.__name__}")
        return self._bindings[interface](self)