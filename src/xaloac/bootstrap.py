# xaloAC
"""Bootstrap - Constructor Injection"""
from .container import Container
from .core.interfaces import IEventBus, ILogger
from .core.events import EventBus
from .core.master_key import MasterKeyManager
from .core.decryptor import DecryptEngine
from .core.database import DatabaseReader
from .core.registry import AnalyzerRegistry
from .utils.logger import setup_logger
from .models.config import AppConfig

def bootstrap(config: AppConfig) -> Container:
    container = Container()
    
    # Logger
    logger = setup_logger(level=config.logging.level, colored=config.logging.colored)
    container.bind(ILogger, lambda _: logger)
    
    # EventBus
    bus = EventBus()
    container.singleton(IEventBus, lambda _: bus)
    
    # Master key
    container.singleton(bytes, lambda _: MasterKeyManager().load())
    
    # Decryptor
    def decryptor_factory(c: Container) -> DecryptEngine:
        return DecryptEngine(c.resolve(bytes), c.resolve(ILogger))
    container.bind(DecryptEngine, decryptor_factory)
    
    # Discover plugins
    AnalyzerRegistry.discover()
    
    return container