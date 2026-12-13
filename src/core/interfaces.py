# xaloAC
"""Arayüz tanımları"""
from abc import ABC, abstractmethod
from typing import Protocol, List, Optional, Generic, TypeVar, runtime_checkable
from pathlib import Path
from threading import Lock

T = TypeVar('T')

class ILogger(Protocol):
    def info(self, msg: str): ...
    def error(self, msg: str): ...
    def debug(self, msg: str): ...

class IDecryptor(Protocol):
    def decrypt(self, blob: bytes) -> Optional[str]: ...

class IDatabaseReader(Protocol):
    def __enter__(self): ...
    def __exit__(self, *args): ...

class IAnalyzer(ABC, Generic[T]):
    file_path: Path
    @abstractmethod
    def analyze(self) -> 'AnalyzerResult[T]': ...

class IReporter(ABC):
    output_dir: Path
    @abstractmethod
    def generate(self, **kwargs) -> Path: ...

class IEventBus(ABC):
    @abstractmethod
    def emit(self, event: str, data: any = None): ...
    @abstractmethod
    def subscribe(self, event: str, callback): ...

class IProgressTracker(ABC):
    @abstractmethod
    def update(self, current: int, total: int, msg: str = ""): ...
    @abstractmethod
    def done(self): ...

class IBrowserProvider(ABC):
    @abstractmethod
    def get_local_state_paths(self) -> List[Path]: ...
    @abstractmethod
    def get_profile_paths(self) -> List[Path]: ...