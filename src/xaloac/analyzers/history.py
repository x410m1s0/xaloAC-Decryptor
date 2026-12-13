# xaloAC
"""History analizörü"""
import time
from pathlib import Path
from ..core.registry import AnalyzerRegistry
from ..core.database import DatabaseReader
from ..models.results import AnalyzerResult
from ..models.dto import HistoryRecord
from .base import BaseAnalyzer

@AnalyzerRegistry.register("history")
class HistoryAnalyzer(BaseAnalyzer):
    def analyze(self) -> AnalyzerResult:
        start = time.time()
        records = []
        errors = []
        
        try:
            with DatabaseReader(self.file_path) as c:
                c.execute("SELECT url, title, visit_count FROM urls ORDER BY visit_count DESC LIMIT 200")
                for url, title, count in c.fetchall():
                    try:
                        records.append(HistoryRecord(url=url or "", title=title or "", visit_count=count or 0))
                    except:
                        pass
        except Exception as e:
            errors.append(str(e))
        
        return AnalyzerResult(
            category="history",
            records=records,
            summary={"total": len(records)},
            errors=errors,
            execution_time_ms=(time.time() - start) * 1000
        )