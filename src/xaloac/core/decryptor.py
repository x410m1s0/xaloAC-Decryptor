# xaloAC
"""AES-GCM + DPAPI Decryptor - v9.1 Fixed"""
from __future__ import annotations
from typing import Optional
from ..utils.logger import setup_logger

logger = setup_logger(__name__)

class DecryptEngine:
    """Handles decryption of browser-encrypted data."""
    
    def __init__(self, master_key: bytes):
        if len(master_key) != 32:
            raise ValueError(f"Master key must be 32 bytes, got {len(master_key)}")
        self._key = master_key
    
    def decrypt(self, blob: bytes) -> Optional[str]:
        """Decrypt a single encrypted blob. Returns None if decryption fails."""
        if not blob or len(blob) < 3:
            return None
        
        prefix = blob[:3]
        
        if prefix in (b'v10', b'v11'):
            return self._decrypt_aes_gcm(blob)
        
        return self._decrypt_dpapi(blob)
    
    def _decrypt_aes_gcm(self, data: bytes) -> Optional[str]:
        """
        AES-256-GCM decryption (Chrome v80+).
        
        Format: v10/v11 (3 bytes) + IV (12 bytes) + ciphertext + auth_tag (16 bytes)
        """
        if len(data) < 31:
            logger.debug(f"AES-GCM: data too short ({len(data)} bytes)")
            return None
        
        try:
            from Cryptodome.Cipher import AES
            
            iv = data[3:15]
            ciphertext = data[15:-16]
            auth_tag = data[-16:]
            
            cipher = AES.new(self._key, AES.MODE_GCM, nonce=iv)
            plaintext = cipher.decrypt_and_verify(ciphertext, auth_tag)
            
            result = plaintext.decode('utf-8', errors='strict')
            return result
            
        except ValueError:
            logger.debug("AES-GCM: authentication tag verification failed (wrong key)")
            return None
        except Exception as e:
            logger.error(f"AES-GCM: unexpected error: {e}")
            return None
    
    def _decrypt_dpapi(self, data: bytes) -> Optional[str]:
        """Windows DPAPI decryption (older Chrome versions)."""
        try:
            import win32crypt
            result = win32crypt.CryptUnprotectData(data, None, None, None, 0)
            return result[1].decode('utf-8', errors='strict')
        except ImportError:
            logger.warning("pywin32 not installed - DPAPI unavailable")
            return None
        except Exception as e:
            logger.debug(f"DPAPI decryption failed: {e}")
            return None
    
    @classmethod
    def from_local_state(cls, local_state_path: str = None) -> 'DecryptEngine':
        """Create DecryptEngine from a Chrome/Edge Local State file."""
        import json, base64, os
        from pathlib import Path
        
        default_paths = [
            os.path.expandvars(r"%LOCALAPPDATA%\Google\Chrome\User Data\Local State"),
            os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\Edge\User Data\Local State"),
        ]
        
        paths = [Path(local_state_path)] if local_state_path else [Path(p) for p in default_paths]
        
        for path in paths:
            if not path.exists():
                continue
            
            try:
                data = json.loads(path.read_text(encoding='utf-8'))
                encrypted_b64 = data.get('os_crypt', {}).get('encrypted_key')
                
                if not encrypted_b64:
                    continue
                
                encrypted = base64.b64decode(encrypted_b64)
                if encrypted.startswith(b'DPAPI'):
                    encrypted = encrypted[5:]
                
                import win32crypt
                master_key = win32crypt.CryptUnprotectData(encrypted, None, None, None, 0)[1]
                
                if len(master_key) != 32:
                    logger.warning(f"Invalid key length from {path}")
                    continue
                
                logger.info(f"Master key loaded from {path}")
                return cls(master_key)
                
            except Exception as e:
                logger.debug(f"Failed to load master key from {path}: {e}")
                continue
        
        raise FileNotFoundError(
            "Could not find or load master key from any Local State file. "
            "Chrome/Edge must be installed and have been run at least once."
        )