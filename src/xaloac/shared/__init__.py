# xaloAC
"""Shared Kernel"""
from .config import Config, config
from .di import Container, container
from .utils import timestamp, ensure_dir, format_size, safe_filename, flatten_dict