# xaloAC
"""Web Data analizörü - güncellenmiş"""
import time
from pathlib import Path
from core.registry import AnalyzerRegistry
from core.database import DatabaseReader
from core.decryptor import DecryptEngine
from models.results import AnalyzerResult, CardRecord, AutofillRecord
from analyzers.base import BaseAnalyzer
from utils.logger import setup_logger

logger = setup_logger(__name__)

@AnalyzerRegistry.register("web_data")
class WebDataAnalyzer(BaseAnalyzer):
    def __init__(self, file_path: Path, decrypt_engine: DecryptEngine):
        super().__init__(file_path)
        self.decrypt = decrypt_engine
    
    def analyze(self) -> AnalyzerResult:
        start = time.time()
        cards = []
        autofill = []
        errors = []
        
        logger.info(f"Web Data: {self.file_path}")
        
        try:
            with DatabaseReader(self.file_path) as c:
                # Kredi kartları
                try:
                    c.execute(
                        "SELECT name_on_card, expiration_month, expiration_year, card_number_encrypted FROM credit_cards"
                    )
                    for name, mo, yr, num in c.fetchall():
                        if num:
                            dec = self.decrypt.decrypt(num)
                            if dec:
                                cards.append(CardRecord(
                                    name=name or "",
                                    number=dec,
                                    expiry=f"{mo}/{yr}"
                                ))
                except Exception as e:
                    logger.debug(f"credit_cards yok: {e}")
                
                # Autofill
                try:
                    c.execute("SELECT name, value FROM autofill LIMIT 200")
                    autofill = [
                        AutofillRecord(field_name=n or "", value=v or "")
                        for n, v in c.fetchall()
                    ]
                except Exception as e:
                    logger.debug(f"autofill yok: {e}")
                    
        except Exception as e:
            logger.error(f"Web Data hatasi: {e}")
            errors.append(str(e))
        
        elapsed = (time.time() - start) * 1000
        
        return AnalyzerResult(
            category="web_data",
            records=cards + autofill,
            summary={"cards": len(cards), "autofill": len(autofill)},
            errors=errors,
            execution_time_ms=elapsed
        )