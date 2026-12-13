# xaloAC
"""Markdown raporu - Tam sürüm"""
from pathlib import Path
from typing import List, Any
from .base import BaseReporter
from .registry import ReporterRegistry
from ..utils.helpers import timestamp

@ReporterRegistry.register
class MarkdownReporter(BaseReporter):
    def generate(self, **kwargs) -> Path:
        lines = [
            "# XALOAC Forensics Report",
            "",
            f"**Generated:** {timestamp()}",
            f"**Author:** x410m1s0",
            f"**Version:** 8.0",
            "",
            "---",
            "",
            "## Summary",
            "",
        ]
        
        table_configs = [
            ("login_data", "Passwords", ["URL", "Username", "Password"], 
             lambda r: f"| {r.url} | {r.username} | `{r.password}` |"),
            ("cookies", "Cookies", ["Domain", "Name", "Value", "Secure"],
             lambda r: f"| {r.domain} | {r.name} | {r.value[:50]} | {'✓' if r.secure else '✗'} |"),
            ("web_data", "Credit Cards", ["Name", "Number", "Expiry"],
             lambda r: f"| {r.name} | `{r.number}` | {r.expiry} |"),
            ("history", "History", ["URL", "Title", "Visits"],
             lambda r: f"| {r.url[:60]} | {r.title[:40]} | {r.visit_count} |"),
            ("bookmarks", "Bookmarks", ["Name", "URL", "Folder"],
             lambda r: f"| {r.name[:30]} | {r.url[:50]} | {r.folder} |"),
        ]
        
        for key, title, headers, row_func in table_configs:
            result = kwargs.get(key)
            if result is None:
                continue
            
            records = result.records if hasattr(result, 'records') else result
            if not records:
                continue
            
            lines.append(f"## {title} ({len(records)})")
            lines.append("")
            lines.append("| " + " | ".join(headers) + " |")
            lines.append("|" + "|".join(["-----"] * len(headers)) + "|")
            
            for r in records[:50]:
                lines.append(row_func(r))
            
            lines.append("")
        
        report_path = self.output_dir / f"report_{timestamp()}.md"
        report_path.write_text("\n".join(lines), encoding='utf-8')
        return report_path