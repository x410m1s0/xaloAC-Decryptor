# xaloAC
"""Plugin Marketplace"""
from __future__ import annotations
from dataclasses import dataclass, field
from typing import List, Dict, Optional
from pathlib import Path
import json, hashlib, requests
from datetime import datetime
from ...shared.config import config

@dataclass
class PluginInfo:
    name: str
    version: str
    author: str
    description: str
    category: str
    api_version: str
    download_url: str = ""
    homepage: str = ""
    license: str = "MIT"
    rating: float = 0.0
    downloads: int = 0
    installed: bool = False
    checksum: str = ""
    dependencies: List[str] = field(default_factory=list)
    tags: List[str] = field(default_factory=list)

class PluginMarketplace:
    """Central plugin marketplace"""
    
    REGISTRY_URL = "https://plugins.xaloac.io/api/v1/registry"
    
    def __init__(self):
        self._plugins: Dict[str, PluginInfo] = {}
        self._load_installed()
    
    def _load_installed(self):
        plugins_dir = Path(config.get("plugins.dir", "plugins"))
        if not plugins_dir.exists():
            return
        for manifest_path in plugins_dir.glob("*/manifest.json"):
            try:
                with open(manifest_path) as f:
                    data = json.load(f)
                plugin = PluginInfo(**data)
                plugin.installed = True
                self._plugins[plugin.name] = plugin
            except Exception:
                pass
    
    async def fetch_registry(self) -> List[PluginInfo]:
        try:
            response = requests.get(self.REGISTRY_URL, timeout=10)
            if response.status_code == 200:
                plugins = [PluginInfo(**p) for p in response.json()]
                for p in plugins:
                    if p.name in self._plugins:
                        p.installed = True
                    self._plugins[p.name] = p
                return plugins
        except Exception:
            pass
        return list(self._plugins.values())
    
    async def install(self, plugin_name: str) -> bool:
        plugin = self._plugins.get(plugin_name)
        if not plugin or not plugin.download_url:
            return False
        
        plugins_dir = Path(config.get("plugins.dir", "plugins"))
        plugin_dir = plugins_dir / plugin.name
        plugin_dir.mkdir(parents=True, exist_ok=True)
        
        # Download
        response = requests.get(plugin.download_url)
        if response.status_code != 200:
            return False
        
        # Verify checksum
        if plugin.checksum:
            actual = hashlib.sha256(response.content).hexdigest()
            if actual != plugin.checksum:
                return False
        
        # Save
        plugin_path = plugin_dir / "plugin.py"
        plugin_path.write_bytes(response.content)
        
        # Save manifest
        manifest = plugin.__dict__.copy()
        manifest.pop('installed', None)
        (plugin_dir / "manifest.json").write_text(json.dumps(manifest, indent=2))
        
        plugin.installed = True
        return True
    
    async def uninstall(self, plugin_name: str) -> bool:
        plugin = self._plugins.get(plugin_name)
        if not plugin or not plugin.installed:
            return False
        
        import shutil
        plugin_dir = Path(config.get("plugins.dir", "plugins")) / plugin_name
        if plugin_dir.exists():
            shutil.rmtree(plugin_dir)
        
        plugin.installed = False
        return True
    
    def get_installed(self) -> List[PluginInfo]:
        return [p for p in self._plugins.values() if p.installed]
    
    def search(self, query: str) -> List[PluginInfo]:
        query = query.lower()
        results = []
        for p in self._plugins.values():
            if (query in p.name.lower() or 
                query in p.description.lower() or
                any(query in tag.lower() for tag in p.tags)):
                results.append(p)
        return results