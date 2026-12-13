# xaloAC
"""Built-in Web Data Analyzer - DÜZELTİLMİŞ"""
from pathlib import Path
from typing import Dict, Any
from src.xaloac.infrastructure.plugins.sdk import IAnalyzerPlugin, PluginContext

class WebDataAnalyzer(IAnalyzerPlugin):
    name = "webdata_analyzer"
    version = "9.0.0"
    category = "web_data"
    
    def analyze(self, file_path: Path, context: PluginContext) -> Dict[str, Any]:
        logger = context.logger
        logger.info(f"[TR] Web Data analizi: {file_path}")
        
        results = {"records": [], "summary": {"cards": 0, "autofill": 0}}
        
        if not file_path.exists():
            return results
        
        try:
            import sqlite3, shutil
            from tempfile import gettempdir
            
            temp_db = Path(gettempdir()) / f"xaloac_webdata_{id(self)}.db"
            shutil.copy2(file_path, temp_db)
            
            conn = sqlite3.connect(str(temp_db))
            c = conn.cursor()
            
            try:
                try:
                    c.execute("SELECT name_on_card, expiration_month, expiration_year FROM credit_cards")
                    for name, mo, yr in c.fetchall():
                        results["records"].append({
                            "name": name or "Bilinmiyor",
                            "expiry": f"{mo}/{yr}",
                            "type": "credit_card",
                        })
                        results["summary"]["cards"] += 1
                except:
                    pass
                
                try:
                    c.execute("SELECT name, value FROM autofill LIMIT 200")
                    for name, val in c.fetchall():
                        results["records"].append({
                            "name": name or "",
                            "value": val or "",
                            "type": "autofill",
                        })
                        results["summary"]["autofill"] += 1
                except:
                    pass
            finally:
                conn.close()
                try:
                    temp_db.unlink()
                except:
                    pass
        except Exception as e:
            logger.error(f"[TR] Web Data hatası: {e}")
        
        return results