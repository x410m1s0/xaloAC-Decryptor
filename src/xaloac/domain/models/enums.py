# xaloAC
"""Domain Enums"""
from enum import StrEnum

class AnalysisStatus(StrEnum):
    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    PARTIAL = "partial"

class BrowserType(StrEnum):
    CHROME = "chrome"
    EDGE = "edge"
    BRAVE = "brave"
    OPERA = "opera"
    VIVALDI = "vivaldi"
    FIREFOX = "firefox"
    SAFARI = "safari"
    CUSTOM = "custom"

class ReportFormat(StrEnum):
    HTML = "html"
    JSON = "json"
    CSV = "csv"
    PDF = "pdf"
    MARKDOWN = "markdown"
    XML = "xml"

class PluginCategory(StrEnum):
    ANALYZER = "analyzer"
    REPORTER = "reporter"
    IMPORTER = "importer"
    EXPORTER = "exporter"
    UTILITY = "utility"

class LogLevel(StrEnum):
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"