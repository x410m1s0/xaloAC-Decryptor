# xaloAC
"""Decorator tabanlı otomatik kayıt sistemi"""
from typing import Dict, Type, Any

class AnalyzerRegistry:
    """Tüm analizörlerin kaydedildiği merkezi kayıt"""
    _registry: Dict[str, Type] = {}
    
    @classmethod
    def register(cls, category: str):
        """Decorator olarak kullanılır"""
        def wrapper(analyzer_class: Type):
            cls._registry[category] = analyzer_class
            return analyzer_class
        return wrapper
    
    @classmethod
    def get(cls, category: str) -> Type:
        return cls._registry.get(category)
    
    @classmethod
    def get_all(cls) -> Dict[str, Type]:
        return cls._registry.copy()
    
    @classmethod
    def discover(cls, package_path: str = "analyzers"):
        """importlib ile otomatik keşif"""
        import importlib
        import pkgutil
        
        package = importlib.import_module(package_path)
        for _, module_name, _ in pkgutil.iter_modules(package.__path__):
            importlib.import_module(f"{package_path}.{module_name}")
        
        return cls._registry