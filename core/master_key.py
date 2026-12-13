# xaloAC
"""Master key yönetimi"""
import json, base64, os
from pathlib import Path
from typing import Optional
from config import Config
from utils.logger import setup_logger
from utils.exceptions import MasterKeyError

logger = setup_logger(__name__)

class MasterKeyManager:
    def __init__(self):
        self.key: Optional[bytes] = None
        self.source: str = ""
    
    def load(self) -> bytes:
        for path in Config.resolve_local_state_paths():
            if not path.exists():
                logger.debug(f"Aranan: {path} (yok)")
                continue
            
            try:
                data = json.loads(path.read_text(encoding='utf-8'))
                encrypted_b64 = data.get('os_crypt', {}).get('encrypted_key', '')
                
                if not encrypted_b64:
                    logger.debug(f"encrypted_key bos: {path}")
                    continue
                
                encrypted = base64.b64decode(encrypted_b64)
                if encrypted.startswith(b'DPAPI'):
                    encrypted = encrypted[5:]
                
                import win32crypt
                self.key = win32crypt.CryptUnprotectData(
                    encrypted, None, None, None, 0
                )[1]
                self.source = str(path)
                
                logger.info(f"Master key yuklendi: {path}")
                return self.key
                
            except json.JSONDecodeError as e:
                logger.warning(f"JSON hatasi ({path}): {e}")
            except Exception as e:
                logger.error(f"Master key alinamadi ({path}): {e}")
        
        raise MasterKeyError(
            "Master key bulunamadi. Chrome/Edge yuklu olmali."
        )