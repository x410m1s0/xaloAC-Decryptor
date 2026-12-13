# xaloAC
"""Login Data analizörü"""
import time
from pathlib import Path
from ..core.registry import AnalyzerRegistry
from ..core.database import DatabaseReader
from ..core.decryptor import DecryptEngine
from ..models.results import AnalyzerResult
from ..models.dto import LoginRecord
from .base import BaseAnalyzer
from ..utils.exceptions import DatabaseError

@AnalyzerRegistry.register("login_data")
class LoginDataAnalyzer(BaseAnalyzer):
    def __init__(self, file_path: Path, decrypt_engine: DecryptEngine):
        super().__init__(file_path)
        self.decrypt = decrypt_engine
    
    def analyze(self) -> AnalyzerResult:
        start = time.time()
        records = []
        errors = []
        
        try:
            with DatabaseReader(self.file_path) as c:
                c.execute("SELECT origin_url, username_value, password_value FROM logins")
                rows = c.fetchall()
                
                for url, user, pw in rows:
                    if not pw or not user:
                        continue
                    password = self.decrypt.decrypt(pw)
                    if password:
                        try:
                            records.append(LoginRecord(url=url or "", username=user, password=password))
                        except Exception as e:
                            errors.append(str(e))
        except Exception as e:
            errors.append(str(e))
        
        return AnalyzerResult(
            category="login_data",
            records=records,
            summary={"total": len(rows) if 'rows' in dir() else 0, "cracked": len(records)},
            errors=errors,
            execution_time_ms=(time.time() - start) * 1000
        )