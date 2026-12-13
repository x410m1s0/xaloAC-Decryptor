# xaloAC
"""AnalyzerFactory - Tam sürüm"""
from typing import Optional, Dict, Type
from pathlib import Path
from .interfaces import IAnalyzer, IDecryptor
from .registry import AnalyzerRegistry
from .decryptor import DecryptEngine

class AnalyzerFactory:
    """Analizör nesnelerini dependency injection ile oluşturur"""
    
    CATEGORIES_NEEDING_DECRYPT: set = {"login_data", "cookies", "web_data"}
    
    def __init__(self, container):
        self.container = container
    
    def create(self, category: str, file_path: Path) -> Optional[IAnalyzer]:
        """Kategoriye göre analizör oluştur"""
        analyzer_cls = AnalyzerRegistry.get(category)
        if analyzer_cls is None:
            return None
        
        if category in self.CATEGORIES_NEEDING_DECRYPT:
            decrypt_engine = self.container.resolve(DecryptEngine)
            return analyzer_cls(file_path, decrypt_engine)
        
        return analyzer_cls(file_path)
    
    def create_all(self, files: Dict[str, Path]) -> Dict[str, IAnalyzer]:
        """Tüm bulunan dosyalar için analizör oluştur"""
        analyzers = {}
        for category, file_path in files.items():
            analyzer = self.create(category, file_path)
            if analyzer:
                analyzers[category] = analyzer
        return analyzers