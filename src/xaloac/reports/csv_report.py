# xaloAC
"""CSV raporu - Tam sürüm"""
import csv
from pathlib import Path
from typing import List, Any, Dict
from .base import BaseReporter
from .registry import ReporterRegistry
from ..utils.helpers import timestamp

@ReporterRegistry.register
class CSVReporter(BaseReporter):
    def generate(self, **kwargs) -> Path:
        report_dir = self.output_dir / f"csv_{timestamp()}"
        report_dir.mkdir(exist_ok=True)
        paths = []
        
        csv_configs: Dict[str, tuple] = {
            "login_data": ("passwords.csv", ["URL", "Username", "Password"],
                          lambda r: [r.url, r.username, r.password]),
            "cookies": ("cookies.csv", ["Domain", "Name", "Value", "Secure", "HttpOnly"],
                       lambda r: [r.domain, r.name, r.value[:100], str(r.secure), str(r.httponly)]),
            "web_data": ("cards.csv", ["Name", "Number", "Expiry"],
                        lambda r: [r.name, r.number, r.expiry]),
            "history": ("history.csv", ["URL", "Title", "Visits"],
                       lambda r: [r.url, r.title, str(r.visit_count)]),
            "bookmarks": ("bookmarks.csv", ["Name", "URL", "Folder"],
                         lambda r: [r.name, r.url, r.folder]),
        }
        
        for key, (filename, headers, row_func) in csv_configs.items():
            result = kwargs.get(key)
            if result is None:
                continue
            
            records = result.records if hasattr(result, 'records') else result
            if not records:
                continue
            
            filepath = report_dir / filename
            with open(filepath, 'w', newline='', encoding='utf-8-sig') as f:
                writer = csv.writer(f)
                writer.writerow(headers)
                for r in records:
                    writer.writerow(row_func(r))
            
            paths.append(filepath)
        
        return report_dir if len(paths) > 1 else (paths[0] if paths else self.output_dir)