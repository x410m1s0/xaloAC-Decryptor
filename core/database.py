# xaloAC
"""Veritabanı okuyucu (context manager)"""
import sqlite3, shutil
from pathlib import Path
from typing import Optional
from utils.logger import setup_logger
from utils.exceptions import DatabaseError
from utils.helpers import timestamp

logger = setup_logger(__name__)
TEMP_DIR = Path(__file__).parent.parent / "temp"

class DatabaseReader:
    def __init__(self, db_path: Path):
        if not db_path.exists():
            raise DatabaseError(f"Dosya bulunamadi: {db_path}")
        self.path = db_path
        self._temp: Optional[Path] = None
        self.conn = None
    
    def __enter__(self):
        TEMP_DIR.mkdir(exist_ok=True)
        self._temp = TEMP_DIR / f"{self.path.stem}_{timestamp()}.db"
        shutil.copy2(self.path, self._temp)
        logger.debug(f"DB kopyalandi: {self._temp}")
        self.conn = sqlite3.connect(str(self._temp))
        return self.conn.cursor()
    
    def __exit__(self, *args):
        if self.conn:
            try:
                self.conn.close()
            except:
                pass
        if self._temp and self._temp.exists():
            try:
                self._temp.unlink()
            except Exception as e:
                logger.warning(f"Temp silinemedi: {e}")