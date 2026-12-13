# xaloAC
"""Domain Events"""
from dataclasses import dataclass, field
from datetime import datetime
from typing import Any, Dict, Optional
from uuid import UUID, uuid4

@dataclass
class DomainEvent:
    """Base domain event"""
    event_id: UUID = field(default_factory=uuid4)
    timestamp: datetime = field(default_factory=datetime.now)
    metadata: Dict[str, Any] = field(default_factory=dict)

@dataclass
class AnalysisStarted(DomainEvent):
    job_id: UUID = field(default_factory=uuid4)
    target_path: str = ""

@dataclass
class AnalysisProgressed(DomainEvent):
    job_id: UUID = field(default_factory=uuid4)
    percent: float = 0.0
    message: str = ""

@dataclass
class AnalysisCompleted(DomainEvent):
    job_id: UUID = field(default_factory=uuid4)
    total_passwords: int = 0
    total_cookies: int = 0
    total_cards: int = 0
    duration_ms: float = 0.0

@dataclass
class AnalysisFailed(DomainEvent):
    job_id: UUID = field(default_factory=uuid4)
    error: str = ""

@dataclass
class ReportGenerated(DomainEvent):
    job_id: UUID = field(default_factory=uuid4)
    report_path: str = ""
    format: str = "html"

@dataclass
class PluginLoaded(DomainEvent):
    plugin_name: str = ""
    version: str = ""

@dataclass
class PluginError(DomainEvent):
    plugin_name: str = ""
    error: str = ""