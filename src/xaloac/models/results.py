# xaloAC
"""Ortak sonuç modeli"""
from dataclasses import dataclass, field
from typing import List, TypeVar, Generic
from datetime import datetime

T = TypeVar('T')

@dataclass
class AnalyzerResult(Generic[T]):
    category: str
    records: List[T] = field(default_factory=list)
    summary: dict = field(default_factory=dict)
    errors: List[str] = field(default_factory=list)
    execution_time_ms: float = 0.0
    timestamp: str = field(default_factory=lambda: datetime.now().isoformat())