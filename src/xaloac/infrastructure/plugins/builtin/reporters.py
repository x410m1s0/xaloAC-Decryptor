# xaloAC
"""Built-in Reporters - HTML, JSON, CSV, PDF, Markdown"""
from pathlib import Path
from typing import Dict, Any
from datetime import datetime
import json, csv
from ....infrastructure.plugins.sdk import IReporterPlugin, PluginContext

class HTMLReporter(IReporterPlugin):
    name = "html_reporter"
    version = "9.0.0"
    format = "html"
    
    def generate(self, data: Dict[str, Any], output_dir: Path, context: PluginContext) -> Path:
        html = self._build_html(data)
        path = output_dir / f"report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.html"
        path.write_text(html, encoding='utf-8')
        return path
    
    def _build_html(self, data: Dict[str, Any]) -> str:
        return f"<html><body><h1>XALOAC Report</h1><pre>{json.dumps(data, indent=2)}</pre></body></html>"

class JSONReporter(IReporterPlugin):
    name = "json_reporter"
    version = "9.0.0"
    format = "json"
    
    def generate(self, data: Dict[str, Any], output_dir: Path, context: PluginContext) -> Path:
        path = output_dir / f"report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding='utf-8')
        return path

class CSVReporter(IReporterPlugin):
    name = "csv_reporter"
    version = "9.0.0"
    format = "csv"
    
    def generate(self, data: Dict[str, Any], output_dir: Path, context: PluginContext) -> Path:
        path = output_dir / f"report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        with open(path, 'w', newline='', encoding='utf-8-sig') as f:
            writer = csv.writer(f)
            writer.writerow(["Category", "Records", "Details"])
            for category, result in data.items():
                records = result.get("records", [])
                writer.writerow([category, len(records), str(records[:3])])
        return path

class PDFReporter(IReporterPlugin):
    name = "pdf_reporter"
    version = "9.0.0"
    format = "pdf"
    
    def generate(self, data: Dict[str, Any], output_dir: Path, context: PluginContext) -> Path:
        path = output_dir / f"report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
        try:
            from reportlab.lib.pagesizes import A4
            from reportlab.platypus import SimpleDocTemplate, Paragraph
            from reportlab.lib.styles import getSampleStyleSheet
            
            doc = SimpleDocTemplate(str(path), pagesize=A4)
            styles = getSampleStyleSheet()
            story = [Paragraph("XALOAC Forensics Report", styles['Title'])]
            doc.build(story)
        except ImportError:
            path.write_text("PDF requires reportlab: pip install reportlab")
        return path

class MarkdownReporter(IReporterPlugin):
    name = "markdown_reporter"
    version = "9.0.0"
    format = "markdown"
    
    def generate(self, data: Dict[str, Any], output_dir: Path, context: PluginContext) -> Path:
        lines = ["# XALOAC Forensics Report", ""]
        for category, result in data.items():
            lines.append(f"## {category}")
            lines.append(f"Total records: {len(result.get('records', []))}")
            lines.append("")
        
        path = output_dir / f"report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md"
        path.write_text("\n".join(lines), encoding='utf-8')
        return path