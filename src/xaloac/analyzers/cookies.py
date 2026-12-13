# xaloAC
"""Cookies analizörü"""
import time
from pathlib import Path
from ..core.registry import AnalyzerRegistry
from ..core.database import DatabaseReader
from ..core.decryptor import DecryptEngine
from ..models.results import AnalyzerResult
from ..models.dto import CookieRecord
from .base import BaseAnalyzer

@AnalyzerRegistry.register("cookies")
class CookiesAnalyzer(BaseAnalyzer):
    def __init__(self, file_path: Path, decrypt_engine: DecryptEngine):
        super().__init__(file_path)
        self.decrypt = decrypt_engine
    
    def analyze(self) -> AnalyzerResult:
        start = time.time()
        records = []
        errors = []
        
        try:
            with DatabaseReader(self.file_path) as c:
                c.execute("""
                    SELECT host_key, name, encrypted_value, is_secure, is_httponly
                    FROM cookies ORDER BY creation_utc DESC LIMIT 200
                """)
                for host, name, val, sec, http in c.fetchall():
                    if val:
                        dec = self.decrypt.decrypt(val)
                        if dec:
                            try:
                                records.append(CookieRecord(
                                    domain=host, name=name, value=dec[:200],
                                    secure=bool(sec), httponly=bool(http)
                                ))
                            except:
                                pass
        except Exception as e:
            errors.append(str(e))
        
        return AnalyzerResult(
            category="cookies",
            records=records,
            summary={"total": len(records)},
            errors=errors,
            execution_time_ms=(time.time() - start) * 1000
        )