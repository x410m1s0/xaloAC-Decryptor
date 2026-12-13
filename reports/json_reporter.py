# xaloAC
"""JSON raporu"""
import json
from pathlib import Path
from typing import Any
from reports.base import BaseReporter
from utils.logger import setup_logger
from utils.helpers import timestamp

logger = setup_logger(__name__)

class JSONReporter(BaseReporter):
    def generate(self, **kwargs) -> Path:
        logger.info("JSON raporu olusturuluyor...")
        
        # Dataclass'ları dict'e çevir
        serializable = {}
        for key, value in kwargs.items():
            if hasattr(value, '__dataclass_fields__'):
                serializable[key] = value.__dict__
            elif isinstance(value, list) and value and hasattr(value[0], '__dataclass_fields__'):
                serializable[key] = [v.__dict__ for v in value]
            else:
                serializable[key] = value
        
        report_path = self.output_dir / f"report_{timestamp()}.json"
        report_path.write_text(json.dumps(serializable, indent=2, ensure_ascii=False), encoding='utf-8')
        
        logger.info(f"JSON: {report_path}")
        return report_path