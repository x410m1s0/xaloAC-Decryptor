# xaloAC
"""Master Key Yönetimi"""
import json
import base64
import os
from pathlib import Path
from typing import Optional
import logging

logger = logging.getLogger(__name__)

class MasterKeyManager:
    """Chrome/Edge master key yöneticisi"""
    
    DEFAULT_PATHS = [
        "%LOCALAPPDATA%\\Google\\Chrome\\User Data\\Local State",
        "%LOCALAPPDATA%\\Microsoft\\Edge\\User Data\\Local State",
        "%LOCALAPPDATA%\\BraveSoftware\\Brave-Browser\\User Data\\Local State",
        "%APPDATA%\\Opera Software\\Opera Stable\\Local State",
    ]
    
    def __init__(self):
        self._key: Optional[bytes] = None
        self._source: str = ""
    
    @property
    def key(self) -> bytes:
        if not self._key:
            self.load()
        return self._key
    
    @property
    def source(self) -> str:
        return self._source
    
    def load(self, custom_paths: list = None) -> bytes:
        """Master key'i yükle"""
        paths = custom_paths or self.DEFAULT_PATHS
        
        for path_template in paths:
            path = Path(os.path.expandvars(path_template))
            if not path.exists():
                logger.debug(f"Local State bulunamadı: {path}")
                continue
            
            try:
                data = json.loads(path.read_text(encoding='utf-8'))
                encrypted_b64 = data.get('os_crypt', {}).get('encrypted_key')
                
                if not encrypted_b64:
                    logger.debug(f"encrypted_key bulunamadı: {path}")
                    continue
                
                encrypted = base64.b64decode(encrypted_b64)
                
                # 'DPAPI' prefix'ini kaldır
                if encrypted.startswith(b'DPAPI'):
                    encrypted = encrypted[5:]
                
                import win32crypt
                self._key = win32crypt.CryptUnprotectData(encrypted, None, None, None, 0)[1]
                self._source = str(path)
                
                logger.info(f"Master key yüklendi: {path}")
                return self._key
                
            except json.JSONDecodeError as e:
                logger.warning(f"JSON hatası ({path}): {e}")
            except ImportError:
                logger.error("pywin32 yüklü değil!")
                raise
            except Exception as e:
                logger.error(f"Master key alınamadı ({path}): {e}")
        
        raise FileNotFoundError("Hiçbir tarayıcıda Local State bulunamadı")