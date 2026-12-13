# xaloAC
"""Tarayıcı dosya bulucu"""
import os
from pathlib import Path
from typing import Dict

class BrowserFileFinder:
    FILE_PATTERNS = {
        "login_data": ["Login Data", "Login Data For Account"],
        "cookies": ["Cookies"],
        "web_data": ["Web Data"],
        "history": ["History"],
        "bookmarks": ["Bookmarks"],
        "preferences": ["Preferences"],
    }
    
    def __init__(self, root_path: Path):
        self.root = root_path
        self.found: Dict[str, Path] = {}
    
    def scan(self) -> Dict[str, Path]:
        if self.root.is_file():
            fname = self.root.name
            for category, patterns in self.FILE_PATTERNS.items():
                if fname in patterns:
                    self.found[category] = self.root
                    return self.found
        else:
            for root, dirs, files in os.walk(self.root):
                for fname in files:
                    for category, patterns in self.FILE_PATTERNS.items():
                        if fname in patterns and category not in self.found:
                            self.found[category] = Path(root) / fname
        return self.found