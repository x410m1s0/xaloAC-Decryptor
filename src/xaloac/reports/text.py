# xaloAC
"""Metin raporu"""
from pathlib import Path
from .base import BaseReporter
from .registry import ReporterRegistry
from ..utils.helpers import timestamp

@ReporterRegistry.register
class TextReporter(BaseReporter):
    def generate(self, **kwargs) -> Path:
        report_path = self.output_dir / f"passwords_{timestamp()}.txt"
        
        with open(report_path, 'w', encoding='utf-8') as f:
            f.write("XALOAC Forensics Report\n" + "=" * 50 + "\n\n")
            
            result = kwargs.get("login_data")
            if result:
                records = result.records if hasattr(result, 'records') else result
                f.write("SIFRELER:\n")
                for r in records:
                    url = getattr(r, 'url', '')
                    user = getattr(r, 'username', '')
                    pw = getattr(r, 'password', '')
                    f.write(f"{url} | {user} | {pw}\n")
        
        return report_path