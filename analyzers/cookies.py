# xaloAC
"""Cookies analizörü - güncellenmiş"""
import time
from pathlib import Path
from core.registry import AnalyzerRegistry
from core.database import DatabaseReader
from core.decryptor import DecryptEngine
from models.results import AnalyzerResult, CookieRecord
from analyzers.base import BaseAnalyzer
from utils.logger import setup_logger

logger = setup_logger(__name__)

@AnalyzerRegistry.register("cookies")
class CookiesAnalyzer(BaseAnalyzer):
    def __init__(self, file_path: Path, decrypt_engine: DecryptEngine):
        super().__init__(file_path)
        self.decrypt = decrypt_engine
    
    def analyze(self) -> AnalyzerResult:
        start = time.time()
        records = []
        errors = []
        
        logger.info(f"Cookies: {self.file_path}")
        
        try:
            with DatabaseReader(self.file_path) as c:
                c.execute("""
                    SELECT host_key, name, encrypted_value, is_secure, is_httponly
                    FROM cookies ORDER BY creation_utc DESC LIMIT 200
                """)
                
                for host, name, val, sec, http in c.fetchall():
                    if not val:
                        continue
                    dec = self.decrypt.decrypt(val)
                    if dec:
                        records.append(CookieRecord(
                            domain=host,
                            name=name,
                            value=dec[:200],
                            secure=bool(sec),
                            httponly=bool(http)
                        ))
                        
        except Exception as e:
            logger.error(f"Cookies hatasi: {e}")
            errors.append(str(e))
        
        elapsed = (time.time() - start) * 1000
        
        return AnalyzerResult(
            category="cookies",
            records=records,
            summary={"total": len(records)},
            errors=errors,
            execution_time_ms=elapsed
        )