# xaloAC
"""Veritabanı Okuyucu - Production Ready"""
import sqlite3
import shutil
from pathlib import Path
from tempfile import gettempdir
from typing import Optional
import logging

logger = logging.getLogger(__name__)

class DatabaseReader:
    """Read-only SQLite veritabanı okuyucu - Context Manager"""
    
    def __init__(self, db_path: Path):
        if not db_path.exists():
            raise FileNotFoundError(f"Veritabanı bulunamadı: {db_path}")
        if not db_path.is_file():
            raise ValueError(f"Geçersiz dosya: {db_path}")
        
        self.path = db_path
        self._temp: Optional[Path] = None
        self._conn: Optional[sqlite3.Connection] = None
    
    def __enter__(self):
        temp_dir = Path(gettempdir()) / "xaloac_temp"
        temp_dir.mkdir(exist_ok=True)
        
        self._temp = temp_dir / f"{self.path.stem}_{id(self)}_{self.path.suffix}"
        shutil.copy2(self.path, self._temp)
        
        self._conn = sqlite3.connect(str(self._temp))
        self._conn.row_factory = sqlite3.Row
        
        logger.debug(f"Veritabanı kopyalandı: {self._temp}")
        return self._conn.cursor()
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        if self._conn:
            try:
                self._conn.close()
            except Exception:
                pass
        
        if self._temp and self._temp.exists():
            try:
                self._temp.unlink()
                logger.debug(f"Geçici dosya silindi: {self._temp}")
            except Exception:
                pass
        
        return False