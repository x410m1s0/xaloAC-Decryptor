# xaloAC
"""Analyzer Manager - v9.1 Auto-Discovery"""
from __future__ import annotations
from pathlib import Path
from typing import Dict, Any
from .registry import AnalyzerRegistry
from ..utils.logger import setup_logger

logger = setup_logger(__name__)

class AnalyzerManager:
    """Manages analyzer execution. Uses auto-discovery - no manual registration."""
    
    # Categories that need a decrypt engine
    NEEDS_DECRYPT = {'login_data', 'cookies', 'web_data'}
    
    def __init__(self, found_files: Dict[str, Path], decrypt_engine=None):
        self._files = found_files
        self._decrypt = decrypt_engine
        self._results: Dict[str, Any] = {}
    
    def run_all(self) -> Dict[str, Any]:
        """Run all applicable analyzers on found files."""
        AnalyzerRegistry.discover()
        
        for category, file_path in self._files.items():
            analyzer_class = AnalyzerRegistry.get(category)
            
            if analyzer_class is None:
                logger.warning(f"No analyzer found for: {category}")
                continue
            
            try:
                if category in self.NEEDS_DECRYPT and self._decrypt:
                    analyzer = analyzer_class(file_path, self._decrypt)
                else:
                    analyzer = analyzer_class(file_path)
                
                result = analyzer.analyze()
                self._results[category] = result
                logger.info(f"Analysis complete: {category} ({result.summary})")
                
            except Exception as e:
                logger.error(f"Analyzer failed ({category}): {e}")
        
        return self._results
    
    def get_summary(self) -> Dict[str, int]:
        return {
            category: len(result.records) if hasattr(result, 'records') else 0
            for category, result in self._results.items()
        }