# xaloAC
"""Tarayıcı dosyası bulucu"""
import os
from pathlib import Path
from typing import Dict
from utils.logger import setup_logger
from utils.constants import FILE_PATTERNS, PROFILE_PATTERNS

logger = setup_logger(__name__)

class BrowserFileFinder:
    def __init__(self, root_path: Path):
        self.root = root_path
        self.found: Dict[str, Path] = {}
    
    def scan(self) -> Dict[str, Path]:
        logger.info(f"Taranıyor: {self.root}")
        
        if self.root.is_file():
            fname = self.root.name
            for category, patterns in FILE_PATTERNS.items():
                if fname in patterns:
                    self.found[category] = self.root
                    logger.info(f"Bulundu ({category}): {fname}")
                    return self.found
            logger.warning(f"Bilinmeyen dosya: {fname}")
        else:
            for root, dirs, files in os.walk(self.root):
                for fname in files:
                    for category, patterns in FILE_PATTERNS.items():
                        if fname in patterns and category not in self.found:
                            fp = Path(root) / fname
                            self.found[category] = fp
                            logger.info(f"Bulundu ({category}): {fp}")
        
        return self.found