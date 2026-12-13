# xaloAC
"""Sabitler"""
from ..__version__ import __version__, __author__

AES_PREFIXES = [b'v10', b'v11', b'v20']
MAGIC_BYTES = {
    b"SQLite format 3\x00": "SQLite3",
    b"{": "JSON",
    b"PK": "ZIP",
    b"MZ": "PE",
}