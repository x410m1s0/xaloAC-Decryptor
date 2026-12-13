# xaloAC
"""Event sistemi"""
from typing import Dict, List, Callable, Any
from utils.logger import setup_logger

logger = setup_logger(__name__)

class EventBus:
    """Basit event bus implementasyonu"""
    
    EVENTS = {
        "analysis_started": [],
        "analysis_progress": [],
        "analysis_finished": [],
        "report_generated": [],
        "error_occurred": [],
    }
    
    def emit(self, event_name: str, data: Any = None):
        if event_name in self.EVENTS:
            for callback in self.EVENTS[event_name]:
                try:
                    callback(data)
                except Exception as e:
                    logger.error(f"Event callback hatasi ({event_name}): {e}")
    
    def on(self, event_name: str, callback: Callable):
        if event_name in self.EVENTS:
            self.EVENTS[event_name].append(callback)