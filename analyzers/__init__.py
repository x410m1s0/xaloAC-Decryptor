# xaloAC
"""
Analizör modülü.
Bu dosya import edildiğinde tüm analizörler otomatik keşfedilir.
"""
import importlib
import pkgutil
from core.registry import AnalyzerRegistry
from utils.logger import setup_logger

logger = setup_logger(__name__)

# Paket içindeki tüm modülleri otomatik yükle
__all__ = []

for _, module_name, _ in pkgutil.iter_modules(__path__):
    try:
        importlib.import_module(f"{__name__}.{module_name}")
        __all__.append(module_name)
    except Exception as e:
        logger.warning(f"Modul yuklenemedi ({module_name}): {e}")

logger.info(f"Analizörler kesfedildi: {list(AnalyzerRegistry.get_all().keys())}")