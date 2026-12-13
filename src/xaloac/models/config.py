# xaloAC
"""Configuration with Pydantic Settings - v9.1"""
from __future__ import annotations
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field
from pathlib import Path
from typing import Optional

class Settings(BaseSettings):
    """Application settings loaded from YAML + env vars."""
    model_config = SettingsConfigDict(
        env_prefix="XALOAC_",
        env_file=".env",
        env_file_encoding="utf-8",
    )
    
    # Paths
    output_dir: Path = Field(default=Path("output"))
    log_dir: Path = Field(default=Path("logs"))
    temp_dir: Path = Field(default=Path("temp"))
    plugins_dir: Path = Field(default=Path("plugins"))
    
    # Logging
    log_level: str = Field(default="INFO")
    log_colored: bool = Field(default=True)
    
    # Performance
    max_threads: int = Field(default=4, ge=1, le=32)
    parallel: bool = Field(default=True)
    
    # API
    api_host: str = Field(default="0.0.0.0")
    api_port: int = Field(default=8000)
    
    # GUI
    gui_theme: str = Field(default="dark")
    gui_language: str = Field(default="tr")
    
    # Notifications
    discord_webhook: Optional[str] = Field(default=None)
    telegram_token: Optional[str] = Field(default=None)
    telegram_chat_id: Optional[str] = Field(default=None)
    
    # Updates
    check_updates: bool = Field(default=True)
    update_channel: str = Field(default="stable")

# Global settings instance
settings = Settings()