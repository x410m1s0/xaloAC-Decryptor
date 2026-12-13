# xaloAC
"""Rapor modülü - otomatik keşif"""
import importlib
import pkgutil

__all__ = []

for _, module_name, _ in pkgutil.iter_modules(__path__):
    if module_name not in ("base", "registry", "manager", "templates"):
        importlib.import_module(f"{__name__}.{module_name}")
        __all__.append(module_name)