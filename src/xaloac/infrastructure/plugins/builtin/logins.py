# xaloAC
"""Built-in Login Data Analyzer - DÜZELTİLMİŞ import"""
from pathlib import Path
from typing import Dict, Any

# Doğru import yolu
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))))

from src.xaloac.infrastructure.plugins.sdk import IAnalyzerPlugin, PluginContext

class LoginDataAnalyzer(IAnalyzerPlugin):
    name = "login_data_analyzer"
    version = "9.0.0"
    category = "login_data"
    
    def analyze(self, file_path: Path, context: PluginContext) -> Dict[str, Any]:
        logger = context.logger
        logger.info(f"[TR] Login Data analizi: {file_path}")
        
        results = {"records": [], "summary": {"total": 0, "cracked": 0}}
        
        if not file_path.exists():
            logger.error(f"[TR] Dosya bulunamadı: {file_path}")
            return results
        
        try:
            import sqlite3, shutil
            from tempfile import gettempdir
            
            temp_db = Path(gettempdir()) / f"xaloac_login_{id(self)}.db"
            shutil.copy2(file_path, temp_db)
            
            conn = sqlite3.connect(str(temp_db))
            c = conn.cursor()
            
            try:
                c.execute("SELECT origin_url, username_value, password_value FROM logins")
                rows = c.fetchall()
                results["summary"]["total"] = len(rows)
                
                for url, user, pw in rows:
                    if pw and user:
                        results["records"].append({
                            "url": url or "",
                            "username": user,
                            "password": "[ENCRYPTED]",
                        })
                        results["summary"]["cracked"] += 1
            finally:
                conn.close()
                try:
                    temp_db.unlink()
                except:
                    pass
                    
        except Exception as e:
            logger.error(f"[TR] Login Data hatası: {e}")
        
        return results