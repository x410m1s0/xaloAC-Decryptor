# xaloAC
"""BrowserProvider - Yeni tarayıcı eklemek için"""
from abc import ABC, abstractmethod
from pathlib import Path
from typing import List

class IBrowserProvider(ABC):
    @abstractmethod
    def get_local_state_paths(self) -> List[Path]: ...
    @abstractmethod
    def get_profile_paths(self) -> List[Path]: ...
    @property
    @abstractmethod
    def name(self) -> str: ...

class ChromeProvider(IBrowserProvider):
    name = "Chrome"
    
    def get_local_state_paths(self) -> List[Path]:
        return [
            Path.home() / "AppData/Local/Google/Chrome/User Data/Local State"
        ]
    
    def get_profile_paths(self) -> List[Path]:
        base = Path.home() / "AppData/Local/Google/Chrome/User Data"
        return [base / p for p in ["Default", "Profile 1", "Profile 2"] if (base / p).exists()]

class EdgeProvider(IBrowserProvider):
    name = "Edge"
    
    def get_local_state_paths(self) -> List[Path]:
        return [
            Path.home() / "AppData/Local/Microsoft/Edge/User Data/Local State"
        ]
    
    def get_profile_paths(self) -> List[Path]:
        base = Path.home() / "AppData/Local/Microsoft/Edge/User Data"
        return [base / p for p in ["Default", "Profile 1", "Profile 2"] if (base / p).exists()]

class BraveProvider(IBrowserProvider):
    name = "Brave"
    
    def get_local_state_paths(self) -> List[Path]:
        return [
            Path.home() / "AppData/Local/BraveSoftware/Brave-Browser/User Data/Local State"
        ]
    
    def get_profile_paths(self) -> List[Path]:
        base = Path.home() / "AppData/Local/BraveSoftware/Brave-Browser/User Data"
        return [base / p for p in ["Default", "Profile 1"] if (base / p).exists()]

class BrowserProviderRegistry:
    _providers: List[IBrowserProvider] = [
        ChromeProvider(),
        EdgeProvider(),
        BraveProvider(),
    ]
    
    @classmethod
    def register(cls, provider: IBrowserProvider):
        cls._providers.append(provider)
    
    @classmethod
    def get_all(cls) -> List[IBrowserProvider]:
        return cls._providers