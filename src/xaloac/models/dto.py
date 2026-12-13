# xaloAC
"""DTO'lar - Pydantic, frozen"""
from pydantic import BaseModel, Field, field_validator
from typing import Optional
from datetime import datetime

class LoginRecord(BaseModel):
    model_config = {"frozen": True}
    url: str = Field(min_length=1)
    username: str = Field(min_length=1)
    password: str
    decrypt_method: str = "AES-GCM"

    @field_validator('url')
    @classmethod
    def url_not_empty(cls, v: str) -> str:
        if not v.strip():
            raise ValueError('URL bos olamaz')
        return v

class CookieRecord(BaseModel):
    model_config = {"frozen": True}
    domain: str
    name: str
    value: str
    secure: bool = False
    httponly: bool = False

class CardRecord(BaseModel):
    model_config = {"frozen": True}
    name: str
    number: str
    expiry: str

class HistoryRecord(BaseModel):
    model_config = {"frozen": True}
    url: str
    title: str = ""
    visit_count: int = 0

class BookmarkRecord(BaseModel):
    model_config = {"frozen": True}
    name: str
    url: str
    folder: str = "Root"

class PluginMetadata(BaseModel):
    """Plugin metadata"""
    name: str
    version: str
    author: str = ""
    priority: int = 100
    compatible_versions: list[str] = ["8.0"]
    description: str = ""