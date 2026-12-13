# xaloAC
"""Structured logger - v9.1"""
from __future__ import annotations
import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path
from typing import Optional
import json
from datetime import datetime

class JSONFormatter(logging.Formatter):
    """JSON format for machine-readable logs."""
    def format(self, record):
        return json.dumps({
            "timestamp": datetime.now().isoformat(),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
            "module": record.module,
            "function": record.funcName,
            "line": record.lineno,
        })

def setup_logger(
    name: str = "xaloac",
    log_dir: Path = Path("logs"),
    level: str = "INFO",
    colored: bool = True,
    json_format: bool = False,
) -> logging.Logger:
    """Create a fully configured logger."""
    log_dir.mkdir(parents=True, exist_ok=True)
    
    logger = logging.getLogger(name)
    if logger.handlers:
        return logger
    
    logger.setLevel(getattr(logging, level.upper(), logging.INFO))
    
    # File handler with rotation
    file_handler = RotatingFileHandler(
        log_dir / "xaloac.log",
        maxBytes=10_485_760,  # 10 MB
        backupCount=5,
        encoding="utf-8",
    )
    file_handler.setLevel(logging.DEBUG)
    
    if json_format:
        file_handler.setFormatter(JSONFormatter())
    else:
        file_handler.setFormatter(logging.Formatter(
            "%(asctime)s [%(levelname)-8s] %(name)s:%(lineno)d: %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        ))
    
    logger.addHandler(file_handler)
    
    # Console handler
    console = logging.StreamHandler()
    console.setLevel(logging.INFO)
    
    if colored:
        try:
            import colorlog
            console.setFormatter(colorlog.ColoredFormatter(
                "%(log_color)s%(asctime)s [%(levelname)-8s]%(reset)s %(message)s",
                datefmt="%H:%M:%S",
                log_colors={
                    "DEBUG": "cyan",
                    "INFO": "green",
                    "WARNING": "yellow",
                    "ERROR": "red",
                    "CRITICAL": "red,bg_white",
                },
            ))
        except ImportError:
            console.setFormatter(file_handler.formatter)
    else:
        console.setFormatter(file_handler.formatter)
    
    logger.addHandler(console)
    return logger