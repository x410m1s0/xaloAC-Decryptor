# xaloAC
"""Built-in Bookmarks Analyzer - DÜZELTİLMİŞ"""
from pathlib import Path
from typing import Dict, Any
import json
from src.xaloac.infrastructure.plugins.sdk import IAnalyzerPlugin, PluginContext

class BookmarksAnalyzer(IAnalyzerPlugin):
    name = "bookmarks_analyzer"
    version = "9.0.0"
    category = "bookmarks"
    
    def analyze(self, file_path: Path, context: PluginContext) -> Dict[str, Any]:
        logger = context.logger
        logger.info(f"[TR] Yer imleri analizi: {file_path}")
        
        results = {"records": [], "summary": {"bookmarks": 0}}
        
        if not file_path.exists():
            return results
        
        try:
            data = json.loads(file_path.read_text(encoding='utf-8'))
            
            def extract(node, folder="Kök"):
                if isinstance(node, dict):
                    if node.get('type') == 'url':
                        results["records"].append({
                            "name": node.get('name', 'İsimsiz'),
                            "url": node.get('url', ''),
                            "folder": folder,
                        })
                        results["summary"]["bookmarks"] += 1
                    for k, v in node.items():
                        if isinstance(v, (dict, list)):
                            extract(v, node.get('name', folder))
                elif isinstance(node, list):
                    for item in node:
                        extract(item, folder)
            
            extract(data)
        except Exception as e:
            logger.error(f"[TR] Yer imleri hatası: {e}")
        
        return results