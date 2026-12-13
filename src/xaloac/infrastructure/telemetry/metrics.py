# xaloAC
"""Telemetry & Metrics"""
from __future__ import annotations
from dataclasses import dataclass, field
from datetime import datetime
from typing import Dict, List
from collections import defaultdict
import time

@dataclass
class MetricPoint:
    name: str
    value: float
    timestamp: datetime = field(default_factory=datetime.now)
    tags: Dict[str, str] = field(default_factory=dict)

class MetricsCollector:
    """Application metrics collection"""
    
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def __init__(self):
        if not hasattr(self, '_metrics'):
            self._metrics: List[MetricPoint] = []
            self._counters: Dict[str, int] = defaultdict(int)
            self._timers: Dict[str, List[float]] = defaultdict(list)
    
    def increment(self, name: str, value: int = 1, tags: Dict[str, str] = None):
        self._counters[name] += value
        self._metrics.append(MetricPoint(
            name=name, value=float(value), tags=tags or {}
        ))
    
    def timing(self, name: str):
        """Context manager for timing"""
        class TimerContext:
            def __init__(self, collector, name):
                self.collector = collector
                self.name = name
                self.start = None
            
            def __enter__(self):
                self.start = time.perf_counter()
                return self
            
            def __exit__(self, *args):
                elapsed = (time.perf_counter() - self.start) * 1000
                self.collector._timers[self.name].append(elapsed)
                self.collector._metrics.append(MetricPoint(
                    name=f"{name}.duration_ms", value=elapsed
                ))
        
        return TimerContext(self, name)
    
    def get_stats(self) -> Dict:
        return {
            "counters": dict(self._counters),
            "timers": {
                name: {
                    "count": len(values),
                    "avg_ms": sum(values) / len(values) if values else 0,
                    "min_ms": min(values) if values else 0,
                    "max_ms": max(values) if values else 0,
                }
                for name, values in self._timers.items()
            },
            "total_metrics": len(self._metrics),
        }
    
    def flush(self) -> List[MetricPoint]:
        metrics = self._metrics.copy()
        self._metrics.clear()
        return metrics