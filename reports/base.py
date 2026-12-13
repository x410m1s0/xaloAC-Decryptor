# xaloAC
"""Temel rapor sınıfı"""
from abc import ABC, abstractmethod
from pathlib import Path
from utils.logger import setup_logger

logger = setup_logger(__name__)

class BaseReporter(ABC):
    """Tüm rapor sınıfları için ortak arayüz"""
    
    def __init__(self, output_dir: Path):
        self.output_dir = output_dir
        self.output_dir.mkdir(parents=True, exist_ok=True)
    
    @abstractmethod
    def generate(self, **kwargs) -> Path:
        """Raporu oluştur, dosya yolunu döndür"""
        pass