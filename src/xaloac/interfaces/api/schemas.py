# xaloAC
"""API Schemas - Tam sürüm"""
from pydantic import BaseModel, Field, field_validator
from typing import Optional, List, Dict, Any
from datetime import datetime
from uuid import UUID

class HealthResponse(BaseModel):
    status: str = "healthy"
    version: str = "9.0.0"
    timestamp: datetime = Field(default_factory=datetime.now)
    environment: str = "production"

class JobResponse(BaseModel):
    job_id: str
    status: str
    progress: float = Field(default=0.0, ge=0.0, le=100.0)
    message: str = ""
    created_at: Optional[datetime] = None

class JobDetail(BaseModel):
    job_id: str
    target_path: str
    status: str
    created_at: datetime
    completed_at: Optional[datetime] = None
    errors: List[str] = Field(default_factory=list)
    results: Dict[str, Any] = Field(default_factory=dict)
    metadata: Dict[str, Any] = Field(default_factory=dict)

class PluginInfo(BaseModel):
    name: str
    version: str
    author: str
    description: str
    category: str
    installed: bool = False
    rating: float = 0.0
    downloads: int = 0

class AnalysisRequest(BaseModel):
    target_path: str = Field(..., min_length=1, description="Hedef dosya veya klasör yolu")
    formats: List[str] = Field(default=["html", "json"], description="Rapor formatları")
    webhook_url: Optional[str] = Field(None, description="Bildirim webhook URL'si")
    priority: str = Field(default="normal", description="İş önceliği")
    
    @field_validator('target_path')
    @classmethod
    def path_must_be_valid(cls, v: str) -> str:
        if not v.strip():
            raise ValueError('Yol boş olamaz')
        return v

class AnalysisResponse(BaseModel):
    job_id: str
    status: str = "started"
    message: str = "Analiz başlatıldı"

class UploadResponse(BaseModel):
    filename: str
    size: int
    job_id: str
    status: str = "uploaded"

class ErrorResponse(BaseModel):
    error: str
    detail: Optional[str] = None
    code: int = 500
    timestamp: datetime = Field(default_factory=datetime.now)

class PaginatedResponse(BaseModel):
    items: List[Any]
    total: int
    page: int = 1
    page_size: int = 50
    has_next: bool = False

class SearchRequest(BaseModel):
    query: str = Field(..., min_length=1)
    category: Optional[str] = None
    limit: int = Field(default=50, ge=1, le=500)

class ConfigResponse(BaseModel):
    output_dir: str
    log_level: str
    max_threads: int
    api_version: str
    plugins_enabled: bool