# xaloAC
"""pluggy hook specifications"""
import pluggy

hookspec = pluggy.HookspecMarker("xaloac")

class XaloACSpecs:
    @hookspec
    def on_analysis_start(self, files: list):
        """Analiz başladığında"""
    
    @hookspec
    def on_analysis_progress(self, percent: int, message: str):
        """Analiz ilerlemesi"""
    
    @hookspec
    def on_analysis_done(self, results: dict):
        """Analiz bittiğinde"""
    
    @hookspec
    def on_report_generated(self, path: str, report_type: str):
        """Rapor oluştuğunda"""