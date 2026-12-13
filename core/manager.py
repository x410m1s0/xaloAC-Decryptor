# xaloAC
"""Analizör yöneticisi - Open/Closed prensibi"""
from pathlib import Path
from typing import Dict, List, Any, Type
from utils.logger import setup_logger
from config import Config

logger = setup_logger(__name__)

class AnalyzerManager:
    """
    Analizörleri merkezi yönetir.
    Yeni analizör eklenince main.py değişmez.
    """
    
    # Kayıtlı analizörler (kategori -> sınıf)
    _registry: Dict[str, Type] = {}
    
    @classmethod
    def register(cls, category: str, analyzer_class: Type):
        """Yeni bir analizör kaydet"""
        cls._registry[category] = analyzer_class
        logger.debug(f"Analizör kaydedildi: {category} -> {analyzer_class.__name__}")
    
    @classmethod
    def get_analyzer(cls, category: str) -> Type:
        """Kayıtlı analizörü getir"""
        return cls._registry.get(category)
    
    @classmethod
    def get_all_analyzers(cls) -> Dict[str, Type]:
        """Tüm kayıtlı analizörleri getir"""
        return cls._registry.copy()
    
    def __init__(self, found_files: Dict[str, Path], decrypt_engine=None):
        """
        found_files: BrowserFileFinder.scan() sonucu
        decrypt_engine: DecryptEngine instance (sadece şifre çözen analizörler için)
        """
        self.files = found_files
        self.decrypt_engine = decrypt_engine
        self.results: Dict[str, Any] = {}
    
    def run_all(self) -> Dict[str, Any]:
        """Tüm bulunan dosyalar için ilgili analizörleri çalıştır"""
        logger.info("Analizörler çalıştırılıyor...")
        
        for category, file_path in self.files.items():
            analyzer_class = self._registry.get(category)
            
            if analyzer_class is None:
                logger.warning(f"Analizör bulunamadi: {category}")
                continue
            
            try:
                # Şifre çözme gerektiren analizörler
                if category in ("login_data", "cookies", "web_data"):
                    if self.decrypt_engine is None:
                        logger.warning(f"Decrypt engine yok, atlaniyor: {category}")
                        continue
                    analyzer = analyzer_class(file_path, self.decrypt_engine)
                else:
                    analyzer = analyzer_class(file_path)
                
                result = analyzer.analyze()
                
                # Sonuçları kategorisine göre sakla
                if isinstance(result, tuple):
                    # Birden fazla sonuç dönenler (webdata -> cards + autofill)
                    if category == "web_data":
                        self.results["cards"] = result[0]
                        self.results["autofill"] = result[1]
                    elif category == "history":
                        self.results["history"] = result[0]
                        self.results["downloads"] = result[1]
                        self.results["searches"] = result[2]
                else:
                    self.results[category] = result
                
                logger.info(f"Analiz tamam: {category}")
                
            except Exception as e:
                logger.error(f"Analiz hatasi ({category}): {e}")
        
        return self.results
    
    def get_summary(self) -> Dict[str, int]:
        """Tüm sonuçların özetini döndür"""
        summary = {}
        for key, value in self.results.items():
            if isinstance(value, list):
                summary[key] = len(value)
            elif isinstance(value, dict):
                summary[key] = len(value)
        return summary


# ─── Analizörleri otomatik kaydet ───
def _register_analyzers():
    """Tüm analizörleri kaydet (modül import edilince otomatik çalışır)"""
    try:
        from analyzers.logins import LoginDataAnalyzer
        AnalyzerManager.register("login_data", LoginDataAnalyzer)
    except ImportError: pass
    
    try:
        from analyzers.cookies import CookiesAnalyzer
        AnalyzerManager.register("cookies", CookiesAnalyzer)
    except ImportError: pass
    
    try:
        from analyzers.webdata import WebDataAnalyzer
        AnalyzerManager.register("web_data", WebDataAnalyzer)
    except ImportError: pass
    
    try:
        from analyzers.history import HistoryAnalyzer
        AnalyzerManager.register("history", HistoryAnalyzer)
    except ImportError: pass
    
    try:
        from analyzers.bookmarks import BookmarksAnalyzer
        AnalyzerManager.register("bookmarks", BookmarksAnalyzer)
    except ImportError: pass
    
    logger.info(f"{len(AnalyzerManager._registry)} analizör kaydedildi")

_register_analyzers()