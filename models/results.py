# xaloAC
"""Veri modelleri (DTO'lar)"""
from dataclasses import dataclass, field
from typing import List, Optional
from datetime import datetime

@dataclass
class LoginRecord:
    url: str
    username: str
    password: str
    source_file: str = ""
    decrypt_method: str = ""

@dataclass
class CookieRecord:
    domain: str
    name: str
    value: str
    secure: bool = False
    httponly: bool = False

@dataclass
class CardRecord:
    name: str
    number: str
    expiry: str

@dataclass
class HistoryRecord:
    url: str
    title: str
    visit_count: int = 0

@dataclass
class BookmarkRecord:
    name: str
    url: str
    folder: str = "Root"

@dataclass
class AutofillRecord:
    field_name: str
    value: str

@dataclass
class AnalyzerResult:
    """Tüm analizörlerin döndürdüğü ortak sonuç modeli"""
    category: str
    records: List = field(default_factory=list)
    summary: dict = field(default_factory=dict)
    errors: List[str] = field(default_factory=list)
    execution_time_ms: float = 0.0
    timestamp: str = field(default_factory=lambda: datetime.now().isoformat())