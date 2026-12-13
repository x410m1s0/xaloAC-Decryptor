# xaloAC
"""HTML raporu"""
from pathlib import Path
from jinja2 import Environment, FileSystemLoader
from .base import BaseReporter
from .registry import ReporterRegistry
from ..utils.helpers import timestamp, build_table_rows

@ReporterRegistry.register
class HTMLReporter(BaseReporter):
    def __init__(self, output_dir: Path):
        super().__init__(output_dir)
        template_dir = Path(__file__).parent / "templates"
        self.env = Environment(loader=FileSystemLoader(str(template_dir)))
    
    def generate(self, **kwargs) -> Path:
        sections = []
        summary = []
        
        configs = [
            ("Şifreler", "login_data", ["URL", "Kullanıcı", "Şifre"], ["url", "username", "password"]),
            ("Cookie'ler", "cookies", ["Domain", "İsim", "Değer", "Secure"], ["domain", "name", "value", "secure"]),
            ("Kartlar", "web_data", ["İsim", "Numara", "SKT"], ["name", "number", "expiry"]),
            ("Geçmiş", "history", ["URL", "Başlık", "Ziyaret"], ["url", "title", "visit_count"]),
            ("Bookmark", "bookmarks", ["İsim", "URL", "Klasör"], ["name", "url", "folder"]),
        ]
        
        for title, key, headers, cols in configs:
            result = kwargs.get(key)
            if result is None:
                continue
            records = result.records if hasattr(result, 'records') else result
            if not records:
                continue
            
            data = []
            for r in records:
                if hasattr(r, 'model_dump'):
                    data.append(r.model_dump())
                elif hasattr(r, '__dict__'):
                    data.append({k: str(v) for k, v in r.__dict__.items()})
                elif isinstance(r, dict):
                    data.append(r)
            
            summary.append({"label": title, "count": len(data)})
            sections.append({
                "title": f"{title} ({len(data)})",
                "headers": headers,
                "rows": build_table_rows(data, cols)
            })
        
        template = self.env.get_template("report.html")
        html = template.render(timestamp=timestamp(), summary=summary, sections=sections)
        
        report_path = self.output_dir / f"report_{timestamp()}.html"
        report_path.write_text(html, encoding='utf-8')
        return report_path