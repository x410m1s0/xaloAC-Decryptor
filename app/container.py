# xaloAC
"""DI Container - tüm bağımlılıkları yönetir"""
from typing import Dict, Any, Type
from utils.logger import setup_logger

logger = setup_logger(__name__)

class Container:
    """Basit Service Container"""
    
    _services: Dict[str, Any] = {}
    _factories: Dict[str, Type] = {}
    
    @classmethod
    def register(cls, name: str, instance: Any):
        cls._services[name] = instance
    
    @classmethod
    def register_factory(cls, name: str, factory: Type):
        cls._factories[name] = factory
    
    @classmethod
    def get(cls, name: str) -> Any:
        if name in cls._services:
            return cls._services[name]
        if name in cls._factories:
            instance = cls._factories[name]()
            cls._services[name] = instance
            return instance
        raise KeyError(f"Servis bulunamadi: {name}")