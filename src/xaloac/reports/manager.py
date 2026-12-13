# xaloAC
"""Rapor yöneticisi"""
from pathlib import Path
from .registry import ReporterRegistry

class ReporterManager:
    def __init__(self, output_dir: Path, logger=None):
        self.output_dir = output_dir
        self.logger = logger
    
    def generate_all(self, **kwargs) -> list:
        paths = []
        for reporter_cls in ReporterRegistry.get_all():
            try:
                reporter = reporter_cls(self.output_dir)
                p = reporter.generate(**kwargs)
                paths.append(p)
                if self.logger:
                    self.logger.info(f"Rapor: {reporter_cls.__name__} -> {p}")
            except Exception as e:
                if self.logger:
                    self.logger.error(f"Rapor hatasi ({reporter_cls.__name__}): {e}")
        return paths