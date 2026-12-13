# xaloAC
"""Metin raporu"""
from pathlib import Path
from typing import List
from reports.base import BaseReporter
from utils.logger import setup_logger
from utils.helpers import timestamp

logger = setup_logger(__name__)

class TextReporter(BaseReporter):
    def generate(self, **kwargs) -> Path:
        logger.info("Metin raporu olusturuluyor...")
        
        report_path = self.output_dir / f"passwords_{timestamp()}.txt"
        
        with open(report_path, 'w', encoding='utf-8') as f:
            f.write("XALOAC Forensics Report\n")
            f.write("=" * 50 + "\n\n")
            
            for key in ["login_data", "passwords"]:
                passwords = kwargs.get(key, [])
                if passwords:
                    f.write("SIFRELER:\n")
                    for p in passwords:
                        if hasattr(p, 'url'):
                            f.write(f"{p.url} | {p.username} | {p.password}\n")
                        elif isinstance(p, dict):
                            f.write(f"{p.get('url','')} | {p.get('user','')} | {p.get('pass','')}\n")
                    f.write("\n")
                    break
            
            for key in ["cookies"]:
                cookies = kwargs.get(key, [])
                if cookies:
                    f.write("COOKIE'LER:\n")
                    for c in cookies:
                        if hasattr(c, 'domain'):
                            f.write(f"{c.domain} | {c.name} | {c.value}\n")
                        elif isinstance(c, dict):
                            f.write(f"{c.get('domain','')} | {c.get('name','')} | {c.get('value','')}\n")
                    break
        
        logger.info(f"Text: {report_path}")
        return report_path