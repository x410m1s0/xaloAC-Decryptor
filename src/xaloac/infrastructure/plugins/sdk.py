# xaloAC
"""Plugin SDK for external developers - Türkçe dokümantasyonlu"""
from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional, Set
from dataclasses import dataclass, field
from pathlib import Path
from enum import StrEnum

class PluginPermission(StrEnum):
    """Eklenti izinleri"""
    READ_FILES = "read_files"
    WRITE_FILES = "write_files"
    NETWORK = "network"
    EXECUTE = "execute"
    DATABASE = "database"

@dataclass
class PluginManifest:
    """Eklenti manifest dosyası"""
    name: str
    version: str
    author: str
    description: str
    category: str
    api_version: str = "9.0"
    license: str = "MIT"
    permissions: Set[PluginPermission] = field(default_factory=lambda: {PluginPermission.READ_FILES})
    dependencies: List[str] = field(default_factory=list)
    min_xaloac_version: str = "9.0.0"
    max_xaloac_version: str = "9.99.99"
    homepage: str = ""
    repository: str = ""
    tags: List[str] = field(default_factory=list)
    icon: str = ""
    screenshots: List[str] = field(default_factory=list)

@dataclass
class PluginContext:
    """Eklentiye sağlanan bağlam"""
    config: Dict[str, Any]
    logger: Any
    event_bus: Any
    data_dir: Path
    plugin_dir: Path
    sdk_version: str = "9.0.0"

class IAnalyzerPlugin(ABC):
    """Analizör eklentisi arayüzü"""
    
    @property
    @abstractmethod
    def manifest(self) -> PluginManifest:
        """Eklenti bilgilerini döndür"""
        ...
    
    @abstractmethod
    def analyze(self, file_path: Path, context: PluginContext) -> Dict[str, Any]:
        """
        Analiz yap.
        
        Args:
            file_path: Analiz edilecek dosya yolu
            context: Plugin context (logger, config, vb.)
        
        Returns:
            {
                "records": [...],
                "summary": {"total": 0},
                "errors": []
            }
        """
        ...

class IReporterPlugin(ABC):
    """Raporlayıcı eklentisi arayüzü"""
    
    @property
    @abstractmethod
    def manifest(self) -> PluginManifest:
        """Eklenti bilgilerini döndür"""
        ...
    
    @abstractmethod
    def generate(self, data: Dict[str, Any], output_dir: Path, 
                 context: PluginContext) -> Path:
        """
        Rapor oluştur.
        
        Args:
            data: Analiz sonuçları
            output_dir: Çıktı dizini
            context: Plugin context
        
        Returns:
            Oluşturulan rapor dosyasının yolu
        """
        ...

class PluginSDK:
    """Eklenti geliştirme SDK'sı"""
    
    def __init__(self):
        self._analyzers: Dict[str, IAnalyzerPlugin] = {}
        self._reporters: Dict[str, IReporterPlugin] = {}
    
    def register_analyzer(self, plugin: IAnalyzerPlugin):
        """Analizör kaydet"""
        manifest = plugin.manifest
        self._analyzers[manifest.name] = plugin
    
    def register_reporter(self, plugin: IReporterPlugin):
        """Raporlayıcı kaydet"""
        manifest = plugin.manifest
        self._reporters[manifest.name] = plugin
    
    def get_analyzer(self, name: str) -> Optional[IAnalyzerPlugin]:
        return self._analyzers.get(name)
    
    def get_reporter(self, name: str) -> Optional[IReporterPlugin]:
        return self._reporters.get(name)
    
    def list_analyzers(self) -> List[PluginManifest]:
        return [p.manifest for p in self._analyzers.values()]
    
    def list_reporters(self) -> List[PluginManifest]:
        return [p.manifest for p in self._reporters.values()]
    
    def validate_manifest(self, manifest: Dict[str, Any]) -> bool:
        """Manifest doğrulama"""
        required = ["name", "version", "author", "description", "category"]
        return all(k in manifest for k in required)