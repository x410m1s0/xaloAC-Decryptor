# xaloAC
"""Arayüz tanımları (Protocol/ABC)"""
from abc import ABC, abstractmethod
from typing import Protocol, List, Any, Dict, Optional, runtime_checkable
from pathlib import Path

@runtime_checkable
class IAnalyzer(Protocol):
    """Analizör arayüzü"""
    file_path: Path
    
    def analyze(self) -> Any: ...
    def get_summary(self) -> Dict[str, int]: ...

@runtime_checkable
class IDecryptor(Protocol):
    """Şifre çözücü arayüzü"""
    def decrypt(self, encrypted_blob: bytes) -> Optional[str]: ...

@runtime_checkable
class IReporter(Protocol):
    """Raporlayıcı arayüzü"""
    output_dir: Path
    def generate(self, **kwargs) -> Path: ...

class IEventBus(ABC):
    """Event bus arayüzü"""
    @abstractmethod
    def emit(self, event_name: str, data: Any = None): ...
    @abstractmethod
    def on(self, event_name: str, callback): ...

class IProgressTracker(ABC):
    """İlerleme takipçisi"""
    @abstractmethod
    def update(self, current: int, total: int, message: str = ""): ...
    @abstractmethod
    def done(self): ...