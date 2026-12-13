# xaloAC
"""Bookmarks analizörü - güncellenmiş"""
import time, json
from pathlib import Path
from core.registry import AnalyzerRegistry
from models.results import AnalyzerResult, BookmarkRecord
from analyzers.base import BaseAnalyzer
from utils.logger import setup_logger

logger = setup_logger(__name__)

@AnalyzerRegistry.register("bookmarks")
class BookmarksAnalyzer(BaseAnalyzer):
    def analyze(self) -> AnalyzerResult:
        start = time.time()
        records = []
        errors = []
        
        logger.info(f"Bookmarks: {self.file_path}")
        
        try:
            data = json.loads(self.file_path.read_text(encoding='utf-8'))
            
            def extract(node, folder="Root"):
                if isinstance(node, dict):
                    if node.get('type') == 'url':
                        records.append(BookmarkRecord(
                            name=node.get('name', ''),
                            url=node.get('url', ''),
                            folder=folder
                        ))
                    for k, v in node.items():
                        if isinstance(v, (dict, list)):
                            extract(v, node.get('name', folder))
                elif isinstance(node, list):
                    for item in node:
                        extract(item, folder)
            
            extract(data)
            
        except json.JSONDecodeError as e:
            logger.error(f"JSON hatasi: {e}")
            errors.append(str(e))
        except Exception as e:
            logger.error(f"Bookmarks hatasi: {e}")
            errors.append(str(e))
        
        elapsed = (time.time() - start) * 1000
        
        return AnalyzerResult(
            category="bookmarks",
            records=records,
            summary={"total": len(records)},
            errors=errors,
            execution_time_ms=elapsed
        )