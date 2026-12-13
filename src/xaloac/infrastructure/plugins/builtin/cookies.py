# xaloAC
"""Built-in Cookies Analyzer - DÜZELTİLMİŞ"""
from pathlib import Path
from typing import Dict, Any
from src.xaloac.infrastructure.plugins.sdk import IAnalyzerPlugin, PluginContext

class CookiesAnalyzer(IAnalyzerPlugin):
    name = "cookies_analyzer"
    version = "9.0.0"
    category = "cookies"
    
    def analyze(self, file_path: Path, context: PluginContext) -> Dict[str, Any]:
        logger = context.logger
        logger.info(f"[TR] Cookies analizi: {file_path}")
        
        results = {"records": [], "summary": {"total": 0}}
        
        if not file_path.exists():
            return results
        
        try:
            import sqlite3, shutil
            from tempfile import gettempdir
            
            temp_db = Path(gettempdir()) / f"xaloac_cookies_{id(self)}.db"
            shutil.copy2(file_path, temp_db)
            
            conn = sqlite3.connect(str(temp_db))
            c = conn.cursor()
            
            try:
                c.execute("""
                    SELECT host_key, name, encrypted_value, is_secure, is_httponly
                    FROM cookies ORDER BY creation_utc DESC LIMIT 200
                """)
                rows = c.fetchall()
                results["summary"]["total"] = len(rows)
                
                for host, name, val, sec, http in rows:
                    results["records"].append({
                        "domain": host,
                        "name": name,
                        "value": "[ENCRYPTED]",
                        "secure": bool(sec),
                        "httponly": bool(http),
                    })
            finally:
                conn.close()
                try:
                    temp_db.unlink()
                except:
                    pass
        except Exception as e:
            logger.error(f"[TR] Cookies hatası: {e}")
        
        return results