# xaloAC
"""Şifre çözme motoru"""
from typing import Optional
from utils.logger import setup_logger
from utils.constants import AES_PREFIXES

logger = setup_logger(__name__)

class DecryptEngine:
    def __init__(self, master_key: bytes):
        self.key = master_key
    
    def decrypt(self, encrypted_blob: bytes) -> Optional[str]:
        if not encrypted_blob:
            return None
        
        # AES-GCM (Chrome v80+)
        if any(encrypted_blob.startswith(p) for p in AES_PREFIXES):
            return self._decrypt_aes_gcm(encrypted_blob)
        
        # DPAPI (eski format)
        return self._decrypt_dpapi(encrypted_blob)
    
    def _decrypt_aes_gcm(self, data: bytes) -> Optional[str]:
        if len(data) < 31:
            logger.debug(f"AES-GCM: veri kisa ({len(data)} bytes)")
            return None
        
        try:
            from Cryptodome.Cipher import AES
            
            iv = data[3:15]
            ciphertext = data[15:-16]
            tag = data[-16:]
            
            cipher = AES.new(self.key, AES.MODE_GCM, iv)
            plaintext = cipher.decrypt_and_verify(ciphertext, tag)
            
            return plaintext.decode('utf-8', errors='strict')
            
        except ValueError as e:
            logger.debug(f"AES-GCM: auth tag hatasi: {e}")
        except Exception as e:
            logger.error(f"AES-GCM: {e}")
        
        return None
    
    def _decrypt_dpapi(self, data: bytes) -> Optional[str]:
        try:
            import win32crypt
            return win32crypt.CryptUnprotectData(
                data, None, None, None, 0
            )[1].decode('utf-8', errors='strict')
        except Exception as e:
            logger.debug(f"DPAPI: cozulemedi: {e}")
            return None