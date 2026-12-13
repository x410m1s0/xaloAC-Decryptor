# xaloAC
"""HTML raporu - Jinja2 ile"""
from pathlib import Path
from typing import List, Dict, Any
from jinja2 import Environment, FileSystemLoader
from reports.base import BaseReporter
from utils.logger import setup_logger
from utils.helpers import timestamp, build_table_rows

logger = setup_logger(__name__)

class HTMLReporter(BaseReporter):
    def __init__(self, output_dir: Path):
        super().__init__(output_dir)
        template_dir = Path(__file__).parent / "templates"
        self.env = Environment(loader=FileSystemLoader(str(template_dir)))
    
    def _to_dict_list(self, records: List) -> List[Dict]:
        """Dataclass listesini dict listesine çevir"""
        if not records:
            return []
        if hasattr(records[0], '__dataclass_fields__'):
            return [{k: str(v) for k, v in r.__dict__.items()} for r in records]
        if isinstance(records[0], dict):
            return records
        return []
    
    def generate(self, **kwargs) -> Path:
        logger.info("HTML raporu olusturuluyor...")
        
        summary = []
        sections = []
        
        table_configs = [
            ("Sifreler", ["login_data"], ["URL", "Kullanici", "Sifre"], ["url", "username", "password"]),
            ("Cookie'ler", ["cookies"], ["Domain", "Isim", "Deger", "Secure"], ["domain", "name", "value", "secure"]),
            ("Kredi Kartlari", ["cards"], ["Isim", "Numara", "SKT"], ["name", "number", "expiry"]),
            ("Gecmis", ["history"], ["URL", "Baslik", "Ziyaret"], ["url", "title", "visit_count"]),
            ("Bookmarklar", ["bookmarks"], ["Isim", "URL", "Klasor"], ["name", "url", "folder"]),
            ("Autofill", ["autofill"], ["Alan", "Deger"], ["field_name", "value"]),
        ]
        
        for title, keys, headers, columns in table_configs:
            data = []
            for key in keys:
                records = kwargs.get(key, [])
                if hasattr(records, 'records'):
                    records = records.records
                data.extend(self._to_dict_list(records))
            
            if data:
                summary.append({"label": title, "count": len(data)})
                sections.append({
                    "title": f"{title} ({len(data)})",
                    "headers": headers,
                    "rows": build_table_rows(data, columns)
                })
        
        template = self.env.get_template("report.html")
        html = template.render(
            timestamp=kwargs.get("timestamp", ""),
            summary=summary,
            sections=sections
        )
        
        report_path = self.output_dir / f"report_{timestamp()}.html"
        report_path.write_text(html, encoding='utf-8')
        
        logger.info(f"HTML: {report_path}")
        return report_path