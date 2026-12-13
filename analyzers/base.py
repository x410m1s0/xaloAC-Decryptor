# xaloAC
"""Temel analizör sınıfı - güncellenmiş"""
from abc import ABC, abstractmethod
from pathlib import Path
from typing import List
from models.results import AnalyzerResult
from utils.logger import setup_logger

class BaseAnalyzer(ABC):
    """Tüm analizörler için temel sınıf"""
    
    def __init__(self, file_path: Path):
        self.file_path = file_path
        self.logger = setup_logger(self.__class__.__name__)
    
    @abstractmethod
    def analyze(self) -> AnalyzerResult:
        """Analizi gerçekleştir, AnalyzerResult döndür"""
        pass