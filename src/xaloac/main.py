# xaloAC
"""Main Entry Point"""
import sys
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed
from .bootstrap import bootstrap
from .container import Container
from .models.config import AppConfig
from .core.finder import BrowserFileFinder
from .core.registry import AnalyzerRegistry
from .core.factory import AnalyzerFactory
from .core.interfaces import ILogger, IEventBus
from .reports.manager import ReporterManager
from .__version__ import __version__

def main():
    config = AppConfig()
    container = bootstrap(config)
    logger = container.resolve(ILogger)
    event_bus = container.resolve(IEventBus)
    
    print(f"XALOAC v{__version__}")
    logger.info("Uygulama baslatiliyor")
    
    if len(sys.argv) > 1:
        target = " ".join(sys.argv[1:])
    else:
        target = input("Dosya/klasor: ").strip().strip('"')
    
    target_path = Path(target)
    if not target_path.exists():
        logger.error(f"Bulunamadi: {target}")
        return
    
    finder = BrowserFileFinder(target_path)
    files = finder.scan()
    
    if not files:
        logger.warning("Dosya bulunamadi")
        return
    
    event_bus.emit("analysis_started", list(files.keys()))
    
    factory = AnalyzerFactory(container)
    results = {}
    
    # Parallel with as_completed
    with ThreadPoolExecutor(max_workers=4) as executor:
        futures = {}
        for category, file_path in files.items():
            analyzer = factory.create(category, file_path)
            if analyzer:
                futures[executor.submit(analyzer.analyze)] = category
        
        for future in as_completed(futures):
            category = futures[future]
            try:
                results[category] = future.result()
            except Exception as e:
                logger.error(f"{category}: {e}")
    
    event_bus.emit("analysis_finished", results)
    
    # Reports
    report_dir = Path(config.paths.output_dir) / f"report_{__version__}"
    ReporterManager(report_dir, logger).generate_all(**results)
    
    logger.info("Tamamlandi")
    input()

if __name__ == "__main__":
    main()