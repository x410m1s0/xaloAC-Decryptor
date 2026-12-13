# xaloAC
"""Built-in History Analyzer - DÜZELTİLMİŞ"""
from pathlib import Path
from typing import Dict, Any
from src.xaloac.infrastructure.plugins.sdk import IAnalyzerPlugin, PluginContext

class HistoryAnalyzer(IAnalyzerPlugin):
    name = "history_analyzer"
    version = "9.0.0"
    category = "history"
    
    def analyze(self, file_path: Path, context: PluginContext) -> Dict[str, Any]:
        logger = context.logger
        logger.info(f"[TR] Geçmiş analizi: {file_path}")
        
        results = {"records": [], "summary": {"urls": 0}}
        
        if not file_path.exists():
            return results
        
        try:
            import sqlite3, shutil
            from tempfile import gettempdir
            
            temp_db = Path(gettempdir()) / f"xaloac_history_{id(self)}.db"
            shutil.copy2(file_path, temp_db)
            
            conn = sqlite3.connect(str(temp_db))
            c = conn.cursor()
            
            try:
                c.execute("SELECT url, title, visit_count FROM urls ORDER BY visit_count DESC LIMIT 200")
                for url, title, count in c.fetchall():
                    results["records"].append({
                        "url": url or "",
                        "title": title or "",
                        "visit_count": count or 0,
                    })
                    results["summary"]["urls"] += 1
            finally:
                conn.close()
                try:
                    temp_db.unlink()
                except:
                    pass
        except Exception as e:
            logger.error(f"[TR] Geçmiş hatası: {e}")
        
        return results