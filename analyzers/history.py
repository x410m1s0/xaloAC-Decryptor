# xaloAC
"""History analizörü - güncellenmiş"""
import time
from pathlib import Path
from core.registry import AnalyzerRegistry
from core.database import DatabaseReader
from models.results import AnalyzerResult, HistoryRecord
from analyzers.base import BaseAnalyzer
from utils.logger import setup_logger

logger = setup_logger(__name__)

@AnalyzerRegistry.register("history")
class HistoryAnalyzer(BaseAnalyzer):
    def analyze(self) -> AnalyzerResult:
        start = time.time()
        records = []
        errors = []
        
        logger.info(f"History: {self.file_path}")
        
        try:
            with DatabaseReader(self.file_path) as c:
                c.execute("SELECT url, title, visit_count FROM urls ORDER BY visit_count DESC LIMIT 200")
                records = [
                    HistoryRecord(url=url or "", title=title or "", visit_count=count)
                    for url, title, count in c.fetchall()
                ]
        except Exception as e:
            logger.error(f"History hatasi: {e}")
            errors.append(str(e))
        
        elapsed = (time.time() - start) * 1000
        
        return AnalyzerResult(
            category="history",
            records=records,
            summary={"total": len(records)},
            errors=errors,
            execution_time_ms=elapsed
        )