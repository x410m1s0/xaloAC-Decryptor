# xaloAC
"""Configuration Management - Pydantic Settings"""
from __future__ import annotations
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field
from typing import Optional, List
from pathlib import Path

class Config(BaseSettings):
    """XALOAC Enterprise Konfigürasyon"""
    model_config = SettingsConfigDict(
        env_prefix="XALOAC_",
        env_file=".env",
        env_file_encoding="utf-8",
        extra="allow",
    )
    
    # === Paths ===
    output_dir: str = Field(default="output", description="Rapor çıktı dizini")
    log_dir: str = Field(default="logs", description="Log dizini")
    temp_dir: str = Field(default="temp", description="Geçici dosya dizini")
    plugins_dir: str = Field(default="plugins", description="Eklenti dizini")
    
    # === Database ===
    db_url: str = Field(default="sqlite:///xaloac.db", description="Veritabanı URL'si")
    
    # === Redis ===
    redis_url: str = Field(default="redis://localhost:6379", description="Redis URL'si")
    
    # === Logging ===
    log_level: str = Field(default="INFO", description="Log seviyesi")
    log_colored: bool = Field(default=True, description="Renkli log")
    log_json: bool = Field(default=False, description="JSON formatında log")
    log_max_bytes: int = Field(default=10_485_760, description="Log dosyası max boyutu")
    log_backup_count: int = Field(default=5, description="Yedek log sayısı")
    
    # === Performance ===
    max_threads: int = Field(default=4, ge=1, le=32, description="Max thread sayısı")
    parallel_execution: bool = Field(default=True, description="Paralel çalıştırma")
    task_timeout: int = Field(default=3600, description="Görev zaman aşımı (saniye)")
    
    # === API ===
    api_host: str = Field(default="0.0.0.0", description="API host")
    api_port: int = Field(default=8000, description="API port")
    api_workers: int = Field(default=4, description="API worker sayısı")
    api_cors_origins: List[str] = Field(default=["*"], description="CORS origins")
    
    # === GUI ===
    gui_theme: str = Field(default="dark", description="GUI teması (dark/light)")
    gui_language: str = Field(default="tr", description="GUI dili")
    
    # === Plugins ===
    plugins_enabled: bool = Field(default=True, description="Eklentiler aktif")
    plugins_auto_update: bool = Field(default=False, description="Otomatik eklenti güncelleme")
    plugins_registry_url: str = Field(
        default="https://plugins.xaloac.io/api/v1/registry",
        description="Eklenti kayıt URL'si"
    )
    
    # === Security ===
    secret_key: str = Field(default="change-me-in-production", description="Gizli anahtar")
    allow_file_upload: bool = Field(default=True, description="Dosya yükleme izni")
    max_upload_size: int = Field(default=100_000_000, description="Max yükleme boyutu (byte)")
    
    # === Notifications ===
    webhook_url: Optional[str] = Field(default=None, description="Varsayılan webhook URL")
    telegram_bot_token: Optional[str] = Field(default=None, description="Telegram bot token")
    telegram_chat_id: Optional[str] = Field(default=None, description="Telegram chat ID")
    
    # === Updates ===
    auto_check_updates: bool = Field(default=True, description="Güncelleme kontrolü")
    update_channel: str = Field(default="stable", description="Güncelleme kanalı")
    
    # === i18n ===
    default_language: str = Field(default="tr", description="Varsayılan dil")
    available_languages: List[str] = Field(default=["tr", "en"], description="Kullanılabilir diller")
    
    # === Analytics ===
    telemetry_enabled: bool = Field(default=False, description="Telemetri")
    anonymous_id: Optional[str] = Field(default=None, description="Anonim ID")

# Global config instance
config = Config()