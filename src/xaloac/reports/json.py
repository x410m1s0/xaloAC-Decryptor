# xaloAC
"""JSON raporu"""
import json
from pathlib import Path
from .base import BaseReporter
from .registry import ReporterRegistry
from ..utils.helpers import timestamp

@ReporterRegistry.register
class JSONReporter(BaseReporter):
    def generate(self, **kwargs) -> Path:
        data = {}
        for key, result in kwargs.items():
            records = result.records if hasattr(result, 'records') else result
            if records and hasattr(records[0], 'model_dump'):
                data[key] = [r.model_dump() for r in records]
            elif records and hasattr(records[0], '__dict__'):
                data[key] = [r.__dict__ for r in records]
            else:
                data[key] = records
        
        report_path = self.output_dir / f"report_{timestamp()}.json"
        report_path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding='utf-8')
        return report_path