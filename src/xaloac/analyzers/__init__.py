# xaloAC
"""Analizör modülü - otomatik keşif"""
import importlib, pkgutil
from ..core.registry import AnalyzerRegistry

for _, module_name, _ in pkgutil.iter_modules(__path__):
    importlib.import_module(f"{__name__}.{module_name}")