# xaloAC
"""Bookmarks analizörü"""
import time, json
from pathlib import Path
from ..core.registry import AnalyzerRegistry
from ..models.results import AnalyzerResult
from ..models.dto import BookmarkRecord
from .base import BaseAnalyzer

@AnalyzerRegistry.register("bookmarks")
class BookmarksAnalyzer(BaseAnalyzer):
    def analyze(self) -> AnalyzerResult:
        start = time.time()
        records = []
        errors = []
        
        try:
            data = json.loads(self.file_path.read_text(encoding='utf-8'))
            
            def extract(node, folder="Root"):
                if isinstance(node, dict):
                    if node.get('type') == 'url':
                        try:
                            records.append(BookmarkRecord(
                                name=node.get('name', ''),
                                url=node.get('url', ''),
                                folder=folder
                            ))
                        except:
                            pass
                    for k, v in node.items():
                        if isinstance(v, (dict, list)):
                            extract(v, node.get('name', folder))
                elif isinstance(node, list):
                    for item in node:
                        extract(item, folder)
            
            extract(data)
        except json.JSONDecodeError as e:
            errors.append(f"JSON: {e}")
        except Exception as e:
            errors.append(str(e))
        
        return AnalyzerResult(
            category="bookmarks",
            records=records,
            summary={"total": len(records)},
            errors=errors,
            execution_time_ms=(time.time() - start) * 1000
        )