# xaloAC
"""Base analyzer - v9.1"""
from __future__ import annotations
from abc import ABC, abstractmethod
from pathlib import Path
from ..models.results import AnalysisResult

class BaseAnalyzer(ABC):
    """All analyzers must return AnalysisResult."""
    
    category: str = ""
    
    def __init__(self, file_path: Path, decrypt_engine=None):
        self.file_path = file_path
        self.decrypt = decrypt_engine
    
    @abstractmethod
    def analyze(self) -> AnalysisResult:
        """Run analysis. Must return AnalysisResult with records and summary."""
        ...