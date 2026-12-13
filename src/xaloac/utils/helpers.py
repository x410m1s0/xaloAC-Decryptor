# xaloAC
"""Yardımcı fonksiyonlar"""
import os
from datetime import datetime
from pathlib import Path

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def timestamp() -> str:
    return datetime.now().strftime("%Y%m%d_%H%M%S")

def build_table_rows(data: list, columns: list, max_rows: int = 100) -> str:
    rows = ""
    for item in data[:max_rows]:
        cells = "".join(f"<td>{str(item.get(col, ''))[:80]}</td>" for col in columns)
        rows += f"<tr>{cells}</tr>"
    return rows

def format_size(bytes_val: int) -> str:
    for unit in ['B', 'KB', 'MB', 'GB']:
        if bytes_val < 1024:
            return f"{bytes_val:.1f} {unit}"
        bytes_val /= 1024
    return f"{bytes_val:.1f} TB"