# xaloAC
"""Event Bus Implementation"""
import asyncio
from typing import Dict, List, Callable, Any
from threading import Lock
from ...application.ports.event_bus import IEventBus
from ...domain.events.domain_events import DomainEvent

class InMemoryEventBus(IEventBus):
    """Thread-safe, async event bus"""
    
    def __init__(self):
        self._lock = Lock()
        self._handlers: Dict[type, List[Callable]] = {}
        self._queue: asyncio.Queue = asyncio.Queue()
        self._running = False
        self._task: asyncio.Task = None
    
    async def publish(self, event: DomainEvent) -> None:
        await self._queue.put(event)
    
    def subscribe(self, event_type: type, handler: Callable) -> None:
        with self._lock:
            if event_type not in self._handlers:
                self._handlers[event_type] = []
            self._handlers[event_type].append(handler)
    
    async def start(self) -> None:
        self._running = True
        self._task = asyncio.create_task(self._process())
    
    async def stop(self) -> None:
        self._running = False
        if self._task:
            self._task.cancel()
    
    async def _process(self) -> None:
        while self._running:
            try:
                event = await asyncio.wait_for(self._queue.get(), timeout=1.0)
                event_type = type(event)
                with self._lock:
                    handlers = self._handlers.get(event_type, []).copy()
                for handler in handlers:
                    try:
                        if asyncio.iscoroutinefunction(handler):
                            await handler(event)
                        else:
                            handler(event)
                    except Exception:
                        pass
            except asyncio.TimeoutError:
                continue
            except asyncio.CancelledError:
                break