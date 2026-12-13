# xaloAC
"""xaloAC entry point"""
import sys
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from app.bootstrap import bootstrap
from app.container import Container
from config import ConfigLoader
from core.finder import BrowserFileFinder
from core.registry import AnalyzerRegistry
from core.events import EventBus
from core.progress import ProgressTracker
from version import __version__
from utils.logger import setup_logger
from utils.helpers import print_banner, timestamp

logger = setup_logger(__name__)

def main():
    print_banner()
    print(f"    v{__version__} Enterprise\n")
    
    # Bootstrap
    container = bootstrap()
    config = container.get("config")
    decrypt_engine = container.get("decrypt_engine")
    event_bus = container.get("event_bus")
    
    # Auto-discover analyzers
    AnalyzerRegistry.discover()
    logger.info(f"Kesfedilen analizorler: {list(AnalyzerRegistry.get_all().keys())}")
    
    # Target
    if len(sys.argv) > 1:
        target = " ".join(sys.argv[1:]).strip('"').strip("'")
    else:
        target = input("    Dosya/klasor: ").strip('"').strip("'")
    
    target_path = Path(target)
    if not target_path.exists():
        logger.error(f"Bulunamadi: {target}")
        return
    
    # Find files
    finder = BrowserFileFinder(target_path)
    files = finder.scan()
    
    if not files:
        logger.warning("Tarayici dosyasi bulunamadi")
        return
    
    # Progress
    total_files = len(files)
    progress = ProgressTracker(total_files, 
        callback=lambda p, m: print(f"\r    Progress: {p}% - {m}", end=""))
    
    event_bus.emit("analysis_started", {"files": list(files.keys())})
    
    # Parallel execution
    results = {}
    if config.performance.parallel_execution:
        with ThreadPoolExecutor(max_workers=config.performance.max_threads) as executor:
            futures = {}
            for category, file_path in files.items():
                analyzer_class = AnalyzerRegistry.get(category)
                if analyzer_class:
                    analyzer = analyzer_class(file_path, decrypt_engine) if category in ("login_data","cookies","web_data") else analyzer_class(file_path)
                    futures[executor.submit(analyzer.analyze)] = category
            
            for future, category in futures.items():
                try:
                    results[category] = future.result()
                    progress.update(1, category)
                except Exception as e:
                    logger.error(f"{category}: {e}")
    
    progress.done()
    event_bus.emit("analysis_finished", results)
    
    # Summary
    print(f"\n    Sonuc:")
    for k, v in results.items():
        if isinstance(v, list):
            print(f"    [+] {k}: {len(v)}")
    
    input(f"\n    Cikmak icin Enter...")

if __name__ == "__main__":
    main()