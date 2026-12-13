# xaloAC
"""Konfigürasyon yükleyici + validator"""
import os
from pathlib import Path
from typing import Dict, List, Optional
import yaml
from pydantic import BaseModel, Field, field_validator
from utils.logger import setup_logger

logger = setup_logger(__name__)

class PathConfig(BaseModel):
    output_dir: str = "output"
    log_dir: str = "logs"
    temp_dir: str = "temp"

class BrowserConfig(BaseModel):
    local_state_paths: List[str]

class FilePatterns(BaseModel):
    login_data: List[str] = ["Login Data"]
    cookies: List[str] = ["Cookies"]
    web_data: List[str] = ["Web Data"]
    history: List[str] = ["History"]
    bookmarks: List[str] = ["Bookmarks"]
    preferences: List[str] = ["Preferences"]

class LoggingConfig(BaseModel):
    level: str = "DEBUG"
    format: str = "%(asctime)s [%(levelname)s] %(name)s: %(message)s"
    json_format: bool = False
    colored: bool = True

class PerformanceConfig(BaseModel):
    max_threads: int = Field(default=4, ge=1, le=32)
    parallel_execution: bool = True

class ReportConfig(BaseModel):
    html: dict = {"enabled": True}
    text: dict = {"enabled": True}
    json: dict = {"enabled": True}

class AppConfig(BaseModel):
    paths: PathConfig = PathConfig()
    browsers: BrowserConfig
    file_patterns: FilePatterns = FilePatterns()
    logging: LoggingConfig = LoggingConfig()
    performance: PerformanceConfig = PerformanceConfig()
    reports: ReportConfig = ReportConfig()
    
    @field_validator('paths')
    @classmethod
    def validate_paths(cls, v: PathConfig) -> PathConfig:
        for field_name in ['output_dir', 'log_dir', 'temp_dir']:
            path = getattr(v, field_name)
            if not path or '..' in path:
                raise ValueError(f"Gecersiz yol: {field_name}={path}")
        return v

class ConfigLoader:
    _instance = None
    _config: Optional[AppConfig] = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    @classmethod
    def load(cls, config_path: str = "config.yaml") -> AppConfig:
        if cls._config:
            return cls._config
        
        path = Path(config_path)
        if path.exists():
            with open(path, 'r', encoding='utf-8') as f:
                data = yaml.safe_load(f)
            cls._config = AppConfig(**data)
            logger.info(f"Konfigürasyon yuklendi: {config_path}")
        else:
            logger.warning(f"config.yaml bulunamadi, varsayilanlar kullaniliyor")
            cls._config = AppConfig(
                browsers=BrowserConfig(
                    local_state_paths=[
                        "%LOCALAPPDATA%\\Google\\Chrome\\User Data\\Local State",
                        "%LOCALAPPDATA%\\Microsoft\\Edge\\User Data\\Local State",
                    ]
                )
            )
        
        return cls._config
    
    @classmethod
    def get(cls) -> AppConfig:
        if cls._config is None:
            return cls.load()
        return cls._config