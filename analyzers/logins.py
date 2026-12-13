# xaloAC
"""Login Data analizörü - güncellenmiş"""
import time
from pathlib import Path
from core.registry import AnalyzerRegistry
from core.database import DatabaseReader
from core.decryptor import DecryptEngine
from models.results import AnalyzerResult, LoginRecord
from analyzers.base import BaseAnalyzer
from utils.logger import setup_logger
from utils.exceptions import DatabaseError

logger = setup_logger(__name__)

@AnalyzerRegistry.register("login_data")
class LoginDataAnalyzer(BaseAnalyzer):
    def __init__(self, file_path: Path, decrypt_engine: DecryptEngine):
        super().__init__(file_path)
        self.decrypt = decrypt_engine
    
    def analyze(self) -> AnalyzerResult:
        start = time.time()
        records = []
        errors = []
        
        logger.info(f"Login Data: {self.file_path}")
        
        try:
            with DatabaseReader(self.file_path) as c:
                c.execute("SELECT origin_url, username_value, password_value FROM logins")
                rows = c.fetchall()
                
                for url, user, pw in rows:
                    if not pw or not user:
                        continue
                    password = self.decrypt.decrypt(pw)
                    if password:
                        records.append(LoginRecord(
                            url=url or "",
                            username=user,
                            password=password
                        ))
                        
        except Exception as e:
            logger.error(f"Login Data hatasi: {e}")
            errors.append(str(e))
        
        elapsed = (time.time() - start) * 1000
        logger.info(f"Login Data: {len(records)}/{len(rows)} cozuldu ({elapsed:.0f}ms)")
        
        return AnalyzerResult(
            category="login_data",
            records=records,
            summary={"total": len(rows), "cracked": len(records)},
            errors=errors,
            execution_time_ms=elapsed
        )