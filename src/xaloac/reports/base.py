# xaloAC
"""Temel rapor sınıfı"""
from abc import ABC, abstractmethod
from pathlib import Path

class BaseReporter(ABC):
    def __init__(self, output_dir: Path):
        self.output_dir = output_dir
        self.output_dir.mkdir(parents=True, exist_ok=True)
    
    @abstractmethod
    def generate(self, **kwargs) -> Path: ...