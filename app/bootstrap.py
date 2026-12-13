# xaloAC
"""Uygulama başlatıcı"""
from config import ConfigLoader
from core.master_key import MasterKeyManager
from core.decryptor import DecryptEngine
from core.events import EventBus
from app.container import Container

def bootstrap():
    """Tüm servisleri başlat ve container'a kaydet"""
    # Config
    config = ConfigLoader.load()
    Container.register("config", config)
    
    # Event bus
    Container.register("event_bus", EventBus())
    
    # Master key
    key_mgr = MasterKeyManager()
    master_key = key_mgr.load()
    Container.register("master_key", master_key)
    
    # Decrypt engine
    Container.register("decrypt_engine", DecryptEngine(master_key))
    
    return Container