# xaloAC
"""Value Objects - Immutable - Türkçe açıklamalı"""
from __future__ import annotations
from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional

@dataclass(frozen=True)
class Password:
    """Şifre değer nesnesi - Değiştirilemez"""
    url: str
    username: str
    value: str
    strength: str = "unknown"
    created_at: datetime = field(default_factory=datetime.now)
    
    def masked(self) -> str:
        """Maskelenmiş şifre"""
        return "*" * len(self.value)
    
    @property
    def is_weak(self) -> bool:
        """Zayıf şifre kontrolü"""
        return len(self.value) < 8
    
    @property
    def is_strong(self) -> bool:
        """Güçlü şifre kontrolü"""
        import re
        return bool(re.match(r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[!@#$%^&*]).{12,}$', self.value))

@dataclass(frozen=True)
class Cookie:
    """Çerez değer nesnesi"""
    domain: str
    name: str
    value: str
    secure: bool = False
    http_only: bool = False
    same_site: str = ""
    path: str = "/"
    expires: Optional[datetime] = None
    
    @property
    def is_session(self) -> bool:
        """Oturum çerezi mi?"""
        return self.expires is None

@dataclass(frozen=True)
class CreditCard:
    """Kredi kartı değer nesnesi"""
    holder_name: str
    number: str
    expiry_month: int
    expiry_year: int
    cvv: str = ""
    bank: str = ""
    card_type: str = ""
    
    def masked_number(self) -> str:
        """Maskelenmiş kart numarası"""
        return "****" + self.number[-4:]
    
    @property
    def is_expired(self) -> bool:
        """Süresi dolmuş mu?"""
        now = datetime.now()
        return (self.expiry_year < now.year or 
                (self.expiry_year == now.year and self.expiry_month < now.month))
    
    @classmethod
    def from_dict(cls, data: dict) -> 'CreditCard':
        """Sözlükten kart oluştur"""
        return cls(
            holder_name=data.get('name', ''),
            number=data.get('number', ''),
            expiry_month=int(data.get('expiry_month', 1)),
            expiry_year=int(data.get('expiry_year', 2000)),
        )

@dataclass(frozen=True)
class HistoryEntry:
    """Geçmiş kaydı"""
    url: str
    title: str = ""
    visit_count: int = 0
    last_visit: Optional[datetime] = None
    typed_count: int = 0

@dataclass(frozen=True)
class BookmarkEntry:
    """Yer imi"""
    name: str
    url: str
    folder: str = "Root"
    date_added: Optional[datetime] = None

@dataclass(frozen=True)
class DownloadEntry:
    """İndirme kaydı"""
    path: str
    url: str = ""
    size_bytes: int = 0
    start_time: Optional[datetime] = None
    end_time: Optional[datetime] = None
    mime_type: str = ""

@dataclass(frozen=True)
class SystemInfo:
    """Sistem bilgisi"""
    computer_name: str
    username: str
    ip_address: str
    os_version: str
    hwid: str
    cpu: str = ""
    ram_gb: float = 0.0
    gpu: str = ""
    mac_address: str = ""
    timezone: str = "Europe/Istanbul"