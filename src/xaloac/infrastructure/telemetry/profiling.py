# xaloAC
"""Performance Profiling"""
import cProfile, pstats, io
from pathlib import Path
from typing import Callable, Optional
from functools import wraps

def profile(output_path: Optional[Path] = None, sort_by: str = "cumulative"):
    """Decorator for profiling functions"""
    def decorator(func: Callable):
        @wraps(func)
        def wrapper(*args, **kwargs):
            profiler = cProfile.Profile()
            profiler.enable()
            result = func(*args, **kwargs)
            profiler.disable()
            
            stream = io.StringIO()
            stats = pstats.Stats(profiler, stream=stream).sort_stats(sort_by)
            stats.print_stats(20)
            
            if output_path:
                output_path.write_text(stream.getvalue())
            else:
                print(stream.getvalue())
            
            return result
        return wrapper
    return decorator

class Profiler:
    """Runtime profiler"""
    
    def __init__(self):
        self._profilers = {}
    
    def start(self, name: str):
        profiler = cProfile.Profile()
        profiler.enable()
        self._profilers[name] = profiler
    
    def stop(self, name: str) -> str:
        profiler = self._profilers.pop(name, None)
        if not profiler:
            return ""
        profiler.disable()
        stream = io.StringIO()
        stats = pstats.Stats(profiler, stream=stream).sort_stats("cumulative")
        stats.print_stats(10)
        return stream.getvalue()