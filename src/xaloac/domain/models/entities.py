# xaloAC
"""Domain Entities - DDD Root Aggregates - Son Güncelleme"""
from __future__ import annotations
from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Optional, Dict, Any
from uuid import UUID, uuid4
from .enums import AnalysisStatus, BrowserType

@dataclass
class AnalysisJob:
    """Analiz işi aggregate root"""
    id: UUID = field(default_factory=uuid4)
    target_path: str = ""
    status: AnalysisStatus = AnalysisStatus.PENDING
    results: List[AnalysisResult] = field(default_factory=list)
    created_at: datetime = field(default_factory=datetime.now)
    completed_at: Optional[datetime] = None
    errors: List[str] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)
    
    def start(self):
        self.status = AnalysisStatus.RUNNING
    
    def complete(self):
        self.status = AnalysisStatus.COMPLETED
        self.completed_at = datetime.now()
    
    def fail(self, error: str):
        self.status = AnalysisStatus.FAILED
        self.errors.append(error)
        self.completed_at = datetime.now()
    
    @property
    def is_finished(self) -> bool:
        return self.status in (AnalysisStatus.COMPLETED, AnalysisStatus.FAILED)
    
    @property
    def total_records(self) -> int:
        return sum(len(r.records) for r in self.results)

@dataclass
class AnalysisResult:
    """Analiz sonucu"""
    id: UUID = field(default_factory=uuid4)
    category: str = ""
    records: List[Any] = field(default_factory=list)
    summary: Dict[str, int] = field(default_factory=dict)
    job_id: Optional[UUID] = None
    errors: List[str] = field(default_factory=list)
    execution_time_ms: float = 0.0
    timestamp: str = field(default_factory=lambda: datetime.now().isoformat())

@dataclass
class Report:
    """Rapor"""
    id: UUID = field(default_factory=uuid4)
    job_id: UUID = field(default_factory=uuid4)
    format: str = "html"
    path: str = ""
    created_at: datetime = field(default_factory=datetime.now)

@dataclass
class BrowserProfile:
    """Tarayıcı profili"""
    id: UUID = field(default_factory=uuid4)
    browser_type: BrowserType = BrowserType.CHROME
    profile_name: str = "Default"
    profile_path: str = ""
    created_at: datetime = field(default_factory=datetime.now)