# xaloAC
"""Plugin Loader - Türk geliştiriciler için genişletilebilir"""
from __future__ import annotations
from typing import Dict, List, Type, Any
from pathlib import Path
import importlib, pkgutil, json, sys
from ...shared.config import config
from ...domain.events.domain_events import PluginLoaded, PluginError

class PluginLoader:
    """Eklenti yükleyici - Auto-discovery + Marketplace"""
    
    def __init__(self, event_bus=None, logger=None):
        self._analyzers: Dict[str, Any] = {}
        self._reporters: Dict[str, Any] = {}
        self._event_bus = event_bus
        self._logger = logger
        self._load_builtin()
        self._load_external()
    
    def _load_builtin(self):
        """Yerleşik eklentileri yükle"""
        builtin_path = "xaloac.infrastructure.plugins.builtin"
        try:
            package = importlib.import_module(builtin_path)
            for _, module_name, _ in pkgutil.iter_modules(package.__path__):
                importlib.import_module(f"{builtin_path}.{module_name}")
        except Exception as e:
            if self._logger:
                self._logger.error(f"Yerleşik eklenti yükleme hatası: {e}")
    
    def _load_external(self):
        """Harici eklentileri yükle (plugins/ klasörü)"""
        plugins_dir = Path(config.get("plugins_dir", "plugins"))
        if not plugins_dir.exists():
            return
        
        for plugin_dir in plugins_dir.iterdir():
            if not plugin_dir.is_dir():
                continue
            
            manifest = plugin_dir / "manifest.json"
            if not manifest.exists():
                continue
            
            try:
                with open(manifest, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                
                plugin_file = plugin_dir / "plugin.py"
                if plugin_file.exists():
                    sys.path.insert(0, str(plugin_dir))
                    spec = importlib.util.spec_from_file_location(
                        data["name"], str(plugin_file)
                    )
                    module = importlib.util.module_from_spec(spec)
                    spec.loader.exec_module(module)
                    
                    # Register analyzers
                    for analyzer_name in data.get("entry_points", {}).get("analyzers", []):
                        analyzer_cls = getattr(module, analyzer_name, None)
                        if analyzer_cls:
                            self._analyzers[analyzer_cls.category] = analyzer_cls
                            if self._event_bus:
                                self._event_bus.publish(PluginLoaded(
                                    plugin_name=data["name"],
                                    version=data["version"]
                                ))
                    
                    if self._logger:
                        self._logger.info(f"Eklenti yüklendi: {data['name']} v{data['version']}")
                        
            except Exception as e:
                if self._logger:
                    self._logger.error(f"Eklenti yükleme hatası ({plugin_dir.name}): {e}")
                if self._event_bus:
                    self._event_bus.publish(PluginError(
                        plugin_name=plugin_dir.name,
                        error=str(e)
                    ))
    
    def load_analyzers(self) -> Dict[str, Any]:
        """Tüm analizörleri döndür"""
        return self._analyzers
    
    def load_reporters(self) -> Dict[str, Any]:
        """Tüm raporlayıcıları döndür"""
        return self._reporters
    
    def register_analyzer(self, category: str, analyzer_cls: Type):
        """Manuel analizör kaydı"""
        self._analyzers[category] = analyzer_cls
    
    def register_reporter(self, format: str, reporter_cls: Type):
        """Manuel raporlayıcı kaydı"""
        self._reporters[format] = reporter_cls
    
    def list_plugins(self) -> List[Dict]:
        """Yüklü tüm eklentileri listele"""
        plugins = []
        for category, cls in self._analyzers.items():
            plugins.append({
                "type": "analyzer",
                "category": category,
                "name": getattr(cls, 'name', cls.__name__),
                "version": getattr(cls, 'version', 'unknown'),
            })
        for fmt, cls in self._reporters.items():
            plugins.append({
                "type": "reporter",
                "format": fmt,
                "name": getattr(cls, 'name', cls.__name__),
                "version": getattr(cls, 'version', 'unknown'),
            })
        return plugins