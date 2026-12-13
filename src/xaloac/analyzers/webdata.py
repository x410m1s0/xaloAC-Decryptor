# xaloAC
"""Web Data analizörü"""
import time
from pathlib import Path
from ..core.registry import AnalyzerRegistry
from ..core.database import DatabaseReader
from ..core.decryptor import DecryptEngine
from ..models.results import AnalyzerResult
from ..models.dto import CardRecord
from .base import BaseAnalyzer

@AnalyzerRegistry.register("web_data")
class WebDataAnalyzer(BaseAnalyzer):
    def __init__(self, file_path: Path, decrypt_engine: DecryptEngine):
        super().__init__(file_path)
        self.decrypt = decrypt_engine
    
    def analyze(self) -> AnalyzerResult:
        start = time.time()
        records = []
        errors = []
        
        try:
            with DatabaseReader(self.file_path) as c:
                try:
                    c.execute(
                        "SELECT name_on_card, expiration_month, expiration_year, card_number_encrypted FROM credit_cards"
                    )
                    for name, mo, yr, num in c.fetchall():
                        if num:
                            dec = self.decrypt.decrypt(num)
                            if dec:
                                try:
                                    records.append(CardRecord(name=name or "", number=dec, expiry=f"{mo}/{yr}"))
                                except:
                                    pass
                except Exception as e:
                    errors.append(f"cards: {e}")
        except Exception as e:
            errors.append(str(e))
        
        return AnalyzerResult(
            category="web_data",
            records=records,
            summary={"total": len(records)},
            errors=errors,
            execution_time_ms=(time.time() - start) * 1000
        )