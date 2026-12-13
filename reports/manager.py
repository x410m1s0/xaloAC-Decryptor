# xaloAC
"""Rapor yöneticisi - tüm raporları merkezi yönetir"""
from pathlib import Path
from typing import List, Type
from reports.base import BaseReporter
from reports.html_reporter import HTMLReporter
from reports.text_reporter import TextReporter
from reports.json_reporter import JSONReporter
from utils.logger import setup_logger

logger = setup_logger(__name__)

class ReporterManager:
    """Tüm rapor tiplerini yönetir"""
    
    _registry: List[Type[BaseReporter]] = [
        TextReporter,
        JSONReporter,
        HTMLReporter,
    ]
    
    def __init__(self, output_dir: Path):
        self.output_dir = output_dir
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.generated_files: List[Path] = []
    
    def generate_all(self, **kwargs) -> List[Path]:
        """Tüm kayıtlı raporlayıcıları çalıştır"""
        logger.info(f"Raporlar olusturuluyor ({len(self._registry)} tip)...")
        
        for reporter_class in self._registry:
            try:
                reporter = reporter_class(self.output_dir)
                path = reporter.generate(**kwargs)
                self.generated_files.append(path)
                logger.info(f"Rapor: {reporter_class.__name__} -> {path}")
            except Exception as e:
                logger.error(f"Rapor hatasi ({reporter_class.__name__}): {e}")
        
        return self.generated_files
    
    @classmethod
    def register(cls, reporter_class: Type[BaseReporter]):
        """Yeni bir rapor tipi ekle"""
        if reporter_class not in cls._registry:
            cls._registry.append(reporter_class)